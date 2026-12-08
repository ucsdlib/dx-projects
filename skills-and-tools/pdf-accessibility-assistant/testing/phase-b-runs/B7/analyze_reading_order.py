"""Read-only layout/reading-order analysis for run B7 (analysis-only mode)."""
import json
import sys

from pypdf import PdfReader
from pypdf.generic import IndirectObject


def mult(m1, m2):
    """Multiply two 6-element PDF matrices (a b c d e f)."""
    a1, b1, c1, d1, e1, f1 = m1
    a2, b2, c2, d2, e2, f2 = m2
    return (a1 * a2 + b1 * c2,
            a1 * b2 + b1 * d2,
            c1 * a2 + d1 * c2,
            c1 * b2 + d1 * d2,
            e1 * a2 + f1 * c2 + e2,
            e1 * b2 + f1 * d2 + f2)

PDF = "working-copy.pdf"
OUT = "reading-order-analysis.json"


def runs_for_page(page):
    runs = []

    def visitor_text(text, cm, tm, font_dict, font_size):
        if not text or not text.strip():
            return
        m = mult(tm, cm)
        runs.append({
            "text": text,
            "x": round(m[4], 1),
            "y": round(m[5], 1),
            "size": round(font_size, 1) if font_size else None,
        })

    page.extract_text(visitor_text=visitor_text)
    return runs


def form_xobjects(page):
    res = page.get("/Resources")
    if isinstance(res, IndirectObject):
        res = res.get_object()
    xo = res.get("/XObject") if res else None
    if isinstance(xo, IndirectObject):
        xo = xo.get_object()
    forms = []
    if xo:
        for name in xo.keys():
            obj = xo[name]
            if isinstance(obj, IndirectObject):
                obj = obj.get_object()
            if obj.get("/Subtype") == "/Form":
                forms.append(str(name))
    return forms


reader = PdfReader(PDF)
report = {"page_count": len(reader.pages), "pages": []}
for i, page in enumerate(reader.pages, start=1):
    box = page.mediabox
    runs = runs_for_page(page)
    report["pages"].append({
        "page": i,
        "mediabox": [float(box.width), float(box.height)],
        "form_xobjects": form_xobjects(page),
        "runs": runs,
    })

with open(OUT, "w") as f:
    json.dump(report, f, indent=1)
for p in report["pages"]:
    print(f"page {p['page']}: {len(p['runs'])} runs, mediabox={p['mediabox']}, "
          f"form_xobjects={len(p['form_xobjects'])}: {p['form_xobjects']}")
