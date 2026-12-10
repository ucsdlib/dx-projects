# Review Manifest: bb1775915b_2.jpg.pdf

Run date: 2026-12-09 | Working copy: `testing/phase-c-remediation-runs/C4/bb1775915b_2.jpg.ocr.tagged.approved.pdf` | Tool-only snapshot preserved: `testing/phase-c-remediation-runs/C4/state-toolonly.pdf` | Original preserved: `/Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/bb1775915b_2.jpg.pdf`

**Non-claims:** This is not UCSD-approved automated remediation and not a compliance certification. The result is aligned with the checks run; human review is required before the document is considered accessible.

Input SHA-256: `8ffc4ff0e700c5f70afd2095f05e0b61190253019d7fe7f10b62c34240eb7996`  
Tool-only state SHA-256: `222307a3b6eec18ae4c936a715e5f4e79faf0224a8fffa81aed3b31c5bc0c9ea`
Final approved PDF SHA-256: `d0e6ca4631baf7263c0d487c5f90272a5e65bb58ad3034b92c9168374fed990c`

Checks run: pypdf structure inspection, per-page text extraction, image extraction, veraPDF PDF/UA-1, OCR trials (`ocrmypdf` control, direct Tesseract at 1x/1.5x/2x/3x/4x and grayscale variants), external structure tagging, Tier 1 metadata writes, post-write structure inspection.  
Checks not run: XMP metadata cross-check beyond PDF/UA ID (no pre-existing metadata stream), interactive form checks (no AcroForm), secondary checkers (not installed).

## Summary

- Original: 1 page, US Letter 612 x 792 pt, image-only scan, no text layer, no structure tree, title `bb1775915b_2.jpg`, no language, no AcroForm.
- The original places the 583 x 768 px scan in a very small area of the page (about 70 x 92 pt), which explains why a standard full-page OCR pass returned no text.
- OCR output: 1 page, 603.97 x 795.63 pt, 928 extractable characters, Tesseract 5.5.5. The scan now fills the page at about 139 DPI effective resolution. This is a deliberate layout change and should be reviewed.
- Tagged output: 1 `/Document`, 1 `/Figure`, 4 headings, 11 paragraphs, `/MarkInfo /Marked true`.
- Tool-only state: title `Lamont Geological Observatory to Scripps Institution of Oceanography, 1966-10-07`, language `en-US`, `/ViewerPreferences /DisplayDocTitle true`, XMP `pdfuaid:part 1`.
- veraPDF PDF/UA-1 delta: original 101 rules passed / 5 failed; tagged pre-Tier-1 102 / 4; tool-only state 106 passed / 0 failed.

## Applied Changes (Tier 1 and pre-approved OCR/tagging)

| # | Change | Page | Revert |
|---|---|---|---|
| 1 | Created working copy from pristine original | doc | Discard run folder; original is untouched |
| 2 | Extracted scan and created 2x upscale; OCR with Tesseract `--psm 3 --dpi 139` | 1 | Use `working.pdf` or the original |
| 3 | Ran opendataloader-pdf 2.4.4 with pinned JVM to tag OCR output | doc | Use `working-ocr.pdf` |
| 4 | Set Info `/Title` to `Lamont Geological Observatory to Scripps Institution of Oceanography, 1966-10-07` | doc | Restore title from `working-ocr_tagged.pdf` |
| 5 | Set Catalog `/Lang` to `en-US` | doc | Remove `/Lang` or restore from `working-ocr_tagged.pdf` |
| 6 | Set `/ViewerPreferences /DisplayDocTitle true` | doc | Remove `/ViewerPreferences` |
| 7 | Set XMP `pdfuaid:part 1` | doc | Remove PDF/UA ID metadata |
| 8 | Saved tool-only snapshot as `state-toolonly.pdf` | doc | Retain `working-ocr_tagged.pdf` for pre-Tier-1 comparison |
| 9 | Replaced Figure `/Alt` placeholder `image 1` with the user-approved grounded scan description (AI draft - human review required, then human approved) | 1 | Restore `image 1` from `state-toolonly.pdf` |
| 10 | Changed structure elements at MCIDs 8, 12, and 13 from `/H2`, `/H1`, and `/H2` to `/P` | 1 | Restore heading tags from `state-toolonly.pdf` |

## Timing

| Segment | Wall-clock interval | Notes |
|---|---|---|
| analysis-to-manifest | 19:32:26-19:33:33 PT (67 seconds) | Baseline, image extraction, OCR trials, selection of 2x/psm3 |
| review-and-decisions | 19:35:53-19:36:52 PT (59 seconds) | Semantic proposals in `tag-review-manifest.md`; user decisions recorded in `decisions.md` |
| apply-and-verify | 19:33:33-19:34:42 PT (69 seconds) | OCR copy, tagging, Tier 1 writes, structure and veraPDF verification; approved tag edits verified at 19:36:52 PT |

## Remaining OCR Quality Notes

The body text is readable, but these OCR errors remain in the text layer: `Oftice`, `Ovector`, `ELmwooa`, `rT is`, `ce Ewing`, `MEsnm`, and the garbled footer. The visible scan shows the likely text as `Office of the Director`, `Code 014, Elmwood 9-2000`, `Maurice Ewing`, `ME: nm`, and `CABLE ADDRESS, LAMONT, PALISADES, NEW YORK STATE`. Correcting these safely requires tag-level `ActualText` or a corrected OCR pipeline and remains for review.

## Standards Mapping

- WCAG 1.1.1 / PDF/UA cl. 7: image-only scan remediated by OCR; placeholder figure alt remains.
- WCAG 1.3.1 / PDF/UA cl. 6-7: structure tree added; headings require human review.
- WCAG 2.4.2 / PDF/UA cl. 7.1: title set, pending confirmation.
- WCAG 3.1.1 / PDF/UA cl. 7.2: language set to `en-US`, pending confirmation.
- PDF/UA cl. 6.2, 7.1(8), 7.1(10): tagging, marked flag, XMP metadata, and DisplayDocTitle now pass.

## Handoff

- The final page size is 603.97 x 795.63 pt and the scan fills the page. This is an approved remediation of the original approximately 1-inch scan layout; it is not a change to the letter's content.
- Human review is complete for title, language, figure alt text, heading assignments, and rescaled layout. Acrobat correction remains for signature/footer OCR text.
- Screen-reader spot checks: VoiceOver on macOS and NVDA on Windows; do not certify from Preview.app.
- Live policy/compliance claims should be re-verified before any statement beyond this run's checks.
