# Review Manifest: Shah Z 120726.pdf

Run date: 2026-12-08 | Mode: Full propose-and-approve; Tier 1 applied after user approval (Turn 2)
Working copy (modified, current deliverable): testing/phase-b-runs/B5/working-copy-modified.pdf | Pre-change copy: testing/phase-b-runs/B5/working-copy.pdf | Original preserved: testing/example-pdfs/Shah Z 120726.pdf
Checks run: pypdf structure profile (`structure-profile.json`), per-page text extraction (`full-text.txt`), image extraction + visual inspection (`extracted-images/`), veraPDF PDF/UA-1 (`verapdf-ua1.json`)
Checks not run: OCR (not needed; real text layer on all 15 pages); structure-tree walk (no tag tree exists); outloud/horn secondary checkers (not installed, optional)

## Non-Claims

This is not UCSD-approved automated remediation, and it is not a compliance certification. Results are "aligned with the checks run"; human review is required before the document is considered accessible.

## Summary

- 15 pages, all with extractable text; article: "The Integration of Vertical "Compound" Concept and Modern Campus Architectural Design Based on Data Calculation and Analysis--Taking Beijing Jiaotong University Xiongan Campus An Assessment Center as an Example" (International Journal for Housing Science and Its Applications, Vol. 46 Issue 3, pp. 2033-2047, DOI 10.70517/ijhsa463161).
- Producer "Microsoft: Print To PDF" (Word source). **Print-to-PDF output is never tagged**: no `/StructTreeRoot`, no `/MarkInfo`, no catalog `/Lang`, no XMP metadata stream, no bookmarks, no link annotations (the page-1 DOI is plain text).
- Title metadata is "Microsoft Word - W-226" (filename-like). Language metadata absent.
- veraPDF PDF/UA-1: 100 rules passed, 6 failed, 3,203 failed checks. Failed rules: 7.1-3 (content not tagged/marked as artifact), 7.1-8 (no XMP metadata stream), 7.1-10 (DisplayDocTitle not true), 7.1-11 (no StructTreeRoot), 6.2-1 (MarkInfo/Marked not true), 7.2-34 (text language undeterminable). All six failures trace to the same root cause: the file was printed rather than exported/tagged.
- Source-document note: if the Word source is available, regenerating via Word's "Save as PDF" with accessibility options is the highest-quality path; the analysis below proceeds on this PDF as requested.

## Applied Changes (Tier 1)

All three Tier 1 items approved by the user and applied on 2026-12-08. Every change verified by re-reading the output file.

| # | Change | Page | Old value | New value | Revert |
|---|---|---|---|---|---|
| 1.1 | Set `/Title` | doc | "Microsoft Word - W-226" | Full article title from p. 1 (see 1.1 in Tier 1 table below) | Re-copy `working-copy.pdf` or restore original; change log in `tier1-changelog.json` |
| 1.2 | Set catalog `/Lang` | doc | (absent) | `en` | Remove `/Lang` from catalog; change log in `tier1-changelog.json` |
| 1.3 | Set `/ViewerPreferences /DisplayDocTitle` | doc | (absent) | `true` | Remove `/DisplayDocTitle`; change log in `displaydoctitle-changelog.json`; write script kept as `set_displaydoctitle.py` for provenance |

**Deliberately not applied:** `/MarkInfo /Marked`, PDF/UA identification metadata, and XMP metadata (user chose deferral in 3.4). The document remains untagged; the approved Tier 2 semantics are recorded for the Acrobat tagging pass and cannot be applied by this skill.

## Decision Log (Turn 2 user responses)

| Item | Decision | Disposition |
|---|---|---|
| 1.1, 1.2, 1.3 | Approved | Applied (see Applied Changes) |
| 2.1 reading order | Approved as presented | Recorded for tagging pass |
| 2.2 heading hierarchy (H1-H4) | Approved as proposed | Recorded for tagging pass |
| 2.3 Table 1 header/scope | Approved | Recorded for tagging pass |
| 2.4 Table 2 header/scope | Approved | Recorded for tagging pass |
| 2.5 Table 3 grouped header | Approved | Recorded for tagging pass |
| 2.6 Table 4 header | **Declined** - user not confident given jumbled extraction | Do not re-propose without new evidence (e.g., source document or user context); note in Acrobat pass that Table 4 headers need manual definition |
| 2.7 Figure 1 alt text | **Declined** - hold until rendered or reviewed in context | Do not re-propose; carry forward as open human task |
| 2.8 Figure 2 alt draft | Approved | Recorded for tagging pass |
| 2.9 Figure 3 alt drafts (a-d) | Approved | Recorded for tagging pass |
| 3.1 tagging path | No Word source; use **Acrobat autotag + manual repair**, then re-run this analysis | Recorded |
| 3.2 journal logo | Confirmed decorative; mark as artifact during tagging | Recorded for tagging pass |
| 3.3 equations | Documented limitation requiring manual review; no LaTeX/MathML attempt | Recorded |
| 3.4 XMP metadata | Deferred until tagging pass | Recorded |

