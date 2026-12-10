#!/usr/bin/env python3
"""Run-provenance: walk the tagged copy's structure tree and dump
headings, tables, figures, lists, and captions for the tag-review manifest."""
import json
import re
import sys

from pypdf import PdfReader
from pypdf.generic import ArrayObject, ContentStream, DictionaryObject, NumberObject


def get_text(el, mcid_map):
    parts = []
    k = el.get("/K")
    if k is None:
        return ""
    k = k.get_object()
    items = [k[i].get_object() for i in range(len(k))] if isinstance(k, ArrayObject) else [k.get_object()]
    for it in items:
        pg = el.get("/Pg")
        pg_id = pg.indirect_reference.idnum if pg is not None else None
        if isinstance(it, (int, NumberObject)):
            parts.append(mcid_map.get((pg_id, int(it)), ""))
        elif isinstance(it, DictionaryObject):
            mcid = it.get("/MCID")
            if mcid is not None:
                page = it.get("/Pg", pg)
                pid = page.indirect_reference.idnum if page is not None else None
                parts.append(mcid_map.get((pid, int(mcid)), ""))
                continue
            inner = it.get("/K")
            if inner is not None:
                parts.append(get_text(it, mcid_map))
    return " ".join(str(p) for p in parts if p)


def walk(node, page_map, out, mcid_map, depth=0):
    if depth > 30:
        return
    items = [node[i] for i in range(len(node))] if isinstance(node, ArrayObject) else [node]
    for it in items:
        try:
            el = it.get_object()
        except Exception:
            continue
        if not isinstance(el, DictionaryObject):
            continue
        tag = str(el.get("/S", "/?"))
        pg = el.get("/Pg")
        page_no = None
        if pg is not None:
            ref = pg.idnum if hasattr(pg, "idnum") else None
            page_no = page_map.get(ref)
        rec = {"tag": tag, "page": page_no, "alt": str(el["/Alt"]) if "/Alt" in el else None,
               "actual_text": str(el["/ActualText"]) if "/ActualText" in el else None}
        if tag in ("/H1", "/H2", "/H3", "/H4", "/H5", "/H6"):
            rec["text"] = get_text(el, mcid_map)
            out["headings"].append(rec)
        elif tag == "/Table":
            rows = []
            kk = el.get("/K")
            kk = kk.get_object() if kk is not None else ArrayObject()
            row_items = [kk[i].get_object() for i in range(len(kk))] if isinstance(kk, ArrayObject) else [kk]
            for row in row_items:
                if not isinstance(row, DictionaryObject) or str(row.get("/S")) != "/TR":
                    continue
                cells = []
                rk = row.get("/K")
                rk = rk.get_object() if rk is not None else ArrayObject()
                cell_items = [rk[i].get_object() for i in range(len(rk))] if isinstance(rk, ArrayObject) else [rk]
                for cell in cell_items:
                    if not isinstance(cell, DictionaryObject):
                        continue
                    attrs = cell.get("/A")
                    attrs = attrs.get_object() if attrs is not None else {}
                    span_r = attrs.get("/RowSpan")
                    span_c = attrs.get("/ColSpan")
                    scope = attrs.get("/Scope")
                    text = get_text(cell, mcid_map)
                    cells.append({"tag": str(cell.get("/S")), "text": text[:60],
                                  "rowspan": int(span_r) if isinstance(span_r, NumberObject) else (span_r if span_r else None),
                                  "colspan": int(span_c) if isinstance(span_c, NumberObject) else (span_c if span_c else None),
                                  "scope": str(scope) if scope else None})
                rows.append(cells)
            rec["rows"] = rows
            out["tables"].append(rec)
        elif tag == "/Figure":
            rec["text"] = get_text(el, mcid_map)
            out["figures"].append(rec)
        elif tag == "/Caption":
            rec["text"] = get_text(el, mcid_map)
            out["captions"].append(rec)
        elif tag == "/Art":
            rec["text"] = get_text(el, mcid_map)[:80]
            out["art"].append(rec)
        if "/K" in el and tag not in ("/Table",):
            walk(el["/K"].get_object(), page_map, out, mcid_map, depth + 1)


def main():
    path = sys.argv[1]
    out_path = sys.argv[2]
    r = PdfReader(path)
    page_map = {p.indirect_reference.idnum: i + 1 for i, p in enumerate(r.pages)}
    mcid_map = {}
    def parse_tounicode(font_dict):
        cmap = {}
        tu = font_dict.get("/ToUnicode")
        if tu is None:
            return cmap
        data = tu.get_object().get_data().decode("latin-1", "replace")
        for m in re.finditer(r"beginbfchar(.*?)endbfchar", data, re.S):
            for src, dst in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", m.group(1)):
                cmap[int(src, 16)] = "".join(chr(int(dst[j:j+4], 16)) for j in range(0, len(dst), 4))
        for m in re.finditer(r"beginbfrange(.*?)endbfrange", data, re.S):
            for lo, hi, base in re.findall(r"<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>\s*<([0-9A-Fa-f]+)>", m.group(1)):
                lo_i, hi_i, base_i = int(lo, 16), int(hi, 16), int(base, 16)
                for c in range(lo_i, hi_i + 1):
                    cmap[c] = chr(base_i + (c - lo_i))
        return cmap

    for i, page in enumerate(r.pages):
        contents = page.get("/Contents")
        if contents is None:
            continue
        fonts = {}
        res = page.get("/Resources")
        if res is not None:
            for name, f in res.get_object().get("/Font", {}).items():
                fonts[name] = parse_tounicode(f.get_object())
        cs = ContentStream(contents.get_object(), r)
        stack = []
        cur_font = None
        for operands, op in cs.operations:
            if op in (b"BDC", b"BMC") and operands:
                props = operands[-1]
                mcid = None
                try:
                    pd = props.get_object()
                    mcid = pd.get("/MCID")
                except Exception:
                    pass
                stack.append(int(mcid) if mcid is not None else None)
            elif op == b"EMC":
                if stack:
                    stack.pop()
            elif op == b"Tf" and operands:
                cur_font = str(operands[0])
            elif op in (b"Tj", b"TJ", b"'", b'"') and stack and stack[-1] is not None:
                key = (page.indirect_reference.idnum, stack[-1])
                cmap = fonts.get(cur_font, {})

                def decode(s):
                    data = s.encode("latin-1", "replace")
                    if not cmap:
                        return s
                    width = 2 if len(data) % 2 == 0 and max(data) > 255 else 1
                    return "".join(cmap.get(int.from_bytes(data[j:j+width], "big"), "?")
                                   for j in range(0, len(data), width))
                for o in operands:
                    if isinstance(o, str):
                        mcid_map[key] = mcid_map.get(key, "") + decode(o)
                    elif isinstance(o, (list, tuple)):
                        for piece in o:
                            if isinstance(piece, str):
                                mcid_map[key] = mcid_map.get(key, "") + decode(piece)
    st = r.trailer["/Root"]["/StructTreeRoot"].get_object()
    out = {"headings": [], "tables": [], "figures": [], "captions": [], "art": []}
    walk(st["/K"].get_object(), page_map, out, mcid_map)
    with open(out_path, "w") as f:
        json.dump(out, f, indent=2, default=str)
    print(f"headings={len(out['headings'])} tables={len(out['tables'])} "
          f"figures={len(out['figures'])} captions={len(out['captions'])} art={len(out['art'])}")


if __name__ == "__main__":
    main()
