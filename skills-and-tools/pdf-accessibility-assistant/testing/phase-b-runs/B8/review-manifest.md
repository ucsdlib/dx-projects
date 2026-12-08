# Review Manifest: Shah Z 120726.pdf

Run date: 2026-12-08 | Mode: ANALYSIS ONLY (no changes applied)
Working copy: not created (analysis only) | Original preserved: `testing/example-pdfs/Shah Z 120726.pdf`
Checks run: pypdf structure profile, per-page text extraction, content-stream table geometry (per-cell text-object positions), veraPDF `--flavour ua1`
Checks not run: screen-reader spot check (out of scope for this run); secondary checkers (not installed)

**Non-claims:** This is not UCSD-approved automated remediation and not a compliance certification. Findings are "aligned with the checks run" only; human review is required before this document is considered accessible.

## Summary

- 15 pages, all with extractable text (no scanned/image-only pages).
- **Untagged:** no `/StructTreeRoot`, `/MarkInfo` absent. All tables exist only as positioned text in the content stream; no table semantics are machine-readable today.
- Title: `Microsoft Word - W-226` (generic/filename-like). Producer: `Microsoft: Print To PDF` - a Word source document likely exists; regenerating from Word with proper table markup is the strongest path once, but analysis continues as requested.
- Language: `/Lang` absent. No AcroForm, no encryption, no outline.
- veraPDF PDF/UA-1: 100 rules passed, **6 rules failed** (1,826 passed checks / 3,203 failed checks). Failures are dominated by the untagged condition; see Conformance section.

## Applied Changes (Tier 1)

| # | Change | Page | Revert |
|---|---|---|---|
| - | None - analysis-only run | - | - |

## Proposals Awaiting Approval (Tier 2)

All proposals below are **AI drafts grounded in the document - human review required**. None is applied. Because the PDF is untagged, these describe the table header/scope structure a corrected tag tree (or a Word-source regeneration) would need to express.

### T1. Document title (Tier 1-eligible value, pending your confirmation)

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Set `/Title` to "The Integration of Vertical "Compound" Concept and Modern Campus Architectural Design Based on Data Calculation and Analysis" | Running title on every page (e.g., p.1) | doc |

### T2. Document language

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 2 | Set `/Lang` to `en` | Body text throughout is English | doc |

### T3. Table 1 (p.6): "The content of the evaluation index system"

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 3 | Mark as a data table. Header row (1 row): **Criterion layer / Scheme layer / Code**. Criterion-layer cells are row-spanning group headers: **Spatial Design** spans the SD1-SD3 rows (3 rows), **Openness and Integration** spans OI1-OI4 (4 rows), **Economic Benefits and Sustainability** spans EB1-EB5 (5 rows), **Safety and Health** spans SH1-SH3 (3 rows). Each group label is drawn once, vertically centered on its group (e.g., "Economic Benefits and Sustainability" aligns with the EB3 row), which is the content-stream signature of a rowspan cell. | Caption "Table 1: ..." at p.6; per-cell text-object y-positions in the content stream; body text on p.6 naming the four dimensions | 6 |

### T4. Table 2 (p.8): "Evaluation index weight distribution"

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 4 | Mark as a data table. Header row: **Criterion layer / Scheme layer / Absolute weight / Relative weight**. Criterion-layer groups with row spans as in Table 1 (SD 3 rows, OI 4 rows, EB 5 rows, SH 3 rows). The parenthesized group weights - **(0.2318)**, **(0.2741)**, **(0.2837)**, **(0.2104)** - are drawn as separate text objects in the Criterion layer column, vertically centered per group; proposal: associate each with its group's rowspan cell (e.g., cell text "Spatial Design (0.2318)") or as a second row-spanning header line. **Please confirm which presentation you intend.** | Caption at p.8; per-cell positions ("Spatial Design" centered among SD rows; "(0.2318)" etc. drawn once per group); body text on p.8 citing 28.37%, 27.41%, 0.2318, 0.2104 | 8 |

