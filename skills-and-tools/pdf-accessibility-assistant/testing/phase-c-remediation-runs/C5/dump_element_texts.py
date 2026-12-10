#!/usr/bin/env python3
"""Map every structure element to its marked-content text (C1 pattern)."""
import json
import re
import sys
import unicodedata

from pypdf import PdfReader
from pypdf.generic import ArrayObject, ContentStream, DictionaryObject, IndirectObject

SRC = None


def glyph_to_unicode(name):
    name = str(name)
    if re.fullmatch(r"uni[0-9A-Fa-f]{4,6}", name):
        return chr(int(name[3:], 16))
    if re.fullmatch(r"u[0-9A-Fa-f]{4,6}", name):
        return chr(int(name[1:], 16))
    try:
        return unicodedata.lookup(name)
    except KeyError:
        return None


def font_decoder(font_dict):
    font_dict = font_dict.get_object()
    sub = str(font_dict.get("/Subtype", ""))
    if sub == "/Type0":
        has_tu = "/ToUnicode" in font_dict
        def decode(s):
            out = []
            data = s.encode("latin-1", "replace") if isinstance(s, str) else s
            for i in range(0, len(data) - 1, 2):
                cid = (data[i] << 8) | data[i + 1]
                c = chr(cid - 2) if 32 <= cid - 2 < 127 else None
                out.append(c if c else "\uFFFD")
            return "".join(out), not has_tu
        return decode
    enc = font_dict.get("/Encoding")
    differences = {}
    if enc is not None and not isinstance(enc, str):
        enc = enc.get_object()
        if "/Differences" in enc:
            code = None
            for item in enc["/Differences"].get_object():
                if isinstance(item, (int, float)):
                    code = int(item)
                elif code is not None:
                    differences[code] = glyph_to_unicode(item)
                    code += 1
    def decode(s):
        out = []
        data = s.encode("latin-1", "replace") if isinstance(s, str) else s
        for b in data:
            u = differences.get(b)
            if u is None:
                u = chr(b) if 32 <= b < 127 else None
            out.append(u if u is not None else "\uFFFD")
        return "".join(out), False
    return decode


def main():
    global SRC
    SRC = sys.argv[1] if len(sys.argv) > 1 else "state-toolonly.pdf"
    reader = PdfReader(SRC)
    root = reader.trailer["/Root"]
    st = root["/StructTreeRoot"].get_object()
    page = reader.pages[0]
    page_id = page.indirect_reference.idnum
    fonts = {}
    streams = []

    def collect_streams(res_ref, ops_sources, skey, depth=0):
        if depth > 3 or res_ref is None:
            return
        res = res_ref.get_object()
        for name, f in (res.get("/Font", {}) or {}).items():
            try:
                fonts[str(name)] = font_decoder(f)
            except Exception:
                fonts[str(name)] = None
        ops = []
        for ops_source in ops_sources:
            if ops_source is None:
                continue
            try:
                ops.extend(ContentStream(ops_source, reader).operations)
            except Exception:
                pass
        streams.append((skey, ops, res))
        for name, xo in (res.get("/XObject", {}) or {}).items():
            xod = xo.get_object()
            if str(xod.get("/Subtype", "")) == "/Form":
                collect_streams(xod.get("/Resources"), [xod], xod.indirect_reference.idnum, depth + 1)

    contents = page.get("/Contents")
    contents = contents.get_object() if contents is not None else None
    if contents is not None and not isinstance(contents, ArrayObject):
        contents = [contents]
    collect_streams(page.get("/Resources"), list(contents or []), "page")
    texts = {}
    for skey, ops, res in streams:
        props = res.get("/Properties") if res is not None else None
        props = props.get_object() if props is not None else {}
        stack = []
        cur_font = [None]
        for operands, op in ops:
            if op == b"BDC":
                p = operands[1] if len(operands) > 1 else None
                if isinstance(p, str):
                    p = props.get(str(p)) if props else None
                if isinstance(p, DictionaryObject) and p.get("/MCID") is not None:
                    stack.append(((skey, int(p["/MCID"])), []))
            elif op == b"EMC":
                if stack:
                    key, buf = stack.pop()
                    texts[key] = " ".join(x for x in buf if x and x.strip())
            elif op == b"Tf" and operands:
                cur_font[0] = str(operands[0])
            elif op in (b"Tj", b"TJ", b"'", b'"') and stack and operands:
                dec = fonts.get(cur_font[0])
                items = operands[0] if op == b"TJ" else ([operands[0]] if op in (b"Tj", b"'") else operands[1:2])
                parts = []
                garbled = False
                for item in items:
                    if isinstance(item, (str, bytes)):
                        if dec is not None:
                            t, g = dec(item)
                            parts.append(t)
                            garbled = garbled or g
                        else:
                            parts.append(str(item))
                if parts:
                    stack[-1][1].append("".join(parts) + (" [GARBLED]" if garbled else ""))

    rows = []
    def walk(node, depth=0):
        if isinstance(node, ArrayObject):
            for it in node:
                try:
                    walk(it.get_object(), depth)
                except Exception:
                    pass
            return
        if not isinstance(node, DictionaryObject) or depth > 8:
            return
        s = str(node.get("/S", "?"))
        content_texts = []
        k = node.get("/K")
        child_nodes = []
        if k is not None:
            ko = k.get_object()
            kids = list(ko) if isinstance(ko, ArrayObject) else [ko]
            for kid in kids:
                if isinstance(kid, int):
                    t = texts.get(("page", kid), "")
                    if t:
                        content_texts.append(t)
                else:
                    kidko = kid.get_object() if isinstance(kid, IndirectObject) else kid
                    if isinstance(kidko, DictionaryObject):
                        if kidko.get("/Type") == "/MCR":
                            mcid = kidko.get("/MCID")
                            stm = kidko.get("/Stm")
                            skey = stm.idnum if stm is not None else "page"
                            t = texts.get((skey, int(mcid)), "") if mcid is not None else ""
                            if t:
                                content_texts.append(t)
                        elif "/K" in kidko:
                            child_nodes.append(kidko)
        joined = " | ".join(content_texts)[:250]
        rows.append({"s": s, "depth": depth,
                     "objgen": list(node.objgen) if hasattr(node, "objgen") else None,
                     "text": joined})
        for child in child_nodes:
            walk(child, depth + 1)

    walk(st["/K"].get_object())
    with open("element-texts.json", "w") as f:
        json.dump(rows, f, indent=1, ensure_ascii=False)
    for row in rows:
        if row["text"]:
            print(f"{'  '*row['depth']}{row['s']} {row['objgen']} :: {row['text'][:160]}")


if __name__ == "__main__":
    main()
