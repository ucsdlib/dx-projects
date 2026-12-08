#!/usr/bin/env python3
"""Set /ViewerPreferences /DisplayDocTitle true (B5 run, item 1.3).

Writes a new output file, re-reads it to verify, and prints a JSON change log.
"""
import json
import sys

from pypdf import PdfReader, PdfWriter
from pypdf.generic import (BooleanObject, DictionaryObject, NameObject,
                           NullObject)


def main(src, dst):
    reader = PdfReader(src)
    root = reader.trailer["/Root"]
    vp = root.get("/ViewerPreferences")
    old = None
    if vp is not None:
        vp = vp.get_object()
        old = bool(vp.get("/DisplayDocTitle")) if "/DisplayDocTitle" in vp else None

    writer = PdfWriter(clone_from=src)
    wroot = writer._root_object
    if "/ViewerPreferences" not in wroot:
        wroot[NameObject("/ViewerPreferences")] = DictionaryObject()
    wvp = wroot["/ViewerPreferences"]
    if old is False or old is None:
        wvp[NameObject("/DisplayDocTitle")] = BooleanObject(True)

    with open(dst, "wb") as f:
        writer.write(f)

    check = PdfReader(dst).trailer["/Root"]
    got = check.get("/ViewerPreferences")
    verified = bool(got.get_object().get("/DisplayDocTitle")) if got is not None else False
    print(json.dumps({
        "changes": [{"field": "/ViewerPreferences /DisplayDocTitle",
                     "old": old, "new": True}],
        "verification": {"displayDocTitle": verified},
        "source": src, "output": dst,
    }, indent=2))
    sys.exit(0 if verified else 1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
