#!/usr/bin/env python3
"""Apply Tier 1 metadata fixes to a working copy, with verification.

Usage:
  python3 apply_tier1.py <original.pdf> <output.pdf> [--title "T"] [--lang L] [--marked]
                           [--no-display-title] [--no-tab-order] [--no-pdf-ua-id]

Rules enforced:
  - Never writes to the original file.
  - --marked is refused (exit 2) unless the structure tree has meaningful
    structure below /Document; the caller must escalate that to the user.
  - Verifies every change by re-reading the output; prints a JSON change log.
  - The standard catalog/metadata fixes are applied by default and can be
    suppressed for a narrowly scoped diagnostic run.
Requires pypdf.
"""
import argparse
import json
import re
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (
    ArrayObject,
    BooleanObject,
    DictionaryObject,
    NameObject,
    TextStringObject,
)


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


PDF_UA_ID_DESCRIPTION = (
    '<rdf:Description rdf:about="" xmlns:pdfuaid='
    '"http://www.aiim.org/pdfua/ns/id/">'
    '<pdfuaid:part>1</pdfuaid:part></rdf:Description>'
)


def add_pdf_ua_id(xmp_data: bytes | None) -> tuple[bytes | None, bool]:
    """Insert a separate PDF/UA description without rewriting existing XMP."""
    if xmp_data is None:
        xml = (
            '<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?>'
            '<x:xmpmeta xmlns:x="adobe:ns:meta/">'
            '<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
            + PDF_UA_ID_DESCRIPTION
            + "</rdf:RDF></x:xmpmeta>"
            '<?xpacket end="w"?>'
        )
        return xml.encode("utf-8"), True

    xml = xmp_data.decode("utf-8", errors="replace")
    if re.search(r"<pdfuaid:part\b", xml):
        return None, False

    rdf_start = re.search(
        r'<rdf:RDF\b[^>]*>', xml, flags=re.IGNORECASE
    )
    if rdf_start is None:
        raise ValueError("XMP metadata has no rdf:RDF element")

    insertion = rdf_start.end()
    replacement = xml[:insertion] + "      " + PDF_UA_ID_DESCRIPTION + xml[insertion:]
    return replacement.encode("utf-8"), True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("original")
    ap.add_argument("output")
    ap.add_argument("--title")
    ap.add_argument("--lang")
    ap.add_argument("--marked", action="store_true")
    ap.add_argument("--no-display-title", action="store_true")
    ap.add_argument("--no-tab-order", action="store_true")
    ap.add_argument("--no-pdf-ua-id", action="store_true")
    args = ap.parse_args()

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

    if not args.no_display_title:
        old_viewer = root.get("/ViewerPreferences")
        old_display = None
        if old_viewer is not None:
            viewer = old_viewer.get_object()
            if "/DisplayDocTitle" in viewer:
                old_display = bool(viewer.get("/DisplayDocTitle"))
        if old_display is not True:
            changes.append(
                {"field": "/ViewerPreferences /DisplayDocTitle", "old": old_display, "new": True}
            )

    if not args.no_tab_order:
        changed_pages = []
        for index, page in enumerate(src.pages, start=1):
            if "/Annots" not in page:
                continue
            old_tabs = str(page.get("/Tabs")).removeprefix("/") if "/Tabs" in page else None
            if old_tabs != "S":
                changed_pages.append({"page": index, "old": old_tabs, "new": "S"})
        if changed_pages:
            changes.append({"field": "/Pages /Tabs", "old": None, "new": changed_pages})

    if not args.no_pdf_ua_id:
        old_xmp = src.xmp_metadata.stream.get_data() if src.xmp_metadata else None
        new_xmp, inserted = add_pdf_ua_id(old_xmp)
        if inserted:
            changes.append({"field": "XMP pdfuaid:part", "old": None, "new": 1})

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
        elif c["field"] == "/ViewerPreferences /DisplayDocTitle":
            viewer = w._root_object.get("/ViewerPreferences")
            if viewer is None:
                w._root_object[NameObject("/ViewerPreferences")] = DictionaryObject()
                viewer = w._root_object["/ViewerPreferences"]
            viewer = viewer.get_object() if hasattr(viewer, "get_object") else viewer
            viewer[NameObject("/DisplayDocTitle")] = BooleanObject(True)
        elif c["field"] == "/Pages /Tabs":
            for row in c["new"]:
                page = w.pages[row["page"] - 1]
                page[NameObject("/Tabs")] = NameObject("/S")
        elif c["field"] == "XMP pdfuaid:part":
            w.xmp_metadata = new_xmp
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
    if "/ViewerPreferences" in croot:
        cviewer = croot["/ViewerPreferences"].get_object()
        ver["display_doc_title"] = bool(cviewer.get("/DisplayDocTitle")) if "/DisplayDocTitle" in cviewer else None
    ver["tab_order_pages"] = [
        index
        for index, page in enumerate(chk.pages, start=1)
        if "/Annots" in page and str(page.get("/Tabs")).removeprefix("/") == "S"
    ]
    if chk.xmp_metadata:
        ver["pdf_ua_id"] = bool(
            re.search(rb"<pdfuaid:part\b", chk.xmp_metadata.stream.get_data())
        )
    result = {"changes": changes, "verification": ver, "original_untouched": args.original}
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
