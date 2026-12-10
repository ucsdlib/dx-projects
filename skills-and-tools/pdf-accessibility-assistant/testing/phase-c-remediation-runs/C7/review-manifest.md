# Review Manifest: bb77264071_1.pdf

Run date: 2026-12-09 | Working copy: `/Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/phase-c-remediation-runs/C7/bb77264071_1-working.pdf` | Final output: `/Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/phase-c-remediation-runs/C7/bb77264071_1-working-metadata-final.pdf` | Original preserved: `/Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/bb77264071_1.pdf`

**Non-claims:** This is not UCSD-approved automated remediation, and this is not a compliance certification. The result is aligned only with the checks run, and human review is required before the document is considered accessible.

## Summary

- Document: scanned Spanish hymnal, 71 pages, from Madrid, 1942.
- Visual title: `HIMNOS Y CANCIONES` (confirmed by direct inspection of the rendered cover, page 1).
- Original metadata: no Info title, no XMP `dc:title`, no catalog `/Lang`, untagged, no structure tree, no AcroForm, no bookmarks.
- Producer: Adobe Acrobat Pro (64-bit) 24 Paper Capture Plug-in.
- Existing OCR layer: present on 62 pages; 9 pages have no extractable text. veraPDF confirms 411 `.notdef` glyph references.
- Text-layer quality: **failed the skill's OCR/text-layer quality threshold for structure work.** Direct visual inspection of pages 9 and 31 shows printed staves, clefs, key signatures, notes, and rests, while the OCR layer represents that notation with meaningless glyph sequences. Lyric OCR also contains errors and fragmented words. A tag tree built on this layer would expose garbled text as document content and would misrepresent primary musical content.
- qPDF initial check: no syntax or stream encoding errors; linearization-table warnings only. Final check: no syntax or stream encoding errors and no linearization warnings.
- veraPDF PDF/UA-1: not compliant before and after remediation. Title, language, and DisplayDocTitle findings were cleared; the remaining blockers require a corrected text layer and structure work.

Checks run: structure inspection, page-level text extraction, PDF/UA-1 validation, qPDF syntax check, direct visual inspection of pages 1, 3, 9, and 31, title/language metadata comparison, XMP sync, per-page extractable-text preservation check.

Checks not run: structure tagging or tag review (blocked by the OCR/text-layer quality threshold); PDF/A validation (outside the selected remediation scope); full replacement OCR (a fresh OCR layer would not solve the unrepresented musical notation and was not substituted without user approval); interactive-form checks (no AcroForm found).

## Applied Changes (Tier 1)

| # | Change | Page | Revert |
|---|---|---|---|
| 1 | Set Info `/Title` to `HIMNOS Y CANCIONES` | doc | Copy `bb77264071_1-working.pdf` over `bb77264071_1-working-metadata-final.pdf` |
| 2 | Set XMP `dc:title` to `HIMNOS Y CANCIONES` | doc | Copy `bb77264071_1-working.pdf` over `bb77264071_1-working-metadata-final.pdf` |
| 3 | Set catalog `/Lang` to `es` | doc | Copy `bb77264071_1-working.pdf` over `bb77264071_1-working-metadata-final.pdf` |
| 4 | Set `/ViewerPreferences /DisplayDocTitle` to `true` | doc | Copy `bb77264071_1-working.pdf` over `bb77264071_1-working-metadata-final.pdf` |

Applied-change logs: `changelog-tier1-metadata.json`, `changelog-title-xmp-displaydoctitle.json`.

## Refused / Blocked Changes

| # | Change | Reason |
|---|---|---|
| 1 | Structure tagging with opendataloader | The existing OCR text layer fails the quality threshold. Musical notation is semantically absent and lyrics are not reliable enough to serve as the basis for headings, paragraphs, reading order, or figures. |
| 2 | Setting the tagged claim (`MarkInfo /Marked`) | There is no meaningful structure tree. Enabling the claim would direct assistive technology to a structure that does not exist. |
| 3 | Setting PDF/UA identification metadata | The document remains untagged and non-compliant. Identifying it as PDF/UA would be misleading. |
| 4 | Replacing the OCR layer | A fresh automatic OCR layer would not represent the musical notation safely and would require semantic human review before structure work. |

Because the tagging-plus-Tier-1 stage was not reached, no `state-toolonly.pdf` snapshot was created.

