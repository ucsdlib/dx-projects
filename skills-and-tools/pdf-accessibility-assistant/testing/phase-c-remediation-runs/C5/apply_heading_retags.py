#!/usr/bin/env python3
"""Apply approved heading values via /S string retags on verified elements."""
import json
import re
import unicodedata

import pikepdf

SRC = "working-approved.pdf"

# target: (expected current /S, new /S, exact marked-content text)
TARGETS = [
    ("/P", "/H1", "OBSESSIVE-COMPULSIVE DISORDER"),
    ("/H1", "/H2", "EPIDEMIOLOGY"),
    ("/H1", "/H2", "MECHANISMS"),
    ("/P", "/H2", "OUTLOOK"),
    ("/P", "/H2", "MANAGEMENT"),
    ("/P", "/H2", "QUALITY OF LIFE"),
    ("/H1", "/H2", "DIAGNOSIS"),
]


def glyph_to_unicode(name):
    name = str(name).lstrip("/")
    if re.fullmatch(r"uni[0-9A-Fa-f]{4,6}", name):
        return chr(int(name[3:], 16))
    if re.fullmatch(r"u[0-9A-Fa-f]{4,6}", name):
        return chr(int(name[1:], 16))
    try:
        return unicodedata.lookup(name)
    except KeyError:
        return None


def font_decoder(font_dict):
    sub = str(font_dict.get("/Subtype", ""))
    if sub == "/Type0":
        def decode(s):
            data = str(s).encode("latin-1", "replace")
            out = []
            for i in range(0, len(data) - 1, 2):
                cid = (data[i] << 8) | data[i + 1]
                c = chr(cid - 2) if 32 <= cid - 2 < 127 else "\uFFFD"
                out.append(c)
            return "".join(out)
        return decode
    enc = font_dict.get("/Encoding")
    differences = {}
    if enc is not None and not isinstance(enc, str):
        if "/Differences" in enc:
            code = None
            for item in enc["/Differences"]:
                if isinstance(item, (int, float)) or str(item).lstrip("-").isdigit():
                    code = int(item)
                elif code is not None:
                    differences[code] = glyph_to_unicode(item)
                    code += 1
    def decode(s):
        data = str(s).encode("latin-1", "replace")
        out = []
        for b in data:
            u = differences.get(b)
            if u is None:
                u = chr(b) if 32 <= b < 127 else "\uFFFD"
            out.append(u)
        return "".join(out)
    return decode


def main():
    pdf = pikepdf.open(SRC)
    page = pdf.pages[0]
    resources = page.Resources
    fonts = {str(k): font_decoder(v) for k, v in (resources.get("/Font") or {}).items()}
    props = resources.get("/Properties")
    mcid_text = {}
    contents = page.Contents if isinstance(page.Contents, pikepdf.Array) else pikepdf.Array([page.Contents])
    for cs in contents:
        stack = []
        cur = [None]
        for o, op in pikepdf.parse_content_stream(cs):
            s = str(op)
            if s == "BDC":
                p = o[1] if len(o) > 1 else None
                if isinstance(p, pikepdf.String):
                    p = props.get(str(p)) if props is not None else None
                if p is not None and p.get("/MCID") is not None:
                    stack.append((int(p["/MCID"]), []))
            elif s == "EMC":
                if stack:
                    mcid, buf = stack.pop()
                    mcid_text[mcid] = " ".join(x for x in buf if x.strip())
            elif s == "Tf":
                cur[0] = str(o[0])
            elif s in ("Tj", "TJ", "'", '"') and stack:
                dec = fonts.get(cur[0])
                items = o[0] if s == "TJ" else ([o[0]] if s in ("Tj", "'") else o[1:2])
                parts = []
                for item in items:
                    if isinstance(item, pikepdf.String):
                        parts.append(dec(item) if dec else str(item))
                if parts:
                    stack[-1][1].append("".join(parts))

    def elem_text(node):
        out = []
        k = node.get("/K")
        if k is None:
            return ""
        items = list(k) if isinstance(k, pikepdf.Array) else [k]
        for it in items:
            if isinstance(it, int):
                out.append(mcid_text.get(it, ""))
            elif isinstance(it, pikepdf.Dictionary) and str(it.get("/Type", "")) == "/MCR":
                out.append(mcid_text.get(int(it.get("/MCID", -1)), ""))
            elif isinstance(it, pikepdf.Dictionary) and it.get("/K") is not None:
                out.append(elem_text(it))
        return " ".join(x for x in out if x.strip())

    remaining = {t[2]: t for t in TARGETS}
    changes = []

    def walk(node):
        if not isinstance(node, pikepdf.Dictionary):
            return
        text = " ".join(elem_text(node).split())
        text = text.replace("\u2010", "-")
        hit = remaining.pop(text, None) if text in remaining else None
        if hit is not None:
            old_s, new_s, expected = hit
            cur_s = str(node.get("/S", ""))
            if cur_s == old_s:
                node.S = pikepdf.Name(new_s)
                changes.append({"element_objgen": list(node.objgen), "text": expected,
                                "old": cur_s, "new": new_s,
                                "revert": "set /S back to " + cur_s + " on this objgen"})
        k = node.get("/K")
        if k is not None:
            items = list(k) if isinstance(k, pikepdf.Array) else [k]
            for it in items:
                if isinstance(it, pikepdf.Dictionary):
                    walk(it)

    for top in (pdf.Root.StructTreeRoot.K if isinstance(pdf.Root.StructTreeRoot.K, pikepdf.Array) else [pdf.Root.StructTreeRoot.K]):
        walk(top)

    result = {"applied": changes, "unmatched": sorted(remaining.keys())}
    if changes:
        pdf.save(SRC + ".tmp")
    pdf.close()
    if changes:
        import os
        os.replace(SRC + ".tmp", SRC)
    with open("changelog-heading-retags.json", "w") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
    print(json.dumps(result, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
