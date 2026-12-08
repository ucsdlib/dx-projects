#!/usr/bin/env python3
"""Apply Tier 1 metadata fixes to a working copy, with verification.

Usage:
  python3 apply_tier1.py <original.pdf> <output.pdf> [--title "T"] [--lang L] [--marked]

Rules enforced:
  - Never writes to the original file.
  - --marked is refused (exit 2) unless the structure tree has meaningful
    structure below /Document; the caller must escalate that to the user.
  - Verifies every change by re-reading the output; prints a JSON change log.
Requires pypdf.
"""
import argparse
import json
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, DictionaryObject, NameObject, TextStringObject, BooleanObject


def tree_meaningful(path):
    r = PdfReader(path)
    root = r.trailer["/Root"]
    if "/StructTreeRoot" not in root:
        return False
    st = root["/StructTreeRoot"].get_object()
    if "/K" not in st:
        return False
    containers = {"/Document", "/Part", "/Art", "/Sect", "/Div"}
    found = set()

    def walk(node, depth=0):
        if depth > 8:
            return
        items = [node[i] for i in range(len(node))] if isinstance(node, ArrayObject) else [node]
        for it in items:
            try:
                ko = it.get_object()
            except Exception:
                continue
            if not isinstance(ko, DictionaryObject):
                continue
            s = str(ko.get("/S", ""))
            if s:
                found.add(s)
            if "/K" in ko:
                walk(ko["/K"].get_object(), depth + 1)

    walk(st["/K"].get_object())
    return any(c not in containers for c in found)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("original")
    ap.add_argument("output")
    ap.add_argument("--title")
    ap.add_argument("--lang")
    ap.add_argument("--marked", action="store_true")
    args = ap.parse_args()
    if not (args.title or args.lang or args.marked):
        sys.exit("nothing to do: pass --title and/or --lang and/or --marked")

    src = PdfReader(args.original)
    root = src.trailer["/Root"]
    md = src.metadata or {}
    changes = []

    old_title = str(md.get("/Title")) if md.get("/Title") else None
    if args.title and args.title != old_title:
        changes.append({"field": "/Title", "old": old_title, "new": args.title})

    old_lang = str(root.get("/Lang")) if root.get("/Lang") else None
    if args.lang and args.lang != old_lang:
        changes.append({"field": "/Lang", "old": old_lang, "new": args.lang})

    old_marked = None
    if "/MarkInfo" in root:
        mi = root["/MarkInfo"].get_object()
        old_marked = bool(mi.get("/Marked")) if "/Marked" in mi else None
    if args.marked and old_marked is not True:
        if not tree_meaningful(args.original):
            print(json.dumps({
                "refused": "--marked",
                "reason": "structure tree has no meaningful content below /Document; "
                          "setting the tagged claim would point screen readers at an "
                          "empty structure. Escalate to the user (Tier 3).",
            }, indent=2))
            sys.exit(2)
        changes.append({"field": "/MarkInfo /Marked", "old": old_marked, "new": True})

    if not changes:
        print(json.dumps({"changes": [], "note": "output identical values; nothing to write"}))
        return

    w = PdfWriter(clone_from=args.original)
    for c in changes:
        if c["field"] == "/Title":
            w.add_metadata({"/Title": c["new"]})
        elif c["field"] == "/Lang":
            w._root_object[NameObject("/Lang")] = TextStringObject(c["new"])
        elif c["field"] == "/MarkInfo /Marked":
            mi = w._root_object.get("/MarkInfo")
            if mi is None:
                w._root_object[NameObject("/MarkInfo")] = DictionaryObject()
                mi = w._root_object["/MarkInfo"]
            mi = mi.get_object() if hasattr(mi, "get_object") else mi
            mi[NameObject("/Marked")] = BooleanObject(True)
    with open(args.output, "wb") as f:
        w.write(f)

    chk = PdfReader(args.output)
    croot = chk.trailer["/Root"]
    ver = {"title": str((chk.metadata or {}).get("/Title")) if (chk.metadata or {}).get("/Title") else None,
           "lang": str(croot.get("/Lang")) if croot.get("/Lang") else None,
           "marked": None, "structtree_intact": "/StructTreeRoot" in croot}
    if "/MarkInfo" in croot:
        cmi = croot["/MarkInfo"].get_object()
        ver["marked"] = bool(cmi.get("/Marked")) if "/Marked" in cmi else None
    result = {"changes": changes, "verification": ver, "original_untouched": args.original}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
