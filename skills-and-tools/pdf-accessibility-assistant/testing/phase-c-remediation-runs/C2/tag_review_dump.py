#!/usr/bin/env python3
"""Map structure elements to their marked-content text for tag review."""
import json, re, sys
import pikepdf
from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject

pdf_path = sys.argv[1] if len(sys.argv) > 1 else 'state-toolonly.pdf'
r = PdfReader(pdf_path)
pdf = pikepdf.open(pdf_path)

mcid_text = {}
for pnum, page in enumerate(pdf.pages, start=1):
    texts = {}
    def parse_stream(data):
        for m in re.finditer(rb'/([A-Za-z0-9]+)\s*<<([^>]*MCID\s+(\d+)[^>]*)>>\s*BDC(.*?)EMC', data, re.S):
            tag = m.group(1).decode()
            mcid = int(m.group(3))
            span = m.group(4)
            buf = []
            for t in re.finditer(rb'\((?:\\.|[^\\()])*\)', span):
                s = t.group(0)[1:-1]
                s = re.sub(rb'\\([()\\])', rb'\1', s)
                buf.append(s.decode('latin-1'))
            # rejoin kerning-split letters: collapse single spaces between single chars
            text = ' '.join(buf)
            text = re.sub(r'(?<=\b\w) (?=\w\b)', '', text)
            texts[(tag, mcid)] = text.strip()
    if '/Contents' in page:
        c = page['/Contents']
        if isinstance(c, pikepdf.Array):
            for s in c:
                parse_stream(s.read_bytes())
        else:
            parse_stream(c.read_bytes())
    mcid_text[pnum] = texts

st = r.trailer['/Root']['/StructTreeRoot'].get_object()
elements = []

def walk(node, depth=0):
    if depth > 14: return
    items = [node[i] for i in range(len(node))] if isinstance(node, ArrayObject) else [node]
    for it in items:
        try: ko = it.get_object()
        except Exception: continue
        if not isinstance(ko, DictionaryObject): continue
        s = str(ko.get('/S', '/?'))
        pg = ko.get('/Pg')
        pgnum = None
        if pg is not None:
            for i, p in enumerate(r.pages):
                if p.indirect_reference and p.indirect_reference.idnum == pg.idnum:
                    pgnum = i + 1; break
        kids = []
        if '/K' in ko:
            kv = ko['/K'].get_object()
            kids = [kv[i] for i in range(len(kv))] if isinstance(kv, ArrayObject) else [kv]
        mcids = [int(k.get_object()) for k in kids
                 if not isinstance((k.get_object() if hasattr(k, 'get_object') else k), DictionaryObject)]
        child_dicts = [(k.get_object() if hasattr(k, 'get_object') else k) for k in kids
                       if isinstance((k.get_object() if hasattr(k, 'get_object') else k), DictionaryObject)]
        text = ''
        if pgnum is not None and mcids:
            parts = []
            for m in mcids:
                parts.append(mcid_text.get(pgnum, {}).get((s.lstrip('/').split('->')[0], m), ''))
            text = ' '.join(p for p in parts if p)
        if s != '/Document':
            elements.append({'page': pgnum, 'tag': s, 'depth': depth, 'mcids': mcids,
                             'text': text, 'alt': str(ko['/Alt']) if '/Alt' in ko else None})
        for ko2 in child_dicts:
            walk(ko2, depth + 1)

walk(st['/K'].get_object())
with open('tag-review-dump.json', 'w') as f:
    json.dump(elements, f, indent=1)
print(f'wrote tag-review-dump.json with {len(elements)} elements')