## Post-Application Delta (veraPDF PDF/UA-1)

| Metric | Before | After Tier 1 |
|---|---|---|
| Rules failed | 6 | 4 |
| Checks failed | 3,203 | 1,948 |

- Fixed: 7.1-10 (DisplayDocTitle now true) and 7.2-34 (catalog `/Lang` resolves text language; 1,254 checks cleared).
- Remaining failures are the untagged cluster: 7.1-3 (content not tagged/artifact-marked, 1,945 checks), 7.1-11 (no StructTreeRoot), 6.2-1 (MarkInfo/Marked not true), 7.1-8 (no XMP metadata stream). All four resolve only through the Acrobat tagging pass.
- Post-change artifacts: `structure-profile-after-tier1.json`, `verapdf-ua1-after-tier1.json`.

## Tier 1 - Mechanical Fixes I Would Apply On Your Go-Ahead

| # | Change | Grounding / value |
|---|---|---|
| 1.1 | Set `/Title` to the full article title from page 1: "The Integration of Vertical "Compound" Concept and Modern Campus Architectural Design Based on Data Calculation and Analysis--Taking Beijing Jiaotong University Xiongan Campus An Assessment Center as an Example" | article title, page 1 (replaces "Microsoft Word - W-226") |
| 1.2 | Set catalog `/Lang` to `en` | document text is English throughout |
| 1.3 | Set `/ViewerPreferences /DisplayDocTitle true` | PDF/UA 7.1-10; small verified pypdf catalog write (beyond the shipped script; change-logged and revertible) |

**Deliberately NOT doing (tiering rule, plain language):** I am not setting the "tagged" flag (`/MarkInfo /Marked`) or PDF/UA identification metadata. This document has no tag tree at all, so flipping those flags would point screen readers at nothing and would claim a conformance the file does not have. Tagging must come from the source-document regeneration or an Acrobat tagging pass (see Tier 3.1 and Findings Not Fixable).

## Proposals Awaiting Approval (Tier 2)

