#!/usr/bin/env python3
"""Read-only PDF accessibility inspection. Outputs a JSON profile.

Usage: python3 inspect_structure.py <file.pdf> [output.json]
Requires pypdf. Never modifies the input file.
"""
import json
import sys

from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject


def walk(node, depth=0, stats=None, elements=None, maxdepth=8):
    if stats is None:
        stats = {}
    if elements is None:
        elements = []
    if depth > maxdepth:
        return stats, elements
    if isinstance(node, ArrayObject):
        items = [node[i] for i in range(len(node))]
    else:
        items = [node]
    for it in items:
        try:
            ko = it.get_object()
        except Exception:
            continue
        if not isinstance(ko, DictionaryObject):
            continue
        s = str(ko.get("/S", "/?"))
        stats[s] = stats.get(s, 0) + 1
        if depth <= 1:
            elements.append({
                "tag": s,
                "alt": str(ko["/Alt"]) if "/Alt" in ko else None,
                "page": str(ko.get("/Pg", "?")).split()[-1] if "/Pg" in ko else None,
            })
        if "/K" in ko:
            walk(ko["/K"].get_object(), depth + 1, stats, elements, maxdepth)
    return stats, elements


def meaningful_structure(stats):
    """True when the tree has real content elements, not just containers."""
    containers = {"/Document", "/Part", "/Art", "/Sect", "/Div"}
    return any(c not in containers for c in stats)


def main():
    if len(sys.argv) < 2:
        sys.exit("usage: inspect_structure.py <file.pdf> [output.json]")
    path = sys.argv[1]
    r = PdfReader(path)
    root = r.trailer["/Root"]
    md = r.metadata or {}
    marked = None
    if "/MarkInfo" in root:
        mi = root["/MarkInfo"].get_object()
        marked = bool(mi.get("/Marked")) if "/Marked" in mi else None
    struct_stats, top_elements = {}, []
    has_tree = "/StructTreeRoot" in root
    if has_tree:
        st = root["/StructTreeRoot"].get_object()
        if "/K" in st:
            struct_stats, top_elements = walk(st["/K"].get_object())
    pages_text = []
    for i, page in enumerate(r.pages):
        try:
            t = page.extract_text() or ""
        except Exception:
            t = ""
        pages_text.append({"page": i + 1, "extractable_chars": len(t.strip())})
    profile = {
        "file": path,
        "pages": len(r.pages),
        "title": str(md.get("/Title")) if md.get("/Title") else None,
        "producer": str(md.get("/Producer")) if md.get("/Producer") else None,
        "creator": str(md.get("/Creator")) if md.get("/Creator") else None,
        "lang": str(root.get("/Lang")) if root.get("/Lang") else None,
        "marked": marked,
        "has_structtree": has_tree,
        "structure_meaningful": meaningful_structure(struct_stats) if has_tree else False,
        "structure_tag_counts": struct_stats,
        "structure_top_elements": top_elements[:40],
        "has_acroform": "/AcroForm" in root,
        "encrypted": r.is_encrypted,
        "outline_entries": len(r.outline) if r.outline else 0,
        "pages_text": pages_text,
    }
    out = json.dumps(profile, indent=2, default=str)
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w") as f:
            f.write(out)
        print(f"wrote {sys.argv[2]}")
    else:
        print(out)


if __name__ == "__main__":
    main()
