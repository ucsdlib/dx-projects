#!/usr/bin/env python3
"""Probe: apply the skill's proven Tier 1 writes to the auto-tagged copy.

1. ViewerPreferences /DisplayDocTitle = true  (PDF/UA-1 7.1-10)
2. XMP pdfuaid:part = 1                       (PDF/UA-1 5-1)
3. /Tabs S on every page with annotations     (PDF/UA-1 7.18.3-1)
4. XMP dc:title sync with the docinfo /Title  (PDF/UA-1 7.1-9)

Optional: --title and --lang set docinfo /Title and catalog /Lang
(Tier 1 metadata writes, values from the skill's grounded manifests).
"""
import json
import argparse
import sys

import pikepdf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("dst")
    ap.add_argument("--title")
    ap.add_argument("--lang")
    args = ap.parse_args()
    src, dst = args.src, args.dst
    with pikepdf.open(src) as pdf:
        changes = []
        if args.title:
            old = str(pdf.docinfo.get("/Title", ""))
            pdf.docinfo["/Title"] = args.title
            changes.append({"field": "Info /Title", "old": old, "new": args.title})
        if args.lang:
            old = str(pdf.Root.get("/Lang", ""))
            pdf.Root.Lang = pikepdf.String(args.lang)
            changes.append({"field": "Catalog /Lang", "old": old, "new": args.lang})
        pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
        changes.append({"field": "/ViewerPreferences /DisplayDocTitle", "new": True})

        with pdf.open_metadata(set_pikepdf_as_editor=True) as meta:
            meta["pdfuaid:part"] = 1
            changes.append({"field": "XMP pdfuaid:part", "new": 1})
            if args.title:
                meta["dc:title"] = args.title
                changes.append({"field": "XMP dc:title", "new": args.title})

        tabbed = 0
        for page in pdf.pages:
            if "/Annots" in page and page.get("/Tabs") != "/S":
                page.Tabs = pikepdf.Name("/S")
                tabbed += 1
        changes.append({"field": "/Tabs", "new": "/S", "pages": tabbed})

        pdf.save(dst)
    with open("changelog-probe-tier1.json", "w") as f:
        json.dump(changes, f, indent=2)
    print("applied:", changes)


if __name__ == "__main__":
    main()