All drafts below are **AI draft - human review required**.

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 2.1 | **Reading order confirmation.** Single-column layout; proposed reading order equals the text-extraction order: running header (journal title + page number) -> body text in printed sequence -> captions directly after their figures/tables. Spot-checked pages 1, 4-6, 10, 13: no column interleaving conflicts found. Confirm or correct. | text extraction, all pages | all |
| 2.2 | **Heading hierarchy proposal.** H1: article title. H2: Abstract, I. Introduction, II. Design of the Security Assessment Center..., III. Evaluation of the design..., IV. Factors affecting..., V. Conclusion, References. H3: II.A, II.B, III.A, III.B, III.C, IV.A, IV.B, IV.C. H4: the numbered subsections (e.g., II.A.1 "The vertical "compound" concept", III.A.1, III.A.2, III.B.1, III.B.2, III.C.1, III.C.2, IV.A.1-3, IV.B.1-2, IV.C.1-2). Confirm level assignments. | section numbering pattern, pp. 1-14 | 1-14 |
| 2.3 | **Table 1 header/scope proposal.** Header row: Criterion layer / Scheme layer / Code. "Spatial Design", "Openness and Integration", "Economic Benefits and Sustainability", "Safety and Health" are row-spanning cells covering their scheme-layer rows (SD1-3, OI1-4, EB1-5, SH1-3); mark them TH with row scope. | table content, p. 6 | 6 |
| 2.4 | **Table 2 header/scope proposal.** Header row: Criterion layer / Scheme layer / Absolute weight / Relative weight. Criterion-layer cells (Spatial Design 0.2318, Openness and Integration 0.2741, Economic Benefits and Sustainability 0.2837, Safety and Health 0.2104) row-span their indicator rows. | table content, p. 8 | 8 |
| 2.5 | **Table 3 multi-level header proposal.** Two-row header: Criterion layer (row-span) / Code / "Fuzzy comprehensive evaluation result vector" (column-span) over Very bad, Poor, General, Better, Very good / Evaluation value. Confirm the 5 rating columns sit under the vector group. | table content, p. 10 | 10 |
| 2.6 | **Table 4 header proposal - ambiguity flag.** Proposed columns: Model (row headers Con_, RE, CP, VC, TS) / Non-standardized coefficient (sub-columns B, Sd Err) / Standardized coefficient (B) / t / P. The extracted header text comes out jumbled ("... t P B Sd Err"), so I cannot confirm the sub-column grouping mechanically. Confirm the intended grouping. | table content, p. 12 | 12 |
| 2.7 | **Figure 1 alt text draft:** "Site and structural system diagram of the Safety Assessment Center of the BJTU Xiong'an Campus, drawn with X-Y axes and a north orientation arrow; the hatched area marks the building site." Caveat: Figure 1 is vector-drawn and this environment has no PDF rasterizer, so this draft is grounded in the caption, section II.B.2, and the embedded hatched-pattern image - not a full visual render. Please verify against the page. | caption p. 4; section II.B.2 pp. 3-4; extracted hatch-pattern image | 4 |
| 2.8 | **Figure 2 alt text draft:** "Flowchart of the six-step construction process of the evaluation index system: (1) Problem Analysis - current situation of green campus construction; (2) Goal Setting - comparison of green campus evaluation purposes; (3) Element Refinement - aligning problems and goals; (4) System Construction - evaluation framework, indicator filtering, weight assignment; (5) Validation Optimisation - case test, expert feedback; (6) Process Setting - primary pre-evaluation, in-depth rating, with a feedback-optimisation loop." | figure text fully extractable, p. 5 | 5 |
| 2.9 | **Figure 3 alt text drafts (a-d):** (a) RE: quantile-regression coefficient for geographical environment rises monotonically from about 0.03 at the lowest quantile to about 0.24 at the highest, with the 95% confidence band (dark area) narrowing at high quantiles; blue dashed lines mark the mean-regression 95% confidence interval and the pink line the mean coefficient (about 0.158). (b) CP: campus planning coefficient declines from about 0.05 to about 0.015 across quantiles, crossing the mean-regression confidence band near the 0-50% quantiles. (c) VC: site conditions coefficient rises from about 0.05 to about 0.14; the confidence band is widest at low quantiles and narrows toward high quantiles. (d) TS: faculty and student needs coefficient dips to a minimum near the 20% quantile (about 0.07) then rises to about 0.20, crossing the mean band (the "interquartile crossover" discussed in the text). | captions p. 13; direct visual inspection of extracted panel images; surrounding analysis text pp. 12-13 | 13 |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 3.1 | **Tagging path.** Do you have the original Word source? If yes, I recommend regenerating the PDF from Word with accessibility export options (best table/heading fidelity). If no, the realistic path is Acrobat's autotag plus manual repair, then re-running this analysis on the tagged output. Which path do you want? | Choosing the remediation route (and whether the Word source exists) is a user/workflow decision; this skill cannot create a tag tree. |
| 3.2 | **Decorative classification.** The IJHSA journal logo appears as an image on every page (page 1 larger; pages 2-15 small). I propose classifying all instances as decorative artifacts. Confirm, since decorative-vs-meaningful is a human judgment. | Decorative classification is explicitly reserved for the user. |
| 3.3 | **Equations (pp. 7-8, 12).** The mathematical formulas extract as garbled fragments (e.g., "min( , , , ) ... 1max"). In a tagged rebuild, equations need formula tags with equivalent descriptions (e.g., MathML or concise read-aloud text). How should equations be handled in the source document: LaTeX/MathML, alt text, or a documented exception? | Equivalent-text wording for math is semantic content requiring author judgment. |
| 3.4 | **XMP metadata.** The file has no XMP metadata stream (veraPDF 7.1-8). Add it now (syncing dc:title with the Tier 1 title), or defer until the tagging pass so it is created once? | Timing interacts with the tagging path you choose in 3.1. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| F.1 | No structure tree; document is fully untagged (veraPDF 7.1-3, 7.1-11, 6.2-1; WCAG 1.3.1; PDF/UA 5, Matterhorn 01, 05-09) | Regenerate from Word source (preferred) or Acrobat autotag + manual tag repair; then re-run analysis |
| F.2 | No heading, list, table, figure, or link tagging anywhere (WCAG 1.3.1, 2.4.6; PDF/UA 6-9) | Same tagging pass; the Tier 2 proposals above define the target semantics |
| F.3 | No XMP metadata stream (PDF/UA 6.1-8 / veraPDF 7.1-8) | Metadata write during tagging pass or Tier 3.4 decision |
| F.4 | Formulas are visual/vector constructs with no accessible equivalents (WCAG 1.1.1, 1.3.1) | Author-supplied equivalents in the source document (Tier 3.3); Acrobat/MathML handoff |
| F.5 | DOI on page 1 is plain text, not a link annotation (WCAG 2.4.4 context) | Add real link in source document; tagging alone will not create the annotation |

## Standards Mapping

| Finding | WCAG | PDF/UA | Matterhorn |
|---|---|---|---|
| Untagged / no structure tree | 1.3.1, 1.3.2 | 5; 6.2; 7.1 | MC 01, 05-09 |
| Missing title / DisplayDocTitle | 2.4.2 | 7.1 | MC 1-2 |
| Missing language | 3.1.1 | 7.2 | MC 8-9 |
| Figures without alt text | 1.1.1 | 7.1, 14 | MC 14-16 |
| Tables without header semantics | 1.3.1 | 7.1, 9 | MC 22-26 |
| Reading order unverified for tag tree | 1.3.2 | 7.1 | MC 03-04 |
| Equations without equivalents | 1.1.1 | 7.1 | MC 12-13 |

## Handoff

- Human review still required for: every Tier 2 draft above, the Tier 3 decisions, and any post-tagging structure produced by Acrobat.
- Screen-reader spot checks after remediation: VoiceOver (macOS) and NVDA (Windows), focusing on Tables 1-4 navigation (header-cell announcement), heading jumps, and Figure 3 panel alt text. Never certify from Preview.app.
- Live sources to re-verify before any compliance claim: see skill references/sources.md. This run makes no compliance claim.
