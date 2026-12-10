#!/usr/bin/env python3
"""Emit actionable link metadata for the Acrobat handoff package."""
import json
from pathlib import Path

from pypdf import PdfReader
from pypdf.generic import ArrayObject, IndirectObject

PDF = Path("state-toolonly.pdf")
OUT = Path("link-accessible-names.json")


def resolve(item):
    return item.get_object() if isinstance(item, IndirectObject) else item


def page_number(reader, page_ref):
    target = resolve(page_ref)
    for number, page in enumerate(reader.pages, 1):
        if resolve(page.indirect_reference) == target:
            return number
    return None


reader = PdfReader(PDF)
tree = reader.trailer["/Root"]["/StructTreeRoot"].get_object()
records = []


def walk(node, depth=0):
    if depth > 20:
        return
    items = [node[i] for i in range(len(node))] if isinstance(node, ArrayObject) else [node]
    for item in items:
        item = resolve(item)
        if not isinstance(item, dict) or str(item.get("/S")) != "/Link":
            if isinstance(item, dict) and "/K" in item:
                walk(resolve(item["/K"]), depth + 1)
            continue

        kids = resolve(item.get("/K")) if "/K" in item else []
        annotation_refs = []
        mcids = []
        for kid in kids if isinstance(kids, ArrayObject) else [kids]:
            kid = resolve(kid)
            if isinstance(kid, dict) and kid.get("/Type") == "/OBJR":
                annotation_refs.append(kid.get("/Obj"))
            elif isinstance(kid, (int,)) or (isinstance(kid, IndirectObject) and isinstance(kid.get_object(), (int,))):
                value = kid.get_object() if isinstance(kid, IndirectObject) else kid
                mcids.append(int(value))

        annotations = []
        for ref in annotation_refs:
            annotation = resolve(ref)
            annotations.append({
                "object_number": ref.idnum if isinstance(ref, IndirectObject) else None,
                "subtype": str(annotation.get("/Subtype")),
                "rect": [float(value) for value in annotation.get("/Rect", [])],
                "uri": str(annotation.get("/A", {}).get("/URI")) if annotation.get("/A") else None,
                "destination": str(annotation.get("/Dest")) if annotation.get("/Dest") else None,
            })

        records.append({
            "page": page_number(reader, item.get("/Pg")),
            "tag_object_number": item.indirect_reference.idnum if isinstance(item, IndirectObject) else None,
            "current_alt": str(item["/Alt"]) if item.get("/Alt") else None,
            "mcids": mcids,
            "annotations": annotations,
        })
        if isinstance(item, dict) and "/K" in item:
            walk(resolve(item["/K"]), depth + 1)


walk(resolve(tree["/K"]))
OUT.write_text(json.dumps(records, ensure_ascii=False, indent=2))
for record in records:
    print(record)
