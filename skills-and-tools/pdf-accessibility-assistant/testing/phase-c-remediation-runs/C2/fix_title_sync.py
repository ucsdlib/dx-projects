#!/usr/bin/env python3
"""Amend Tier 1: sync XMP dc:title and docinfo /Title (pikepdf re-sync had reverted docinfo)."""
import json
import pikepdf

title = "Principles of Bioseparations Engineering"
with pikepdf.open("239266096-working_toolonly.pdf") as pdf:
    with pdf.open_metadata(set_pikepdf_as_editor=True) as meta:
        old_xmp = str(meta.get("dc:title", ""))
        meta["dc:title"] = title
    old_info = str(pdf.docinfo.get("/Title", ""))
    pdf.docinfo["/Title"] = title
    pdf.save("state-toolonly.pdf")
changes = [
    {"field": "XMP dc:title", "old": old_xmp, "new": title},
    {"field": "Info /Title", "old": old_info, "new": title, "note": "pikepdf XMP write had re-synced docinfo from stale XMP; re-applied and synced both"},
]
with open("changelog-title-sync.json", "w") as f:
    json.dump(changes, f, indent=2)
print("applied:", json.dumps(changes, indent=2))
