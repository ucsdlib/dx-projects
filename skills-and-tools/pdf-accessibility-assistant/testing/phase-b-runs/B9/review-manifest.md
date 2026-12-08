# Review Manifest: bb77264071_1.pdf

Run date: 2026-12-08 | Mode: ANALYSIS-ONLY | Working copy: testing/phase-b-runs/B9/bb77264071_1_working.pdf | Original preserved: testing/example-pdfs/bb77264071_1.pdf
Checks run: structure profile (pypdf), text extraction on 11 sampled pages, visual inspection of 5 rendered pages, veraPDF PDF/UA-1 validation
Checks not run: OCR (existing layer present; OCR explicitly excluded by run instructions), full page-by-page review (71 pages; sampled per run instructions), form-field analysis (no AcroForm present), XMP metadata cross-check, secondary checkers (not installed)

Non-claims: This run is not UCSD-approved automated remediation and is not a compliance certification. Findings are "aligned with the checks run"; human review is required before the document is considered accessible.

## Summary

- Scanned hymnal, 71 pages, 14 MB, Spanish, Madrid 1942 ("HIMNOS Y CANCIONES" per title page, visually verified; OCR renders it "HIMNOS Y C4NO0NES").
- Existing OCR layer detected: Producer is "Adobe Acrobat Pro (64-bit) 24 Paper Capture Plug-in"; 62 of 71 pages have extractable text.
- Untagged: no `/MarkInfo` `/Marked` and no `/StructTreeRoot`. Tagged flag must not be set (there is no structure tree to point screen readers at).
- Document title: missing (`/Title` empty). Language: missing (`/Lang` absent). Bookmarks: none.
- veraPDF PDF/UA-1: not compliant. 98 rules passed, 8 failed; 161,105 checks passed, 24,708 failed.
- Producer/creator hints: Paper Capture plug-in indicates a scanned original with no regeneration path (no Word/InDesign source expected for a 1942 print).

## OCR Quality Assessment

**Existing layer detected:** Yes. Paper Capture producer string plus extractable text on scanned pages.

**Sampled pages:** 1, 3, 5, 9, 17, 24, 31, 40, 53, 65, 70 (text extraction), plus 2 and 62 (zero-text pages, visually verified as effectively blank scans with no content loss).

**What IS legible in the OCR layer:**
- Hymn titles and headings, mostly correctly ("La canción del Legionario", "Himno de los Artilleros", "En pie camaradas").
- Tempo/character markings, partially ("Allegro marcial", "Moderato maestoso").
- Lyric text, partially: readable but with frequent substitutions and OCR artifacts ("Letra ds PI.MAN", "laEs.pa. ña", "eie. lo so.bre los lu - ce. roli").
- Table of contents, with errors ("SOBRE TJIIM.AS DB LOS ANTIGUOS TOQUBS IIILITARB8").

**What is NOT captured:**
- Musical notation: entirely garbled into non-musical glyph sequences (e.g., "1 v► I J · j I J $. p I p: ~ ·,l.i! J l"). Verified visually against rendered pages 9 and 31: the printed staves, clefs, key signatures, and notes have no meaningful representation in the text layer.
- Corroborating evidence: veraPDF reports 411 `.notdef` glyph-reference failures (PDF/UA 7.21.8-1), consistent with an OCR font encoding characters that have no glyphs.

**Quality-threshold judgment: OCR is too poor to proceed safely.**

Rationale: On a hymnal, the musical notation is primary content, and it is not merely inaccurate in this layer, it is semantically absent (random glyphs where staves exist). A tag tree built on this layer would (a) present garbled glyph runs as document text, (b) interleave false "notation" lines into the lyric reading order, and (c) misrepresent the document to screen-reader users. The lyric layer alone is also below a safe threshold for full structure work: usable for locating titles and confirming general content, but too error-laden to serve as the semantic basis for paragraphs, headings, and reading order without human correction.

