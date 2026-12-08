#!/usr/bin/env python3
"""B6 run-specific Tier 1 extras on the working copy.

Applies (in place, to the working copy only):
  1. ViewerPreferences /DisplayDocTitle = true   (PDF/UA-1 7.1-10; WCAG 2.4.2)
  2. XMP dc:title updated to the grounded document title (language-qualified)
  3. XMP pdf:Producer set to the remediation tool (docinfo syncs)
  4. pdfuaid:part = 1 (PDF/UA-1 identification; clause 5-1)

Usage: python3 apply_b6_tier1_extra.py <working-copy.pdf>
Writes the change log to changelog-tier1-extra.json next to the script.
"""
import json
import sys

import pikepdf


TITLE = "Principles of Bioseparations Engineering"


def main():
    path = sys.argv[1]
    with pikepdf.open(path, allow_overwriting_input=True) as pdf:
        changes = []

        root = pdf.Root
        old_vp = root.get("/ViewerPreferences")
        old_ddt = bool(old_vp.get("/DisplayDocTitle")) if old_vp is not None else None
        root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
        changes.append({
            "field": "/ViewerPreferences /DisplayDocTitle",
            "old": old_ddt,
            "new": True,
        })

        with pdf.open_metadata(set_pikepdf_as_editor=True, update_docinfo=True) as meta:
            old_title = meta.get("dc:title")
            if old_title != TITLE:
                meta["dc:title"] = TITLE
                changes.append({
                    "field": "XMP dc:title (x-default)",
                    "old": old_title,
                    "new": TITLE,
                })

            old_producer = meta.get("pdf:Producer")
            new_producer = f"pikepdf {pikepdf.__version__} (pdf-accessibility-assistant)"
            if old_producer != new_producer:
                meta["pdf:Producer"] = new_producer
                changes.append({
                    "field": "XMP pdf:Producer (docinfo /Producer syncs)",
                    "old": old_producer,
                    "new": new_producer,
                })

            old_part = meta.get("pdfuaid:part")
            if str(old_part) != "1":
                meta["pdfuaid:part"] = 1
                changes.append({
                    "field": "XMP pdfuaid:part (PDF/UA-1 identification)",
                    "old": old_part,
                    "new": 1,
                })

        pdf.save(path)

    with open("changelog-tier1-extra.json", "w") as f:
        json.dump({"changes": changes, "file": path}, f, indent=2)
    print(json.dumps({"changes": changes}, indent=2))


if __name__ == "__main__":
    main()
