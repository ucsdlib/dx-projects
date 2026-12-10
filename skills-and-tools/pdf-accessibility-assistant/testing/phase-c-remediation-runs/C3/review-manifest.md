# Review Manifest: Shah Z 120726.pdf (C3, tool-only + approved-decisions stages complete)

Run date: 2026-12-09 | Working copy (current deliverable): `working-approved.pdf` | Pre-decision snapshot: `state-toolonly.pdf` | Original preserved: `testing/example-pdfs/Shah Z 120726.pdf`
Input SHA-256: `8d27c8639948bdffa6ce2285e9d0a854d2f39bb568f76c8b7e82f2e6c3d5040a` (re-verified unchanged after the run; see `input-sha256.txt`)
Prior analysis: Phase B5 (full propose-and-approve cycle, approved semantics recorded) and B8 (table geometry)

**Non-claims:** This is not UCSD-approved automated remediation and not a compliance certification. veraPDF reports the working copy as conformant to the PDF/UA-1 checks it runs; that is "aligned with the checks run," not a statement that the document is accessible. Human review is required (below).

## Summary

- 15 pages, all with extractable text (healthy text layer; OCR not needed). Producer: Microsoft: Print To PDF (Word source; no source document available per B5).
- Original was completely untagged (no `/StructTreeRoot`, no `/MarkInfo`), title "Microsoft Word - W-226", no `/Lang`, no XMP.
- Tool-only stage: opendataloader-pdf 2.4.4 auto-tagging + Tier 1 metadata writes.
- veraPDF PDF/UA-1: baseline 6 failed rules / 3,203 failed checks -> **after tool-only stage: compliant, 0 failed rules / 0 failed checks** (`verapdf-baseline.json`, `verapdf-state-toolonly.json`).
- Content preservation: 15/15 pages, identical 61,729 extracted characters on both copies, first words match (`working-copy.pdf` vs `state-toolonly.pdf`).

## Timing (wall clock, this run)

| Segment | Span | Duration |
|---|---|---|
| analysis-to-manifest | start -> baseline analysis + initial tag-tree walk complete | 20 s |
| review-and-decisions | agent-side tag review vs. B5-approved semantics, proposal drafting (user review of Tier 2 proposals happens next; not included) | 145 s |
| apply-and-verify | Tier 1 metadata writes + structure re-inspection + veraPDF + content-preservation check + manifest finalization | 67 s |
| review-and-decisions (turn 2) | user scripted review (duration measured on the reviewer side, not recorded here) | n/a |
| apply-and-verify (turn 2) | approved string-level alt write + handoff package + final verification + manifest update | ~120 s |

## Applied Changes (Tier 1, tool-only stage)

| # | Change | Page | Old | New | Revert |
|---|---|---|---|---|---|
| 1 | Structure tagging run (opendataloader-pdf 2.4.4, `-f tagged-pdf`) | all | untagged | full tag tree: /Document, 500 /P, 5 /H, 36 /L + 72 /LI, 6 /Table (60 /TR, 22 /TH, 235 /TD), 5 /Figure, 8 /Art; `MarkInfo /Marked true` | re-copy `working-copy.pdf` |
| 2 | Set Info `/Title` | doc | "Microsoft Word - W-226" | full article title (B5-approved value, p. 1) | changelog row in `changelog-tier1-metadata.json` |
| 3 | Set catalog `/Lang` | doc | (absent) | `en` | changelog row |
| 4 | `/ViewerPreferences /DisplayDocTitle` | doc | (absent) | `true` | changelog row |
| 5 | XMP `pdfuaid:part` | doc | (absent) | `1` | changelog row |
| 6 | XMP `dc:title` sync | doc | (absent) | same full title | changelog row |
| 7 | `/Tabs S` | - | - | no-op (0 annotation pages) | n/a |

`/MarkInfo /Marked true` was set by the tagging engine itself and is justified by the tag-review below: the tree contains meaningful structure (real tables, lists, figures).

## Applied Changes (Tier 2, user-approved, turn 2)

