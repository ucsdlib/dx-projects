import json

from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject


reader = PdfReader("239266096_working.pdf")
root = reader.trailer["/Root"].get_object()
st = root["/StructTreeRoot"].get_object()

kids = st["/K"].get_object()["/K"]
parts_detail = []
for idx, kid in enumerate(kids.get_object()):
    ko = kid.get_object()
    part = {"index": idx}
    k = ko.get("/K")
    if k is None:
        part["k"] = None
    else:
        kobj = k.get_object()
        if isinstance(kobj, ArrayObject):
            inner = []
            for item in kobj:
                io = item.get_object() if isinstance(item, IndirectObject) else item
                if isinstance(io, DictionaryObject):
                    inner.append({str(key): str(io.get(key)) for key in io.keys()})
                elif isinstance(io, ArrayObject):
                    inner.append(["array", len(io)])
                else:
                    inner.append(str(io))
            part["k"] = inner
        elif isinstance(kobj, DictionaryObject):
            part["k"] = {str(key): str(kobj.get(key)) for key in kobj.keys()}
        else:
            part["k"] = str(kobj)
    parts_detail.append(part)

has_parent_tree = "/ParentTree" in st

# XMP metadata
xmp_text = None
md = root.get("/Metadata")
if md is not None:
    try:
        xmp_text = md.get_object().get_data().decode("latin-1", errors="replace")
    except Exception as e:
        xmp_text = f"<error: {e}>"

# Images per page
images = []
for i, page in enumerate(reader.pages):
    res = page.get("/Resources")
    if res is None:
        continue
    res = res.get_object()
    xo = res.get("/XObject")
    if xo is None:
        continue
    xo = xo.get_object()
    for name in xo.keys():
        obj = xo[name].get_object()
        sub = obj.get("/Subtype")
        if str(sub) == "/Image":
            images.append({"page": i + 1, "name": str(name), "w": obj.get("/Width"), "h": obj.get("/Height"), "filter": str(obj.get("/Filter"))})

out = {"parent_tree": has_parent_tree, "parts": parts_detail, "xmp_head": (xmp_text[:3000] if xmp_text else None), "images": images}
with open("analysis_parts_images.json", "w") as f:
    json.dump(out, f, indent=2, default=str)
print(json.dumps(out, indent=2, default=str))
