#!/usr/bin/env python3
"""Provenance: locate every BDC-marked content block in a PDF and check
whether the streams holding them are actually drawn (C5 facade verification)."""
import sys
import warnings

import pikepdf

warnings.filterwarnings("ignore")


def main(path):
    pk = pikepdf.open(path)
    marked = []
    for i in range(len(pk.objects)):
        try:
            obj = pk.get_object(i, 0)
        except Exception:
            continue
        if not isinstance(obj, pikepdf.Stream):
            continue
        try:
            ops = pikepdf.parse_content_stream(obj)
        except Exception:
            continue
        try:
            nbdc = sum(1 for _, op in ops if str(op) == "BDC")
        except Exception:
            continue
        if nbdc:
            marked.append((obj.objgen, str(obj.get("/Subtype")), obj.get("/StructParents"), nbdc))
    print("streams with BDC:", marked)

    page = pk.pages[0]
    contents = page.Contents if isinstance(page.Contents, pikepdf.Array) else pikepdf.Array([page.Contents])
    do_ops = 0
    text_ops = 0
    for cs in contents:
        for o, op in pikepdf.parse_content_stream(cs):
            if str(op) == "Do":
                do_ops += 1
            elif str(op) in ("Tj", "TJ"):
                text_ops += 1
    xobj = page.Resources.get("/XObject")
    print("page: Do ops =", do_ops, "| Tj/TJ ops =", text_ops,
          "| /XObject entries =", len(xobj) if xobj is not None else 0)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "state-toolonly.pdf")
