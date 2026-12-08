#!/usr/bin/env python3
"""Structure and metadata analysis per the pdf-accessibility-assistant checklist."""

import json
import sys
from collections import Counter

from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject

PATH = sys.argv[1] if len(sys.argv) > 1 else "working-copy.pdf"

reader = PdfReader(PATH)
root = reader.trailer["/Root"].get_object()


def resolve(obj):
    try:
        return obj.get_object()
    except Exception:
        return None


def page_index_of(ref):
    if not isinstance(ref, IndirectObject):
        return None
    for i, page in enumerate(reader.pages):
        if page.indirect_reference == ref:
            return i + 1
    return None


def check_text_layer():
    print("== TEXT LAYER ==")
    empty_pages = []
    for i, page in enumerate(reader.pages, 1):
        try:
            txt = page.extract_text() or ""
        except Exception as ex:
            txt = ""
            print(f"  page {i}: extract error {ex}")
        if len(txt.strip()) < 10:
            empty_pages.append(i)
        if i <= 3:
            preview = txt.strip()[:120].replace("\n", " | ")
            print(f"  page {i} preview: {preview!r}")
    print("image_only_or_empty_pages:", empty_pages)
    print("== PAGE 1 TEXT (first 600 chars) ==")
    print((reader.pages[0].extract_text() or "")[:600])


# --- Document-level metadata ---
info = reader.metadata or {}
print("== DOCUMENT ==")
print(json.dumps({
    "title": str(info.get("/Title", "")),
    "author": str(info.get("/Author", "")),
    "producer": str(info.get("/Producer", "")),
    "creator": str(info.get("/Creator", "")),
    "creation_date": str(info.get("/CreationDate", "")),
    "mod_date": str(info.get("/ModDate", "")),
}, indent=1))

catalog = root
print("catalog_lang:", catalog.get("/Lang", "MISSING"))
mark_info = resolve(catalog.get("/MarkInfo")) or {}
print("marked:", mark_info.get("/Marked", "MISSING"))
struct_tree = resolve(catalog.get("/StructTreeRoot"))
print("struct_tree_present:", struct_tree is not None)
print("encrypted:", reader.is_encrypted)
print("page_count:", len(reader.pages))

role_map = {}
if struct_tree and "/RoleMap" in struct_tree:
    rm = resolve(struct_tree["/RoleMap"]) or {}
    role_map = {str(k): str(v) for k, v in rm.items()}
print("role_map:", role_map)

acro = resolve(catalog.get("/AcroForm"))
if acro is None:
    print("acroform: none")
else:
    fields = resolve(acro.get("/Fields")) or []
    print(f"acroform: {len(fields)} field(s)")

try:
    outline = reader.outline
    count = sum(1 for _ in outline) if outline else 0
except Exception:
    outline, count = None, 0
print("outline_present:", bool(outline), "top_level_entries:", count)

try:
    xmp = reader.xmp_metadata
    if xmp:
        print("xmp_dc_title:", xmp.dc_title)
        print("xmp_pdf_keywords:", xmp.pdf_keywords)
        print("xmp_dc_format:", xmp.dc_format)
    else:
        print("xmp: none")
except Exception as e:
    print("xmp: unreadable", e)

if struct_tree is None:
    print("== STRUCTURE: NONE (untagged document) ==")
    check_text_layer()
    sys.exit(0)

elements = []


def walk(node, depth=0, maxdepth=64):
    if depth > maxdepth:
        return
    items = list(node) if isinstance(node, ArrayObject) else [node]
    for it in items:
        ko = resolve(it)
        if not isinstance(ko, DictionaryObject):
            continue
        s = str(ko.get("/S", "/?"))
        tag = role_map.get(s, s)
        pg = page_index_of(ko.get("/Pg")) if "/Pg" in ko else None
        elements.append({
            "tag": tag,
            "page": pg,
            "alt": str(ko.get("/Alt")) if "/Alt" in ko else None,
            "actual_text": str(ko.get("/ActualText")) if "/ActualText" in ko else None,
            "lang": str(ko.get("/Lang")) if "/Lang" in ko else None,
            "depth": depth,
        })
        if "/K" in ko:
            walk(resolve(ko["/K"]), depth + 1, maxdepth)


walk(resolve(struct_tree["/K"]) if "/K" in struct_tree else [])

tag_counts = Counter(e["tag"] for e in elements)
print("== STRUCTURE ==")
print("total_elements:", len(elements))
print("tag_counts:", dict(sorted(tag_counts.items())))
pages_with_tags = sorted({e["page"] for e in elements if e["page"]})
missing = [p for p in range(1, len(reader.pages) + 1) if p not in pages_with_tags]
print("pages_without_tags:", missing)

headings = [e for e in elements if e["tag"] in ("H1", "H2", "H3", "H4", "H5", "H6")]
print("headings:", [(h["tag"], h["page"]) for h in headings])
levels = [int(h["tag"][1]) for h in headings]
skipped = []
for i in range(1, len(levels)):
    if levels[i] > levels[i - 1] + 1:
        skipped.append((headings[i - 1]["tag"], headings[i]["tag"], headings[i]["page"]))
print("skipped_heading_levels:", skipped)

tables = [e for e in elements if e["tag"] == "Table"]
print("tables:", len(tables))
for t in tables:
    idx = elements.index(t)
    base_depth = t["depth"]
    sub = Counter()
    for e in elements[idx + 1:]:
        if e["depth"] <= base_depth:
            break
        sub[e["tag"]] += 1
    print(f"  table p.{t['page']}: {dict(sub)}")

lists = [e for e in elements if e["tag"] == "L"]
print(f"lists: {len(lists)} list(s), {tag_counts.get('LI', 0)} LI, "
      f"{tag_counts.get('Lbl', 0)} Lbl, {tag_counts.get('LBody', 0)} LBody")

figures = [e for e in elements if e["tag"] == "Figure"]
no_alt = [f for f in figures if not f["alt"]]
print(f"figures: {len(figures)}; with_alt={len(figures) - len(no_alt)}; without_alt={len(no_alt)}")
for f in figures[:40]:
    print(f"  Figure p.{f['page']} alt={(f['alt'] or '')[:80]!r}")

link_annots = 0
for page in reader.pages:
    annots = resolve(page.get("/Annots")) or []
    for a in annots:
        ao = resolve(a)
        if isinstance(ao, DictionaryObject) and str(ao.get("/Subtype")) == "/Link":
            link_annots += 1
print("link_annotations:", link_annots)

langs = [e for e in elements if e["lang"]]
print("elements_with_lang_attr:", len(langs), [(e["tag"], e["page"], e["lang"]) for e in langs[:20]])

arts = [e for e in elements if e["tag"] == "Artifact" or e["tag"].startswith("/Artifact")]
print("artifact_elements_in_tree:", len(arts))

check_text_layer()
