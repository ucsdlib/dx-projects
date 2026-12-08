"""Read-only tag-tree dump for run B3 (ad-hoc provenance script per skill tooling reference)."""
import json, sys
from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject

path = sys.argv[1]
r = PdfReader(path)
root = r.trailer['/Root'].get_object()
st = root.get('/StructTreeRoot', {}).get_object() if '/StructTreeRoot' in root else None
if st is None:
    print('NO STRUCT TREE'); sys.exit(0)
rolemap = st.get('/RoleMap')
rm = rolemap.get_object() if rolemap is not None else {}

def resolve_role(s):
    key = str(s)
    return rm.get(key, key)

def walk(node, depth=0, out=None, page_ctx=None):
    if out is None: out = []
    if depth > 14: return out
    items = list(node) if isinstance(node, ArrayObject) else [node]
    for it in items:
        ko = it.get_object() if isinstance(it, IndirectObject) else it
        if not isinstance(ko, DictionaryObject): continue
        stype = ko.get('/S')
        etype = ko.get('/Type')
        entry = {
            'type': str(etype) if etype else None,
            's': str(stype) if stype else None,
            'resolved': resolve_role(stype) if stype else None,
            'depth': depth,
            'page': str(ko.get('/Pg')) if '/Pg' in ko else None,
            'alt': str(ko.get('/Alt')) if '/Alt' in ko else None,
            'actual': str(ko.get('/ActualText')) if '/ActualText' in ko else None,
            'lang': str(ko.get('/Lang')) if '/Lang' in ko else None,
            'kids': [],
        }
        if '/K' in ko:
            walk(ko['/K'].get_object(), depth+1, entry['kids'], page_ctx)
        out.append(entry)
    return out

tree = walk(st.get('/K').get_object())
print(json.dumps({'rolemap': {str(k): str(v) for k, v in rm.items()}, 'tree': tree}, indent=2, default=str))
