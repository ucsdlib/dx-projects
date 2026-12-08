from collections import Counter, defaultdict
from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject

PDF = "239266096.working.pdf"

r = PdfReader(PDF)

print("=== DOCUMENT LEVEL ===")
print("pages:", len(r.pages))
print("encrypted:", r.is_encrypted)
meta = r.metadata or {}
for k in ["/Title", "/Author", "/Subject", "/Keywords", "/Creator", "/Producer"]:
    print(f"info {k}: {meta.get(k)!r}")

root = r.trailer["/Root"]
print("catalog /Lang:", root.get("/Lang"))
markinfo = root.get("/MarkInfo")
print("/MarkInfo:", markinfo.get_object() if markinfo else None)
print("/StructTreeRoot present:", "/StructTreeRoot" in root)
print("/AcroForm present:", "/AcroForm" in root)
try:
    print("outline entries:", len(r.outline))
except Exception as e:
    print("outline: error", e)

try:
    xmp = r.xmp_metadata
    if xmp:
        print("xmp dc:title:", xmp.dc_title)
        print("xmp pdf:Keywords:", xmp.pdf_keywords)
        print("xmp dc:format:", xmp.dc_format)
    else:
        print("xmp: none")
except Exception as e:
    print("xmp: error", e)

print()
print("=== TEXT LAYER ===")
for i, page in enumerate(r.pages):
    try:
        text = page.extract_text() or ""
    except Exception as e:
        text = ""
        print(f"  p{i+1}: extract error {e}")
    n = len(text.strip())
    preview = " ".join(text.split())[:120]
    print(f"p{i+1}: {n} chars | {preview!r}")

if "/StructTreeRoot" not in root:
    print()
    print("NO STRUCT TREE")
    raise SystemExit

st = root["/StructTreeRoot"].get_object()
rolemap = st.get("/RoleMap")
rolemap = rolemap.get_object() if rolemap else None
print()
print("=== STRUCT TREE ===")
print("RoleMap:", dict(rolemap) if rolemap else None)

page_ids = {}
for i, p in enumerate(r.pages):
    page_ids[p.indirect_reference.idnum] = i + 1

tag_counts = Counter()
pages_seen = set()
fig_no_alt = []
heading_seq = []
elements = []

def walk(node, depth=0, path="K"):
    if depth > 40:
        return
    items = [node[i] for i in range(len(node))] if isinstance(node, ArrayObject) else [node]
    for idx, it in enumerate(items):
        try:
            ko = it.get_object()
        except Exception:
            continue
        if not isinstance(ko, DictionaryObject):
            continue
        s = str(ko.get("/S", "/?"))
        if rolemap and s in rolemap:
            s = f"{s}->{rolemap[s]}"
        tag_counts[s] += 1
        pg = ko.get("/Pg")
        pg_num = page_ids.get(pg.idnum if pg else None)
        if pg_num:
            pages_seen.add(pg_num)
        alt = ko.get("/Alt")
        actual = ko.get("/ActualText")
        lang = ko.get("/Lang")
        if s.startswith("/H"):
            heading_seq.append((s, pg_num))
        if s == "/Figure":
            altv = str(alt) if alt else None
            if altv:
                fig_no_alt.append(("alt", pg_num, altv[:100]))
            elif actual:
                fig_no_alt.append(("actualtext", pg_num, str(actual)[:100]))
            else:
                fig_no_alt.append(("none", pg_num, None))
        elements.append((path + f"[{idx}]", s, pg_num, alt, actual, lang))
        if "/K" in ko:
            walk(ko["/K"].get_object(), depth + 1, path + f"[{idx}].K")

walk(st["/K"].get_object())
print("tag counts:", dict(sorted(tag_counts.items())))
print("pages covered by tree:", sorted(pages_seen))
print("heading sequence:", heading_seq)
print("figures:", fig_no_alt)
missing = set(range(1, len(r.pages) + 1)) - pages_seen
print("pages missing from tree:", sorted(missing))

print()
print("=== FULL ELEMENT LIST (page, tag) ===")
for path, s, pg, alt, actual, lang in elements:
    extras = []
    if alt: extras.append("ALT")
    if actual: extras.append("AT")
    if lang: extras.append(f"lang={lang}")
    print(f"{path} p{pg} {s} {' '.join(extras)}")