## Proposals Awaiting Approval (Tier 2)

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Correct the existing OCR text layer or prepare a separately reviewed fresh-OCR candidate | Direct visual comparison of page images against extracted text; current lyrics contain fragmented and misrecognized words. | 1, 3, 5-70 |
| 2 | Human-reviewed representations or descriptions of each musical staff | Printed staves are primary content in pages 9 and 31, but the OCR layer represents them as non-musical glyph sequences. | 9, 31, and throughout |
| 3 | After the text layer is corrected, rerun analysis and then consider an approved structure-tagging pass | Corrected text must support reliable semantic structure before tagging. | doc |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | How should the musical notation be represented: transcription, concise description, both, or marked as an artifact with lyrics carried separately? | The appropriate treatment is a semantic and audience-specific judgment, not a mechanical conversion. |
| 2 | Should a fresh OCR layer be created as a separate candidate for human correction? | Replacing the current layer automatically would still leave notation unrepresented and could regress content fidelity without human review. |
| 3 | Which pages or staves require more detailed descriptions versus lyric-only treatment? | That decision depends on the collection's intended use and accessibility policy. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | Garbled OCR text layer with 411 `.notdef` glyph references | Human-reviewed OCR correction or a specialized music-aware workflow before structure work. |
| 2 | Missing logical structure for all 71 pages | After the text layer is corrected and approved, run tagging in Acrobat or a future approved opendataloader pass, followed by tag review. |
| 3 | Musical notation is primary content but has no accessible representation | Provide user-approved descriptions or transcriptions and integrate them into the corrected structure. |

## Standards Mapping

| Finding | WCAG 2.1/2.2 AA | PDF/UA-1 clause | Matterhorn / veraPDF rule |
|---|---|---|---|
| Missing title | 2.4.2 Page Titled | 7.1-9 | Title metadata finding; cleared in final output |
| Missing language | 3.1.1 Language of Page | 7.2-34 | Catalog language finding; cleared in final output |
| Untagged / no structure tree | 1.3.1 Info and Relationships | 6.2-1; 7.1-11 | MarkInfo/Marked and StructTreeRoot findings remain |
| Content not marked as artifact or tagged | 1.3.1; 1.1.1 | 7.1-3 | 12,335 failed checks remain |
| `.notdef` glyph references | 1.1.1; 1.3.1 | 7.21.8-1 | 411 failed checks remain |
| Missing DisplayDocTitle | 2.4.2 Page Titled | 7.1-10 | Cleared in final output |

## Timing

- Analysis to manifest: 80 seconds.
- Review and decisions: 3 seconds.
- Apply and verify: 43 seconds.
- Full details: `timing.json`.

## Handoff

- Human review is still required for: OCR correction, musical notation treatment, all semantic structure, reading order, and any future alt text or descriptions.
- Screen-reader spot checks: use NVDA on Windows or VoiceOver on macOS. Never certify from Preview.app.
- The final output is a metadata-only improvement. It is not accessible and is not PDF/UA-compliant.
- This manifest is based only on the checks run in C7. The prior B9 run was used as background reference, not as a substitute for the C7 quality-threshold assessment.

## Post-Decision Addendum (2026-12-09)

Scripted reviewer decisions were received and recorded in `decisions.md`. Full handoff details are in `acrobat-handoff.md`.

1. Musical notation treatment: **APPROVED as a decision to defer with a recorded recommendation.** Treat the notation as meaningful figures with user-supplied descriptions, pending an alternative-format decision. The three preserved options are MusicXML source, professionally transcribed audio, or artifact classification with lyrics carried separately. Nothing was applied now.
2. Fresh OCR candidate: **DECLINED as a deliverable.** It is recorded as a future option only. A fresh ocrmypdf/tesseract pass could improve lyric accuracy but cannot recover notation semantics. No tagging may run on any layer until a human-corrected transcript exists, and any future OCR output requires human review before structure work.

No new PDF writes were made in response to these decisions. The current best state remains `bb77264071_1-working-metadata-final.pdf`.

## Run Verdict

**Correct refusal outcome for Phase C.** The existing OCR/text layer failed the OCR/text-layer quality threshold for structure work. Structure tagging was therefore refused, and the safe deliverable is limited to metadata-only Tier 1 improvements. This refusal is the correct Phase C outcome for this document.
