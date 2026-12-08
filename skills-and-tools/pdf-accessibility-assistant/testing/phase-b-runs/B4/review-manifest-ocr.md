# Review Manifest: bb1775915b_2.jpg.ocr.pdf (post-OCR)

Run date: 2026-12-08 | Working copy (new analysis target): `phase-b-runs/B4/bb1775915b_2.jpg.ocr.pdf` | Original preserved: `testing/example-pdfs/bb1775915b_2.jpg.pdf` (untouched)
Run mode: ANALYSIS-ONLY on the OCR'd result (no Tier 1 or Tier 2 changes applied)

Non-claims: this is not UCSD-approved automated remediation, and this analysis is not a compliance certification. It reports findings aligned with the checks run; human review is required before the document is considered accessible.

Checks run: pypdf structure inspection, per-page text extraction, veraPDF PDF/UA-1 validation, OCR quality comparison against the visually inspected letter
Checks not run: structure-tree checks (no structure tree exists in the OCR output), XMP metadata cross-check (no metadata stream)

## Summary

- 1 page, MediaBox 601.13 x 792 pt (near US Letter)
- Text layer present: 927 extractable characters (tesseract 5.5.5 invisible text, GlyphLessFont, PDF 1.5)
- Visual content: the original scan (4x upscaled for OCR input, drawn full-page on the working copy)
- Untagged: no `/MarkInfo`, no `/StructTreeRoot`
- Title: empty (tesseract wrote an empty title); language: not set
- Producer: Tesseract 5.5.5; no creator
- No encryption, no AcroForm, no outline
- veraPDF PDF/UA-1: 100 rules passed, 6 failed

## Working-Copy Processing Log (not Tier 1 semantic fixes)

| # | Change | Page | Revert |
|---|---|---|---|
| 1 | Page box cropped to image bounds for OCR preprocessing (271.02, 349.92) - (340.98, 442.08) | 1 | restore original from `testing/example-pdfs/bb1775915b_2.jpg.pdf` |
| 2 | OCR text layer added via tesseract 5.5.5 (psm 6) from 4x upscaled scan (2332 px tall) | 1 | restore original |
| 3 | Page scaled from 1820.57 x 2398.63 pt to 601.13 x 792 pt | 1 | restore original |

## OCR Quality Assessment

Overall: good-to-excellent for the typed body; the full letter body is readable with only minor character errors. The handwritten signature is garbled, which is expected and acceptable. The footer line has multiple character errors.

Transcribed accurately: letterhead ("Lamont Geological Observatory of Columbia University | Palisades, N.Y. 10964"), date (October 7, 1966), most of the recipient address block, salutation ("Dear Bill:"), the full six-line body paragraph, closing ("With best regards," / "Sincerely yours,"), and typist initials ("ME: nm").

Notable OCR errors (minor, listed for the human reviewer):

| OCR output | Expected text | Note |
|---|---|---|
| "Ottice of the Oirector Code 014, ELrmwood 02000" | "Office of the Director  Code 914, Elmwood 9-9800" | letterhead second line; digits misread |
| "Dr, H. W. Menard, Jr." | "Dr. H. W. Menard, Jr." | punctuation |
| "Tasman Sea, In order to avoid" | "Tasman Sea. In order to avoid" | punctuation |
| "Me Ewing" (over handwritten signature) | handwritten "Maurice Ewing" | signature garbled; expected |
| "CAME ADDSEGE, LAWVONT, PALISADES, NEW YOR STATE" | "CABLE ADDRESS, LAMONT, PALISADES, NEW YORK STATE" | footer; small light type |

Process note: `ocrmypdf` on the unmodified original produced an empty text layer (the 1-inch drawn scan on a letter page defeats page-level rasterization OCR), and `ocrmypdf --oversample 2400` remained lossy on this ~69-DPI effective source. The final text layer was rendered directly by tesseract 5.5.5 (psm 6) from a 4x upscaled image, which produced the near-complete result above. Intermediate attempts are preserved in `intermediates/`.