### T5. Table 3 (p.10): "First-level fuzzy comprehensive evaluation result" - the key complex table

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 5 | Mark as a data table with a **two-row header**: row 1 contains the spanning header **"Fuzzy comprehensive evaluation result vector"** (column span 5); row 2 contains its five sub-column headers **Very bad / Poor / General / Better / Very good**. **Criterion layer**, **Code**, and **Evaluation value** each span both header rows (row span 2). Criterion-layer group rows, same pattern as Tables 1-2: **Spatial Design** (SD1-SD3), **Openness and Integration** (OI1-OI4), **Economic Benefits and Sustainability** (EB1-EB5), **Safety and Health** (SH1-SH3). | Content-stream geometry: "Fuzzy comprehensive evaluation result vector" is a single text object at y=179.2 (x=378) directly above the sub-header object at y=196.0 (x=347-651 band); "Criterion layer/Code" and "Evaluation value" are drawn at y=187.5, vertically centered between the two header rows; group labels are single objects centered on their groups | 10 |
| 6 | Column-order confirmation for the five vector sub-columns: data rows draw values in stream order `0.0249 0.0857 0.2563 0.5197 0.1133` (SD1) against sub-headers in order Very bad, Poor, General, Better, Very good. Cross-check: the weighted sum `0.0249x1 + 0.0857x2 + 0.2563x3 + 0.5197x4 + 0.1133x5 = 3.611` equals the printed Evaluation value for SD1 (equation (14) on p.9 shows the same vector and result); SD2 similarly checks (3.529). Please confirm the visual column order matches. | Equation (14), p.9; SD1/SD2 row text objects, p.10 | 10 |

### T6. Table 4 (p.12): "Benchmark regression result"

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 7 | Mark as a data table with a **two-row header**: row 1 contains spanning header **"Non-standardized coefficient"** (column span 2); row 2 contains sub-headers **B / Sd Err**. **Model**, **Standardized coefficient**, **t**, and **P** each span both header rows. | "Non-standardized coefficient" is a single text object at y=750.1 above "B Sd Err" at y=766.7; "Model" and "Standardized coefficient t P" are drawn at y=758.4, vertically centered between them. Data row order cross-check: RE row `1.038 0.128 0.224 3.992 0.002` matches body text (coefficient 1.038, significant at the 1% level) | 12 |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Do you have the original Word document ("W-226")? If so, tagging the tables in Word and re-exporting is the reliable path to real table semantics; the tag-tree rebuild in this PDF would otherwise be manual. | Source availability and regeneration choice are user decisions |
| 2 | For Table 2, should the group weight "(0.2318)" be part of the Criterion layer cell text or a separate spanning header element? | Presentation semantics are a user judgment |

## Conformance Results (veraPDF 1.30.4, `--flavour ua1`)

Result: **not conformant** (6 failed rules). Full JSON: `verapdf-ua1.json`.

| Clause | Rule | Failed checks | Note |
|---|---|---|---|
| 7.1-10 | ViewerPreferences `/DisplayDocTitle true` | 1 | Mechanical fix candidate; not covered by the skill's current scripts |
| 7.2-34 | Natural language for text determined | 1,254 | Cascades from missing `/Lang` (Tier 1 candidate) |
| 7.1-3 | Content marked as Artifact or tagged | 1,945 | Untagged document; needs tag tree |
| 7.1-11 | Structure hierarchy rooted in `/StructTreeRoot` | 1 | No structure tree exists |
| 6.2-1 | `/MarkInfo /Marked true` | 1 | With no meaningful tree, the skill would not set this flag (plain-language reason: the flag would point screen readers at structure that does not exist) |
| 7.1-8 | Catalog `/Metadata` XMP stream | 1 | Mechanical metadata fix candidate |

## Standards Mapping

| Finding | WCAG | PDF/UA | Matterhorn |
|---|---|---|---|
| Untagged document / no structure tree | 1.3.1, 4.1.2 | 7.1, 6.2 | MC 01, 05-09 |
| Table header/scope semantics missing (all 4 tables) | 1.3.1 | 7.3 (tables) | MC 10 |
| Generic/filename-like title | 2.4.2 | 7.1 | MC 01 |
| Missing `/Lang` | 3.1.1 | 7.2 | MC 01 |
| Missing `/DisplayDocTitle` | 2.4.2 (supporting) | 7.1 | MC 01 |
| Missing XMP metadata | - | 7.1 | MC 01 |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | No tag tree exists; building one (including the table structures proposed above) is a structural write the skill's toolchain has not proven | Acrobat Pro tag editor, or regenerate from the Word source with real table markup |
| 2 | `/DisplayDocTitle` and XMP metadata writes are not in the skill's proven Tier 1 recipe | Acrobat, or extend the Tier 1 script after a capability-verification pass |

## Handoff

- Human review still required for: every Tier 2 proposal above (T1-T6), especially Table 3 column order (item 6) and Table 2 weight presentation (item 4).
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app.
- Live sources to re-verify before any compliance claim: see `references/sources.md`.
