import json

from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject


def resolve_role(name, rolemap):
    key = str(name)
    if rolemap and key in rolemap:
        return str(rolemap[key].get_object())
    return key


def walk(node, rolemap, depth, stats, elements, page_map, maxdepth=40):
    if depth > maxdepth:
        return
    items = [node[i] for i in range(len(node))] if isinstance(node, ArrayObject) else [node]
    for it in items:
        try:
            ko = it.get_object()
        except Exception:
            continue
        if not isinstance(ko, DictionaryObject):
            continue
        raw_s = ko.get("/S")
        s = resolve_role(raw_s, rolemap) if raw_s is not None else None
        if s:
            stats[s] = stats.get(s, 0) + 1
            pg = ko.get("/Pg")
            pg_ref = str(pg.idnum) if pg is not None and hasattr(pg, "idnum") else None
            entry = {
                "s": s,
                "page_ref": pg_ref,
                "alt": str(ko.get("/Alt")) if ko.get("/Alt") is not None else None,
                "actual_text": str(ko.get("/ActualText")) if ko.get("/ActualText") is not None else None,
                "lang": str(ko.get("/Lang")) if ko.get("/Lang") is not None else None,
            }
            elements.append(entry)
        if "/K" in ko:
            walk(ko["/K"].get_object(), rolemap, depth + 1, stats, elements, page_map, maxdepth)


reader = PdfReader("239266096_working.pdf")
root = reader.trailer["/Root"].get_object()
st = root["/StructTreeRoot"].get_object()
rolemap = st.get("/RoleMap")
if isinstance(rolemap, DictionaryObject):
    rolemap = rolemap.get_object()
else:
    rolemap = None

page_id_to_num = {}
for i, page in enumerate(reader.pages):
    page_id_to_num[page.indirect_reference.idnum] = i + 1

stats = {}
elements = []
walk(st["/K"].get_object(), rolemap, 0, stats, elements, page_id_to_num)

for e in elements:
    e["page"] = page_id_to_num.get(e["page_ref"]) if e["page_ref"] else None
    del e["page_ref"]

result = {"tag_counts": stats, "rolemap": {str(k): str(v.get_object()) for k, v in (rolemap or {}).items()}, "n_elements": len(elements)}
with open("analysis_structure.json", "w") as f:
    json.dump(result, f, indent=2)
print(json.dumps(result, indent=2))

# Detailed listing of figure, link, table, heading elements
detail = [e for e in elements if e["s"] in ("/Figure", "/Link", "/Table", "/H1", "/H2", "/H3", "/H4", "/H5", "/H6", "/L", "/Formula", "/Note", "/P")]
with open("analysis_elements_detail.json", "w") as f:
    json.dump(detail, f, indent=2)
print("detail elements:", len(detail))
