#!/usr/bin/env python3
"""Summarize the existing OCR text layer for the C7 run."""
import json
import re
from pathlib import Path

from pypdf import PdfReader

RUN = Path(__file__).parent
PDF = RUN / "bb77264071_1-working.pdf"
SAMPLE_PAGES = [1, 3, 5, 6, 9, 31]

reader = PdfReader(PDF)
page_stats = []
samples = {}
for index, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    stripped = text.strip()
    page_stats.append({
        "page": index,
        "extractable_chars": len(stripped),
    })
    if index in SAMPLE_PAGES:
        samples[str(index)] = stripped

cover = samples["1"]
audit = {
    "pages": len(reader.pages),
    "pages_with_no_extractable_text": sum(p["extractable_chars"] == 0 for p in page_stats),
    "cover_text": cover,
    "title_page_ocr_garbles_second_title_word": "C4NO0NES" in cover,
    "visual_title_confirmation": {
        "title": "HIMNOS Y CANCIONES",
        "source": "direct inspection of rendered page 1 (page-01.png)",
    },
    "notation_text_quality_example_page_9": {
        "excerpt": "1 v► I J · j I J $. p I p: ~ ·,l.i! J l",
        "visual_content": "printed staves, clefs, key signatures, notes, and rests",
        "text_representation": "non-musical glyph sequence",
    },
    "page_stats": page_stats,
    "samples": samples,
}

(RUN / "text-layer-audit.json").write_text(
    json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
(RUN / "text-samples.txt").write_text(
    "\n".join(f"--- page {page} ---\n{samples[page]}\n" for page in sorted(samples, key=int)),
    encoding="utf-8",
)
print(json.dumps({
    "pages": audit["pages"],
    "pages_with_no_extractable_text": audit["pages_with_no_extractable_text"],
    "title_page_ocr_garbles_second_title_word": audit["title_page_ocr_garbles_second_title_word"],
}, indent=2))
