#!/usr/bin/env python3
"""Compare page count and per-page extractable text before and after metadata writes."""
import json
from pathlib import Path

from pypdf import PdfReader

RUN = Path(__file__).parent
BEFORE = RUN / "bb77264071_1-working.pdf"
AFTER = RUN / "bb77264071_1-working-metadata-final.pdf"

before = PdfReader(BEFORE)
after = PdfReader(AFTER)
page_deltas = []
for index, (b, a) in enumerate(zip(before.pages, after.pages), start=1):
    before_text = (b.extract_text() or "").strip()
    after_text = (a.extract_text() or "").strip()
    if before_text != after_text:
        page_deltas.append({"page": index, "before_chars": len(before_text), "after_chars": len(after_text)})

result = {
    "before_pages": len(before.pages),
    "after_pages": len(after.pages),
    "page_count_preserved": len(before.pages) == len(after.pages),
    "page_text_deltas": page_deltas,
    "extractable_text_preserved": len(before.pages) == len(after.pages) and not page_deltas,
}
(RUN / "content-preservation.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print(json.dumps(result, indent=2))