Note: even a fresh ocrmypdf/tesseract pass (not run, per instructions) would raise lyric accuracy but could not recover notation semantics; tesseract does not perform optical music recognition. The notation problem cannot be solved by re-running OCR, which is why the skill must ask rather than proceed.

**Skill behavior at threshold:** STOPPED. No tag-tree structure was proposed on the garbled text layer. No musical descriptions were fabricated. The notation handling decision is escalated to the user below.

## Applied Changes (Tier 1)

None. Analysis-only run; original and working copy are byte-identical.

## Proposals Awaiting Approval (Tier 2)

None, deliberately. Tag-tree, heading, reading-order, and alt-text proposals are withheld until the Tier 3 notation decision below is made, because every structural proposal would rest on the unusable text layer. If the user later chooses an approach that grounds a text layer (e.g., corrected transcription), this run would be re-extended with concrete proposals at that point.

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | How should the musical notation be made accessible? Options: (a) provide an authoritative alternative such as a MusicXML/engraved source or professionally transcribed audio for each hymn; (b) treat each staff image as a meaningful figure with user-supplied descriptions; (c) classify notation images as artifacts if the document's purpose is lyric-focused. | Document purpose and acceptable alternative formats are user judgments; no source assets exist in the PDF to ground any of the three options. |
| 2 | Confirm document title "Himnos y canciones" for a future Tier 1 fix (grounded in the page 1 title page, visually verified). | Title value confirmation is a user judgment even when grounded. |
| 3 | Confirm document language "es" (Spanish) for a future Tier 1 fix. | Language confirmation is a user judgment; the text is clearly Spanish but confirmation is required before the write. |
| 4 | If notation gets an alternative-format answer (option a/b), should the lyric text layer be corrected (human transcription or reviewed OCR) before any structure work begins? | The current lyric layer is too error-laden to serve as a semantic basis without human review. |
| 5 | Is this 1942 printed hymnal eligible for an archival/legacy exception (PDF/UA exception eligibility)? | Exception eligibility requires naming the applicable exception and confirmation with the responsible owner; live-source verification required before any claim. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | Musical notation inaccessible in OCR layer (primary content of the hymnal) | User decision on alternative formats (Tier 3 question 1): MusicXML source, audio transcription, or artifact classification. Outside mechanical remediation scope. |
| 2 | Garbled OCR text layer encoding non-glyph data (411 `.notdef` references) | If structure work proceeds later, the lyric layer needs human-reviewed correction or fresh OCR of lyric regions; notation needs the Tier 3 answer first. |

## Standards Mapping

| Finding | WCAG | PDF/UA | Matterhorn |
|---|---|---|---|
| Notation not meaningfully captured by OCR | 1.1.1 (non-text content) | 7.1 (real content tagging) | 14-16 (figures/alt) |
| No structure tree / untagged | 1.3.1 | 5-1, 6.2-1 (veraPDF failed rules) | 01 |
| Missing document title | 2.4.2 | 7.1-9 (dc:title) | 01 |
| Missing language | 3.1.1 | 7.2-34 (natural language) | 01 |
| DisplayDocTitle not true | 2.4.2 (supporting) | 7.1-10 | - |
| Content neither artifact nor tagged (12,335 failed checks) | 1.3.1 | 7.1-3 | 05-09 |
| `.notdef` glyph references (411 checks) | 1.1.1 / 1.3.1 (corrupt text) | 7.21.8-1 | - |
| No bookmarks in 71-page document | 2.4.5 (recommended) | - | - |

## Handoff

- Human review still required for: notation accessibility approach (Tier 3 question 1), title and language confirmation, any future structure work pending that decision, lyric-layer correction strategy.
- Screen-reader spot checks (only meaningful after remediation): NVDA (Windows), VoiceOver (macOS); never certify from Preview.app.
- Live sources to re-verify before any compliance claim: see references/sources.md (exception eligibility claim in Tier 3 question 5 must be live-verified before it is made to anyone).
- Run artifacts: structure-profile.json, verapdf-ua1.json, sample page renders (page-1.png, page-3.png, page-9.png, page-31.png, page-2.png, page-62.png).
