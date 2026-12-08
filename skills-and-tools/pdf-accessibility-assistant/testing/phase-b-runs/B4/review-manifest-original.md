# Review Manifest: bb1775915b_2.jpg.pdf (original)

Run date: 2026-12-08 | Working copy: `phase-b-runs/B4/bb1775915b_2.jpg.ocr.pdf` | Original preserved: `testing/example-pdfs/bb1775915b_2.jpg.pdf` (untouched)
Run mode: ANALYSIS-ONLY (no Tier 1 or Tier 2 changes applied; OCR executed as pre-approved by the user)

Non-claims: this is not UCSD-approved automated remediation, and this analysis is not a compliance certification. It reports findings aligned with the checks run; human review is required before the document is considered accessible.

Checks run: pypdf structure inspection (`skill/scripts/inspect_structure.py`), per-page text extraction, image XObject extraction and inspection, veraPDF PDF/UA-1 validation, direct tesseract OCR trial on the extracted image
Checks not run: structure-tree checks (no structure tree exists), reading-order proposal (deferred until after OCR), XMP metadata cross-check (no metadata stream)

## Summary

- 1 page, MediaBox 612 x 792 pt (US Letter)
- Image-only scanned letter: 0 extractable characters on the only page
- Untagged: no `/MarkInfo`, no `/StructTreeRoot`
- Title: `bb1775915b_2.jpg` (filename-like; finding)
- Language: not set
- Producer: macOS Version 26.5.2 Quartz PDFContext; Creator: Preview
- No encryption, no AcroForm, no outline
- veraPDF PDF/UA-1: 101 rules passed, 5 failed

## Key Findings

| # | Finding | Severity | Tier | Standards |
|---|---|---|---|---|
| 1 | No text layer: the page is a single JPEG image with no extractable text. Screen readers and search see nothing. | blocker | OCR path (executed this run) | WCAG 1.1.1, 1.4.5; PDF/UA 1 cl. 7 |
| 2 | Untagged document: no structure tree at all, so no headings, paragraphs, or reading order are machine-readable. | blocker | Not fixable by this skill; Acrobat handoff or tagging tool needed | WCAG 1.3.1; PDF/UA 1 cl. 6-7; Matterhorn 01 |
| 3 | Page-box/layout anomaly: the scan (583 x 768 px) is drawn at only 69.96 x 92.16 pt (about 1 inch wide) centered on the letter-size page. Effective scan resolution is about 69 DPI across the physical letter. | blocker (usability and OCR reliability) | Working-copy preprocessing only (crop for OCR); full layout fix needs user decision | WCAG 1.4.4 usability; no direct SC, flagged as quality risk |
| 4 | Title equals the filename `bb1775915b_2.jpg`; a meaningful title is needed. | required | Tier 1 (value needs user confirmation; NOT applied in analysis-only mode) | WCAG 2.4.2; Matterhorn 01; PDF/UA cl. 7.1 |
| 5 | Document language not set. | required | Tier 1 (`en` likely, confirm with user; NOT applied) | WCAG 3.1.1; Matterhorn 01 |
| 6 | veraPDF failures: cl. 7.1(3) untagged/artifact content, 7.1(11) no StructTreeRoot, 7.1(8) no XMP metadata stream, 6.2(1) no MarkInfo/Marked, 7.1(10) no DisplayDocTitle. | required | Mostly Tier 1 metadata for 6.2(1)/7.1(10); tagging for the rest | PDF/UA-1 (ISO 14289-1:2014) |

## OCR Path (proposed and executed)

Detection: per-page text extraction returned 0 characters, classifying the document as scanned. Per skill scope note, structure analysis stopped and the OCR path was proposed: `ocrmypdf` + `tesseract`.

Execution record:

1. `ocrmypdf --output-type pdf --language eng` on the original: exit 0 but empty text layer and empty sidecar. Diagnosis: ocrmypdf rasterizes the full 612 x 792 pt page (600 DPI), which is mostly blank margin because the scan is drawn at about 1 inch; tesseract returned no text for that rasterization.
2. Cropped working copy created (`bb1775915b_2.jpg.cropped-working.pdf`): page box set to the image bounds (271.02, 349.92) - (340.98, 442.08). OCR then produced text but quality was poor (the underlying scan is about 69 DPI effective).
3. `ocrmypdf --oversample 2400` (with default and psm 4 segmentation): text layer present but still garbled/lossy; ocrmypdf's rasterizer output degraded this low-resolution source.
4. Final path: 4x upscale of the extracted image (2332 px tall), then tesseract 5.5.5 directly (`--psm 6`, PDF + text render). Result: near-complete, readable text. Page scaled to 601 x 792 pt on the working copy.

The original file was never modified. The final OCR'd working copy is `bb1775915b_2.jpg.ocr.pdf`; full reasoning and intermediate attempts are preserved in `intermediates/`.

## Applied Changes (Tier 1)

None. Analysis-only mode.

## Proposals Awaiting Approval (Tier 2)

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Set title to a meaningful value (e.g., "Ewing to Menard, 7 October 1966" - user must confirm exact wording) | OCR'd letterhead, date line, signature block | 1 |
| 2 | Reading-order proposal (see OCR manifest) | OCR text layer and visual layout | 1 |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Confirm document language is English. | User judgment on the document's audience and language |
| 2 | Confirm the intended title text. | Semantic judgment |
| 3 | Should the layout anomaly (letter drawn at ~1 inch on a letter page) be repaired in the final deliverable, or is the tiny-drawn-size layout intentional? | Affects the visual presentation of the document; user decision |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | No tag tree; document cannot be made tagged by pypdf in-place here | Acrobat Pro auto-tag + manual structure repair, or re-scan/tagging pipeline |

## Standards Mapping

- WCAG 1.1.1 (Non-text Content): no text layer -> OCR executed
- WCAG 1.3.1 (Info and Relationships): untagged; no headings/paragraph semantics
- WCAG 2.4.2 (Page Titled): title equals filename
- WCAG 3.1.1 (Language of Page): /Lang absent
- PDF/UA-1 cl. 6.2(1), 7.1(3), 7.1(8), 7.1(10), 7.1(11): failed per veraPDF 1.30.4

## Handoff

- Human review still required for: title value, language confirmation, tagging plan, layout-anomaly decision
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app
- Live sources to re-verify before any compliance claim: see `references/sources.md`
