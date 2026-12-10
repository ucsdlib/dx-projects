#!/usr/bin/env python3
"""Deep structure profile for run C5 (provenance, read-only)."""
import json
import sys

from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject


def main(path):
    r = PdfReader(path)
    root = r.trailer["/Root"]
    st = root["/StructTreeRoot"].get_object()

    stats = {
        "elements": 0,
        "mcr_dicts": 0,
        "mcid_ints": 0,
        "elements_without_marked_content": 0,
        "elements_with_alt": 0,
        "elements_with_actualtext": 0,
        "heading_tags": [],
    }

    def has_marked_content(ko):
        if "/K" not in ko:
            return False
        k = ko["/K"].get_object()
        items = list(k) if isinstance(k, ArrayObject) else [k]
        for it in items:
            if isinstance(it, int):
                return True
            try:
                kid = it.get_object()
            except Exception:
                continue
            if isinstance(kid, DictionaryObject):
                if kid.get("/Type") == "/MCR":
                    return True
                if "/K" in kid and has_marked_content(kid):
                    return True
        return False

    def walk(node):
        items = list(node) if isinstance(node, ArrayObject) else [node]
        for it in items:
            try:
                ko = it.get_object()
            except Exception:
                continue
            if not isinstance(ko, DictionaryObject):
                continue
            stats["elements"] += 1
            s = str(ko.get("/S", ""))
            if s.startswith("/H"):
                stats["heading_tags"].append(s)
            if ko.get("/Alt"):
                stats["elements_with_alt"] += 1
            if ko.get("/ActualText"):
                stats["elements_with_actualtext"] += 1
            k = ko.get("/K")
            if k is not None:
                ko_k = k.get_object()
                kids = list(ko_k) if isinstance(ko_k, ArrayObject) else [ko_k]
                for kid in kids:
                    if isinstance(kid, int):
                        stats["mcid_ints"] += 1
                        continue
                    try:
                        kidko = kid.get_object()
                    except Exception:
                        continue
                    if isinstance(kidko, DictionaryObject) and kidko.get("/Type") == "/MCR":
                        stats["mcr_dicts"] += 1
            if k is None or not has_marked_content(ko):
                stats["elements_without_marked_content"] += 1
            if k is not None:
                walk(k)

    walk(st["/K"].get_object())

    links = []
    annots = r.pages[0].get("/Annots")
    if annots:
        for a in annots.get_object():
            ao = a.get_object()
            links.append({
                "subtype": str(ao.get("/Subtype")),
                "rect": [float(x) for x in ao.get("/Rect", [])],
                "action": str(ao.get("/A", {}).get_object().get("/URI", "")) if "/A" in ao else None,
            })

    form = {"has_acroform": "/AcroForm" in root, "fields": []}
    if form["has_acroform"]:
        af = root["/AcroForm"].get_object()
        for f in af.get("/Fields", ArrayObject()).get_object():
            fo = f.get_object()
            form["fields"].append({
                "name": str(fo.get("/T", "")),
                "type": str(fo.get("/FT", "")),
                "tu_tooltip": str(fo.get("/TU", "")) or None,
            })

    out = {"structure": stats, "links": links, "form": form}
    json.dump(out, open("deep-profile.json", "w"), indent=2)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "working-copy.pdf")