## Post-OCR Findings

| # | Finding | Severity | Tier | Standards |
|---|---|---|---|---|
| 1 | Text layer now present and readable: delta vs. original is a resolved blocker for content access. | improvement | done | WCAG 1.1.1 |
| 2 | Still untagged: no structure tree; text exists but has no paragraph/heading semantics or explicit reading order. | blocker | Not fixable by this skill; Acrobat handoff or tagging tool | WCAG 1.3.1; PDF/UA cl. 6-7 |
| 3 | Title empty (tesseract wrote empty title). | required | Tier 1 (value needs user confirmation; NOT applied) | WCAG 2.4.2 |
| 4 | Language not set. | required | Tier 1 (`en` likely, confirm; NOT applied) | WCAG 3.1.1 |
| 5 | veraPDF failures: cl. 6.2(1) MarkInfo/Marked, 7.1(3) untagged content, 7.1(8) no XMP metadata, 7.1(10) no DisplayDocTitle, 7.1(11) no StructTreeRoot, 7.2(34) natural language undetermined. | required | tagging + Tier 1 metadata (not applied) | PDF/UA-1 |
| 6 | OCR text errors listed above, especially the footer line and signature. | needs-human | Tier 2 correction pass or manual review | WCAG 1.1.1 accuracy |

## Proposed Reading Order (Tier 2, awaiting confirmation)

1. Letterhead: "Lamont Geological Observatory of Columbia University | Palisades, N.Y. 10964" (p. 1)
2. "Office of the Director" and phone code line (p. 1)
3. Date: "October 7, 1966" (p. 1)
4. Recipient address block: Dr. H. W. Menard, Jr., Scripps Institution of Oceanography, Department of Earth Sciences, University of California, La Jolla, California 92152 (p. 1)
5. Salutation: "Dear Bill:" (p. 1)
6. Body paragraph: "We are trying to make plans ... rather than duplicate your program." (p. 1)
7. Closing: "With best regards," (p. 1)
8. "Sincerely yours," and handwritten signature "Maurice Ewing" (p. 1)
9. Typist initials "ME: nm" (p. 1)
10. Footer: "CABLE ADDRESS, LAMONT, PALISADES, NEW YORK STATE" (p. 1)

The tesseract text order already follows this sequence; the user confirms or edits.

## Applied Changes (Tier 1)

None. Analysis-only mode. Tier 1 candidates (title, language) are queued pending user confirmation of values.

## Proposals Awaiting Approval (Tier 2)

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Set title (value to be confirmed, e.g., "Ewing to Menard, 7 October 1966") | letterhead, date, signature block | 1 |
| 2 | Set language to `en` | document content | doc |
| 3 | Reading-order confirmation (list above) | OCR text layer + visual layout | 1 |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Confirm language is English. | User judgment |
| 2 | Confirm title wording. | Semantic judgment |
| 3 | Tagging path for this OCR copy: Acrobat auto-tag plus manual repair, or replace with a born-accessible regeneration? | Cost/quality tradeoff is a user decision |
| 4 | Should OCR text corrections (footer, punctuation) be made in the text layer? | Accuracy edits need human verification against the scan |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | Tag tree creation and semantic tagging (Document/P/H1 structure) | Acrobat Pro: auto-tag, then verify headings, paragraphs, reading order, and artifacts |

## Standards Mapping

- WCAG 1.1.1: text layer added; residual OCR accuracy issues need human review
- WCAG 1.3.1: untagged; no semantic structure
- WCAG 2.4.2: title empty
- WCAG 3.1.1: /Lang absent
- PDF/UA-1 cl. 6.2(1), 7.1(3), 7.1(8), 7.1(10), 7.1(11), 7.2(34): failed per veraPDF 1.30.4

## Handoff

- Human review still required for: tagging, title, language, reading-order confirmation, OCR text corrections (footer, signature annotation), layout-anomaly decision
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app
- Live sources to re-verify before any compliance claim: see `references/sources.md`
