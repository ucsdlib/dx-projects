#!/usr/bin/env python3
"""Sync XMP dc:title with Info /Title and enable DisplayDocTitle."""
import json
from pathlib import Path

import pikepdf

RUN = Path(__file__).parent
SOURCE = RUN / "bb77264071_1-working-metadata-only.pdf"
OUTPUT = RUN / "bb77264071_1-working-metadata-final.pdf"
TITLE = "HIMNOS Y CANCIONES"

with pikepdf.open(SOURCE) as pdf:
    with pdf.open_metadata(set_pikepdf_as_editor=True) as meta:
        old_xmp_title = str(meta.get("dc:title", ""))
        meta["dc:title"] = TITLE
    old_info_title = str(pdf.docinfo.get("/Title", ""))
    pdf.docinfo["/Title"] = TITLE

    old_viewer_preferences = pdf.Root.get("/ViewerPreferences")
    old_display_doc_title = None
    if old_viewer_preferences is not None:
        old_display_doc_title = old_viewer_preferences.get("/DisplayDocTitle")
    if old_display_doc_title is not True:
        pdf.Root.ViewerPreferences = pikepdf.Dictionary(DisplayDocTitle=True)
        display_doc_title_changed = True
    else:
        display_doc_title_changed = False
    pdf.save(OUTPUT)

changes = [
    {"field": "XMP dc:title", "old": old_xmp_title, "new": TITLE},
    {
        "field": "Info /Title",
        "old": old_info_title,
        "new": TITLE,
        "note": "Re-applied after the pikepdf XMP write to keep both representations synced.",
    },
]
if display_doc_title_changed:
    changes.append({
        "field": "/ViewerPreferences /DisplayDocTitle",
        "old": str(old_display_doc_title),
        "new": "true",
    })

(RUN / "changelog-title-xmp-displaydoctitle.json").write_text(
    json.dumps(changes, indent=2) + "\n", encoding="utf-8"
)
print(json.dumps(changes, indent=2))