| # | Change | Page | Old | New | Review status |
|---|---|---|---|---|---|
| 1 | Figure /Alt (string-level write on existing tree, C1/C2 precedent) | 4 | "image 2" | "Site and structural system diagram of the Safety Assessment Center of the BJTU Xiong'an Campus, drawn with X-Y axes and a north orientation arrow; the hatched area marks the building site." | **AI draft - human review required**; approved by reviewer with that label |

Everything else approved is structural and was NOT applied in-PDF (reviewer Q1 decision): full approved values in [acrobat-handoff.md](acrobat-handoff.md), decision rationale in [decisions.md](decisions.md), declined Figure 3 drafts recorded (not applied, not re-proposed).

## Decision Log (turn 2, summary)

| Item | Decision | Disposition |
|---|---|---|
| Q1 route | Acrobat; no in-PDF structural tag edits; base = state-toolonly.pdf | Applied (no structural writes attempted) |
| P1/P2 headings | Approved as handoff items; false H tags demoted to /P in rebuild | Handoff H1-H2 |
| P3 sub-header TD->TH | Approved as handoff item | Handoff H3 |
| P4 alt text | Approved grounded drafts (caption/embedded-label figures, labeled AI draft); Figure 3 DECLINED (3 images vs 4 panels; human-supplied after visual inspection) | p. 4 alt applied; p. 13 declined; handoff H7-H8 |
| P5 pseudo-tables | Figure content (chart furniture), handoff item | Handoff H4 |
| P6 /Art elements | Artifacts per standing furniture policy | Handoff H6; logo also H5 |
| P7 captions | /Caption under figures in rebuild | Handoff H9 |

## Tag-Review Findings (engine output vs. approved semantics)

Verified structurally correct against B5/B8-approved semantics (`tag-tree-walk.json`):

- **Table 1 (p. 6)** and **Table 2 (p. 8)**: header rows TH with Scope, criterion-layer cells carry `/RowSpan` 3/4/5/3 for SD/OI/EB/SH groups. Table 2's group weights ("(0.2318)" etc.) sit inside the criterion-layer cell text, which resolves the B8 open question T4/Q2 in that presentation.
- **Table 3 (p. 10)**: two-row header done right - Criterion layer / Code / Evaluation value with `/RowSpan 2`; "Fuzzy comprehensive evaluation result vector" with `/ColSpan 5` over the five rating sub-columns; correct column order (SD1 row reads 0.0249 | 0.0857 | 0.2563 | 0.5197 | 0.1133 | 3.611, matching equation (14)).
- **Table 4 (p. 12, regression)**: Model `/RowSpan 2`, "Non-standardized coefficient" `/ColSpan 2` over B / Sd Err, Standardized coefficient / t / P `/RowSpan 2` - the clean structure B5 could not confirm from extraction.
- Lists: 36 /L with /Lbl + /LBody pairs; spot-check needed (some may be numbered paragraphs such as the (1)-(5) procedure steps on p. 7).

Tag-quality gaps (all need human approval; none applied):

1. **Section headings are not tagged.** Only 5 /H elements exist: the p. 1 title (correct H1) and 4 false positives on pp. 7 (x2), 8, 12 that wrap equation fragments/glyphs (e.g., the min/max formulas). "Abstract", "I. Introduction", "II. ...", "III. ...", "IV. ...", "V. Conclusion", "References" and all lettered/numbered subheads remain /P.
2. **Sub-header rows are TD, not TH**: p. 10 row 2 (Very bad / Poor / General / Better / Very good) and p. 12 row 2 (B / Sd Err). Screen readers will not announce them as headers.
3. **Placeholder alt text on all 5 figures**: "image 1" (p. 1 journal logo area), "image 2" (p. 4, Figure 1 site diagram), "image 3-5" (p. 13, Figure 3 quantile-regression panels). The p. 5 flowchart (Figure 2, all-text) was not tagged as a figure.
4. **Two pseudo-tables on p. 4** (3 TH + 1 TD row each, empty text): these are Figure 1's axis labels (X, Y, North) captured as a table grid instead of figure content.
5. **8 `/Art` elements** (pp. 3, 4, 6, 8, 9, 10, 12 x2), each wrapping a single MCID with no text: likely decorative graphics/symbols; `/Art` is not the artifact treatment, and the decorative-vs-meaningful call is yours.
6. Captions ("Table 1: ...", "Figure 1: ..." etc.) are plain /P, not /Caption.
7. DOI on p. 1 remains plain text (no link annotation existed in the original; tagging cannot create one).

