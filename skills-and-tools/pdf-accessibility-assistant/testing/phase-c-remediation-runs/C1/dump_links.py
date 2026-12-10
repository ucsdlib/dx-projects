"""Provenance: extract Link element text + /Alt for the tag-review manifest."""
import json
from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject
from pypdf._page import _get_page_resources, _get_font_resources
from pypdf._text_extraction._text_extractor import TextExtraction, Font
from pypdf.generic import ContentStream, NameObject

r = PdfReader("state-toolonly.pdf")
page_ids = {p.indirect_reference.idnum: i + 1 for i, p in enumerate(r.pages)}

def page_mcid_text(page):
    res = _get_page_resources(page)
    fres = _get_font_resources(res)
    fr, fnt = {}, {}
    for name in (fres or {}):
        try:
            fo = fres[name].get_object()
            fr[name] = fo
            fnt[name] = Font.from_font_resource(fo)
        except Exception:
            pass
    ex = TextExtraction()
    ex.initialize_extraction((0, 90, 180, 270), None, fr, fnt)
    ops = ContentStream(page.raw_get("/Contents"), r).operations
    out, stack = {}, []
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
                    if seg.strip():
                        out[mcid] = seg
            continue
        if op == b"TJ" and operands and hasattr(operands[0], "__iter__"):
            for o in operands[0]:
                if isinstance(o, (str, bytes)) and not isinstance(o, NameObject):
                    ex.process_operation(b"Tj", [o])
                if isinstance(o, (int, float)):
                    ex.process_tj_offset(float(o))
        elif op == b"Tj":
            ex.process_operation(b"Tj", operands)
        elif op == b"TD" and len(operands) >= 2:
            if isinstance(operands[1], (int, float)):
                ex.process_operation(b"TL", [-operands[1]])
            ex.process_operation(b"Td", operands)
        else:
            ex.process_operation(op, operands)
    return out

page_maps = [page_mcid_text(p) for p in r.pages]

st = r.trailer["/Root"]["/StructTreeRoot"].get_object()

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

def stm_mcid_text(stm_ref, mcid):
    try:
        ops = ContentStream(stm_ref.get_object(), r).operations
    except Exception:
        return ""
    stack, buf = [], []
    for operands, op in ops:
        if op == b"BDC":
            props = operands[1] if len(operands) > 1 else None
            m = props.get("/MCID") if isinstance(props, DictionaryObject) else None
            stack.append(int(m) if m is not None else None)
            continue
        if op == b"EMC":
            if stack and stack[-1] == mcid:
                return "".join(buf).strip()
            if stack:
                stack.pop()
            continue
        if stack and stack[-1] == mcid:
            if op == b"TJ" and operands and hasattr(operands[0], "__iter__"):
                for o in operands[0]:
                    if isinstance(o, (str, bytes)):
                        buf.append(str(o))
            elif op == b"Tj" and operands:
                buf.append(str(operands[0]))
    return "".join(buf).strip()

def node_mcid_texts(node, pg):
    texts = []
    for c in kids(node):
        if isinstance(c, int):
            texts.append(page_maps[pg - 1].get(c, "") if pg and pg - 1 < len(page_maps) else "")
        elif isinstance(c, DictionaryObject) and c.get("/S") is None and c.get("/MCID") is not None:
            stm = c.get("/Stm")
            if stm is not None:
                texts.append(stm_mcid_text(stm, int(c["/MCID"])))
            else:
                texts.append(page_maps[pg - 1].get(int(c["/MCID"]), "") if pg and pg - 1 < len(page_maps) else "")
    return " ".join(t.strip() for t in texts if t and t.strip())

links = []
def walk(node):
    if not isinstance(node, DictionaryObject):
        return
    if str(node.get("/S")) == "/Link":
        pg = page_of(node)
        links.append({"page": pg, "alt": str(node.get("/Alt")) if node.get("/Alt") else None,
                      "text": node_mcid_texts(node, pg)})
    for c in kids(node):
        walk(c)

for top in kids(st):
    walk(top)

with open("link-details.json", "w") as f:
    json.dump(links, f, indent=1, ensure_ascii=False)
from collections import Counter
c = Counter(l["alt"] for l in links)
print("links:", len(links), "alt kinds:", dict(c))
withtext = [l for l in links if l["text"]]
print("links with extracted visible text:", len(withtext))
for l in links[:25]:
    print(f"p{l['page']} alt={l['alt']!r} text={l['text'][:60]!r}")
