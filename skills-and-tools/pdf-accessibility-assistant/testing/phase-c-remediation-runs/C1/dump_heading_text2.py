"""Provenance: MCID-aware text extraction replicating pypdf's _extract_text loop."""
import json
from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, NameObject, ContentStream
from pypdf._page import _get_page_resources, _get_font_resources, _TraversalState
from pypdf._text_extraction._text_extractor import TextExtraction, Font

SRC = "state-toolonly.pdf"
r = PdfReader(SRC)

def page_mcid_text(page):
    resources = _get_page_resources(page)
    font_resources, fonts = {}, {}
    if res := _get_font_resources(resources):
        for name in res:
            try:
                fo = res[name].get_object()
                font_resources[name] = fo
                fonts[name] = Font.from_font_resource(fo)
            except Exception:
                pass
    ex = TextExtraction()
    ex.initialize_extraction((0, 90, 180, 270), None, font_resources, fonts)
    ops = ContentStream(page.raw_get("/Contents"), r).operations
    stack = []
    out = {}
    for operands, op in ops:
        if op == b"BDC":
            props = operands[1] if len(operands) > 1 else None
            mcid = props.get("/MCID") if isinstance(props, DictionaryObject) else None
            stack.append((int(mcid) if mcid is not None else None, len(ex.output)))
            continue
        if op == b"EMC":
            if stack:
                mcid, start = stack.pop()
                if mcid is not None:
                    seg = ex.output[start:]
                    out[mcid] = out.get(mcid, "") + seg
            continue
        if op == b"'" :
            ex.process_operation(b"T*", [])
            ex.process_operation(b"Tj", operands)
        elif op == b'"' and len(operands) >= 3:
            ex.process_operation(b"Tw", [operands[0]])
            ex.process_operation(b"Tc", [operands[1]])
            ex.process_operation(b"T*", [])
            ex.process_operation(b"Tj", operands[2:])
        elif op == b"TJ":
            if operands and isinstance(operands[0], ArrayObject):
                for o in operands[0]:
                    if isinstance(o, (str, bytes)) and not isinstance(o, NameObject):
                        ex.process_operation(b"Tj", [o])
                    if isinstance(o, (int, float)):
                        ex.process_tj_offset(float(o))
        elif op == b"TD" and len(operands) >= 2:
            if isinstance(operands[1], (int, float)):
                ex.process_operation(b"TL", [-operands[1]])
            ex.process_operation(b"Td", operands)
        else:
            ex.process_operation(op, operands)
    return out

page_maps = [page_mcid_text(p) for p in r.pages]

st = r.trailer["/Root"]["/StructTreeRoot"].get_object()
page_ids = {p.indirect_reference.idnum: i + 1 for i, p in enumerate(r.pages)}

def kids(node):
    k = node.get("/K")
    if k is None:
        return []
    k = k.get_object()
    if isinstance(k, ArrayObject):
        return [x.get_object() for x in k]
    return [k.get_object()]

def page_of(node):
    pg = node.get("/Pg")
    try:
        return page_ids.get(pg.idnum) if pg is not None else None
    except Exception:
        return None

rows = []
def walk(node):
    if not isinstance(node, DictionaryObject):
        return
    s = str(node.get("/S", "?"))
    if s in ("/H1", "/H2", "/H3", "/H4", "/H5", "/H6"):
        pg = page_of(node)
        texts = []
        for c in kids(node):
            if isinstance(c, int):
                pgn = (pg or 0) - 1
                if 0 <= pgn < len(page_maps):
                    texts.append(page_maps[pgn].get(c, ""))
            elif isinstance(c, DictionaryObject) and c.get("/S") is None and c.get("/MCID") is not None:
                mcid = int(c["/MCID"])
                stm = c.get("/Stm")
                if stm is not None:
                    # reuse same extractor path on the separate stream
                    from pypdf._page import _get_page_resources as grp  # same resources as page
                    pgo = node.get("/Pg").get_object() if node.get("/Pg") else None
                    res = grp(pgo) if pgo is not None else {}
                    fr, fnt = {}, {}
                    if res2 := _get_font_resources(res):
                        for name in res2:
                            try:
                                fo = res2[name].get_object()
                                fr[name] = fo
                                fnt[name] = Font.from_font_resource(fo)
                            except Exception:
                                pass
                    ex = TextExtraction()
                    ex.initialize_extraction((0, 90, 180, 270), None, fr, fnt)
                    sops = ContentStream(stm.get_object(), r).operations
                    for operands, op in sops:
                        if op == b"BDC":
                            continue
                        if op == b"EMC":
                            continue
                        if op == b"TJ":
                            if operands and isinstance(operands[0], ArrayObject):
                                for o in operands[0]:
                                    if isinstance(o, (str, bytes)) and not isinstance(o, NameObject):
                                        ex.process_operation(b"Tj", [o])
                                    if isinstance(o, (int, float)):
                                        ex.process_tj_offset(float(o))
                        elif op in (b"Tj",):
                            ex.process_operation(b"Tj", operands)
                        else:
                            ex.process_operation(op, operands)
                    texts.append(ex.text)
        rows.append({"tag": s, "page": pg, "text": " ".join(t.strip() for t in texts if t and t.strip())[:160]})
    for c in kids(node):
        walk(c)

for top in kids(st):
    walk(top)

with open("heading-texts.json", "w") as f:
    json.dump(rows, f, indent=1, ensure_ascii=False)
print("dumped", len(rows), "headings")
for row in rows:
    print(f"{row['tag']} p{row['page']} :: {row['text'][:110]}")
