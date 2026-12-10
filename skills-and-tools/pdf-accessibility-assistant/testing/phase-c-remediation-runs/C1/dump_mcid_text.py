"""Provenance: map structure-tree MCR refs (page or /Stm streams) to text."""
import json
from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, ContentStream, IndirectObject

SRC = "state-toolonly.pdf"
r = PdfReader(SRC)
stream_cache = {}

def parse_stream_ops(stm_ref, page):
    try:
        key = stm_ref.idnum
    except Exception:
        key = None
    if key is not None and key in stream_cache:
        return stream_cache[key]
    try:
        obj = stm_ref.get_object() if stm_ref is not None else page.get_contents()
        ops = ContentStream(obj, r).operations
    except Exception:
        ops = []
    if key is not None:
        stream_cache[key] = ops
    return ops

def mcid_text_from_ops(ops, mcid):
    stack = []
    for operands, op in ops:
        if op == b"BDC":
            props = operands[1] if len(operands) > 1 else None
            if isinstance(props, DictionaryObject) and props.get("/MCID") is not None:
                try:
                    stack.append((int(props["/MCID"]), []))
                except Exception:
                    stack.append((None, []))
        elif op == b"EMC":
            if stack:
                m, buf = stack.pop()
                if m == mcid:
                    return " ".join(x.strip() for x in buf if x and x.strip())
        elif op in (b"Tj", b"TJ") and stack:
            parts = []
            items = operands[0] if op == b"TJ" else [operands[0]]
            for item in items:
                if isinstance(item, str):
                    parts.append(item)
                elif isinstance(item, bytes):
                    parts.append(item.decode("latin-1", "replace"))
            stack[-1][1].append("".join(parts))
    return ""

root = r.trailer["/Root"]
st = root["/StructTreeRoot"].get_object()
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
        pgo = node.get("/Pg")
        page_ops = None
        for c in kids(node):
            mcid = None
            stm = None
            if isinstance(c, int):
                mcid = c
            elif isinstance(c, DictionaryObject) and c.get("/S") is None:
                if c.get("/MCID") is not None:
                    mcid = int(c["/MCID"])
                    stm = c.get("/Stm")
            if mcid is None:
                continue
            if stm is not None:
                t = mcid_text_from_ops(parse_stream_ops(stm, None), mcid)
            else:
                if page_ops is None:
                    page_ops = parse_stream_ops(None, pgo.get_object() if pgo else None)
                t = mcid_text_from_ops(page_ops, mcid)
            if t:
                texts.append(t)
        rows.append({"tag": s, "page": pg, "text": " ".join(texts)[:150]})
    for c in kids(node):
        walk(c)

for top in kids(st):
    walk(top)

with open("heading-texts.json", "w") as f:
    json.dump(rows, f, indent=1, ensure_ascii=False)
print("dumped", len(rows), "headings")
for row in rows:
    print(f"{row['tag']} p{row['page']} :: {row['text'][:110]}")
