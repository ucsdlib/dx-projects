"""Provenance: MCID text extraction; pending-buffer capture + XObject recursion."""
import json
from pypdf import PdfReader
from pypdf.generic import (DictionaryObject, ContentStream, NameObject)
from pypdf._page import _get_page_resources, _get_font_resources
from pypdf._text_extraction._text_extractor import TextExtraction, Font

r = PdfReader("state-toolonly.pdf")

def build_fonts(res):
    fr, fnt = {}, {}
    fres = _get_font_resources(res) if res else None
    for name in (fres or {}):
        try:
            fo = fres[name].get_object()
            fr[name] = fo
            fnt[name] = Font.from_font_resource(fo)
        except Exception:
            pass
    return fr, fnt

def process_stream(obj, res, out, depth=0):
    """Returns full decoded text of the stream (blocked or not)."""
    fr, fnt = build_fonts(res)
    ex = TextExtraction()
    ex.initialize_extraction((0, 90, 180, 270), None, fr, fnt)
    try:
        ops = ContentStream(obj, r).operations
    except Exception:
        return ""
    stack = []
    for operands, op in ops:
        if op == b"BDC":
            props = operands[1] if len(operands) > 1 else None
            mcid = props.get("/MCID") if isinstance(props, DictionaryObject) else None
            stack.append(int(mcid) if mcid is not None else None)
            ex.text = ""  # pending text before this block is not part of it
            continue
        if op == b"EMC":
            if stack:
                mcid = stack.pop()
                if mcid is not None and ex.text.strip():
                    out[mcid] = out.get(mcid, "") + ex.text
            ex.text = ""
            continue
        if op == b"Do" and operands and depth < 8:
            xname = operands[0]
            xo = None
            if res is not None:
                xres = res.get("/XObject")
                if xres is not None:
                    xo = xres.get_object().get(str(xname))
            if xo is not None:
                xoo = xo.get_object()
                if xoo.get("/Subtype") == "/Form":
                    xres = xoo.get("/Resources") or res
                    sub = {}
                    sub_text = process_stream(xoo, xres, sub, depth + 1)
                    cur = stack[-1] if stack else None
                    if cur is not None:
                        for k, v in sub.items():
                            if v.strip():
                                out[k] = out.get(k, "") + " " + v
                        if sub_text.strip():
                            ex.text += " " + sub_text.strip()
            continue
        if op == b"TJ" and operands and hasattr(operands[0], "__iter__"):
            for o in operands[0]:
                if isinstance(o, (str, bytes)) and not isinstance(o, NameObject):
                    ex.process_operation(b"Tj", [o])
                if isinstance(o, (int, float)):
                    ex.process_tj_offset(float(o))
        elif op == b"Tj":
            ex.process_operation(b"Tj", operands)
        elif op == b"'" :
            ex.process_operation(b"T*", [])
            ex.process_operation(b"Tj", operands)
        elif op == b'"' and len(operands) >= 3:
            ex.process_operation(b"Tw", [operands[0]])
            ex.process_operation(b"Tc", [operands[1]])
            ex.process_operation(b"T*", [])
            ex.process_operation(b"Tj", operands[2:])
        elif op == b"TD" and len(operands) >= 2:
            if isinstance(operands[1], (int, float)):
                ex.process_operation(b"TL", [-operands[1]])
            ex.process_operation(b"Td", operands)
        else:
            ex.process_operation(op, operands)
    return ex.text

page_maps = []
for p in r.pages:
    out = {}
    process_stream(p.raw_get("/Contents"), _get_page_resources(p), out)
    page_maps.append(out)

with open("page-mcid-full.json", "w") as f:
    json.dump(page_maps, f, indent=1, ensure_ascii=False)
nonempty = sum(len({k: v for k, v in m.items() if v.strip()}) for m in page_maps)
print("pages:", len(page_maps), "non-empty mcid texts:", nonempty)
print("p1 mcid10:", repr(page_maps[0].get(10, "").strip()))
print("p1 sample:", {k: v.strip()[:40] for k, v in list(page_maps[0].items())[:6]})