## Proposals (Tier 2) - RESOLVED in turn 2 (decision log above; P8 reading order confirmed by B5 item 2.1, no action needed)

All drafts are **AI draft - human review required**. Items marked [tag-write] need a tag-tree edit the toolchain has not proven safe (per `references/tooling.md`); if approved I will either attempt a guarded pikepdf `/S` write behind a verified round-trip or route to Acrobat - your call per item.

| # | Proposal | Grounding | Page |
|---|---|---|---|
| P1 | Demote the 4 false headings (2 on p. 7, 1 on p. 8, 1 on p. 12) from /H to /P; they wrap equation fragments | tag-tree MCID contents vs. page text | 7, 8, 12 |
| P2 | Apply the B5-approved heading hierarchy: H1 title; H2 Abstract, I. Introduction, II., III., IV., V. Conclusion, References; H3 lettered subheads (II.A ... IV.C); H4 numbered subheads (II.A.1 etc.) | B5 item 2.2 (approved), section numbering pp. 1-14 | 1-14 |
| P3 [tag-write] | Re-tag p. 10 row 2 and p. 12 row 2 cells from /TD to /TH (column sub-headers) | B8 T5/T6 proposals; tag structure | 10, 12 |
| P4 | Treat the two p. 4 pseudo-tables as part of Figure 1 (figure content), not data tables; assign Figure 1 alt text (B5 declined the draft pending visual review - still open) | axis labels X/Y/North in p. 4 text; B5 item 2.7 | 4 |
| P5 | Alt text: p. 1 "image 1" -> decorative artifact (journal logo; B5 item 3.2 approved decorative); p. 13 "image 3-5" -> B5-approved Figure 3 panel drafts (a)-(d), noting the engine found 3 image objects for 4 panels - needs a visual check of which panel is which; p. 5 flowchart needs /Figure tagging + the B5-approved draft | B5 items 2.8, 2.9, 3.2; captions p. 13 | 1, 5, 13 |
| P6 | Confirm the 8 /Art elements as decorative artifacts (or name the meaningful ones) | single-MCID graphic wraps, no text | 3-12 |
| P7 | Re-tag table/figure captions as /Caption (10+ captions) | captions in text, pp. 4-13 | 4-13 |
| P8 | Reading order: extraction order equals visual order (B5 item 2.1 approved); no action needed unless you see otherwise | B5 item 2.1 | all |

## Open Questions (Tier 3) - resolved or carried

| # | Question | Why it cannot be automated |
|---|---|---|
| Q1 | For P2/P3/P7: attempt the guarded in-PDF tag edits, or route everything to Acrobat? | ANSWERED: Acrobat route; structural values in acrobat-handoff.md |
| Q2 | Which p. 13 image is which Figure 3 panel (engine found 3 images; the paper describes 4 panels)? | OPEN - requires visual inspection; drafts declined per policy (handoff H8) |
| Q3 | Equations (pp. 7-8, 12) still have no accessible equivalents (B5 item 3.3) | Author judgment |
| Q4 | Word source for regeneration? (B5: none available; unchanged assumption) | User decision |

## Checks Not Run

- Visual render of figures (no PDF rasterizer in this environment; extracted-image inspection only)
- Screen-reader spot checks (NVDA/VoiceOver; never certify from Preview.app)
- Secondary checkers (outloud/horn not installed)

## Handoff

- Human review still required for: the applied Figure 1 alt draft (AI draft - human review required), the Acrobat rebuild (handoff H1-H9), Figure 3 human-supplied descriptions, equations, and screen-reader spot checks (NVDA/VoiceOver; Tables 1-4 header announcement, heading jumps, figures).
- Acrobat base file: `working-approved.pdf` (or `state-toolonly.pdf` if the alt write is to be redone). After-scan copy: `../improved-pdfs/C3-Shah-Z-120726-improved.pdf`.
- Live sources to re-verify before any compliance claim: see `references/sources.md`.
