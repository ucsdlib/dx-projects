#!/usr/bin/env python3
"""Tier 1 extras for run C5: DisplayDocTitle and /Tabs S (provenance)."""
import json
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (
    BooleanObject,
    DictionaryObject,
    NameObject,
    NumberObject,
)


def main(path):
    src = PdfReader(path)
    root = src.trailer["/Root"]
    changes = []

    old_vp = root.get("/ViewerPreferences")
    old_ddt = None
    if old_vp is not None:
        old_ddt = old_vp.get_object().get("/DisplayDocTitle")
    if old_ddt is not True:
        changes.append({"field": "/ViewerPreferences /DisplayDocTitle", "old": str(old_ddt), "new": "true"})

    old_tabs = root.get("/Tabs")
    if str(old_tabs) != "/S":
        changes.append({"field": "/Tabs", "old": str(old_tabs), "new": "/S"})

    if not changes:
        print(json.dumps({"changes": [], "note": "already set"}))
        return

    w = PdfWriter(clone_from=path)
    wroot = w._root_object
    vp = wroot.get("/ViewerPreferences")
    if vp is None:
        wroot[NameObject("/ViewerPreferences")] = DictionaryObject()
        vp = wroot["/ViewerPreferences"]
    vp = vp.get_object() if hasattr(vp, "get_object") else vp
    vp[NameObject("/DisplayDocTitle")] = BooleanObject(True)
    wroot[NameObject("/Tabs")] = NameObject("/S")
    with open(path, "wb") as f:
        w.write(f)

    chk = PdfReader(path)
    croot = chk.trailer["/Root"]
    ver = {
        "display_doctitle": str(croot.get("/ViewerPreferences", DictionaryObject()).get_object().get("/DisplayDocTitle")),
        "tabs": str(croot.get("/Tabs")),
        "lang": str(croot.get("/Lang")),
        "structtree_intact": "/StructTreeRoot" in croot,
    }
    print(json.dumps({"changes": changes, "verification": ver}, indent=2))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "working-copy.pdf")
