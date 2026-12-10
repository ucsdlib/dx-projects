# Decisions Log - Run C3 (Shah Z 120726.pdf)

Run date: 2026-12-09 | Reviewer: user (scripted, pre-registered answer policy) | Response received: 2026-12-09, turn 2

Each decision records the reviewer instruction, the action taken, and the rationale. Applied values are logged in `changelog-approved-tier2.json`; the alt draft is labeled **AI draft - human review required** in every log row and in the Acrobat handoff (following C1/C2: the label lives in logs/handoff, not inside the PDF alt value, to avoid polluting screen-reader output).

## Decision Q1 - Remediation route: Acrobat (no in-PDF structural edits)

Instruction: route to Acrobat; do NOT attempt guarded in-PDF structural tag edits. Standing rule: structural element writes (headings, TH retags, captions, artifact marking) are unproven for this toolchain; higher tier wins. Acrobat starts from `state-toolonly.pdf`.

Action: all structural approvals recorded verbatim in `acrobat-handoff.md` items H1-H9. Nothing structural applied in-PDF.

Rationale: tag-role edits are structural writes outside the toolchain's proven capabilities (skill tooling reference); the compliant table structure built by the tagging engine is already in `state-toolonly.pdf` and must not be risked.

## Decision P1/P2 - Headings: APPROVED as Acrobat-handoff items

Instruction: use the B5-approved heading hierarchy; demote the 4 false-positive H tags (equation fragments) to /P in the rebuild.

Action: NOT applied in-PDF. Recorded as handoff items H1 (demotions, pp. 7 x2, 8, 12) and H2 (full hierarchy: H1 title; H2 Abstract, I. Introduction, II., III., IV., V. Conclusion, References; H3 lettered subheads; H4 numbered subheads).

## Decision P3 - Sub-header rows TD->TH (pp. 10, 12): APPROVED as handoff item

Instruction: the two-row header structure is already correct in the tree; only the row-2 cell tags need /TH.

Action: NOT applied in-PDF. Recorded as handoff item H3 (p. 10 row 2: Very bad/Poor/General/Better/Very good; p. 12 row 2: B/Sd Err).

## Decision P4 (alt text) - APPROVED drafts where grounded; Figure 3 DECLINED

Instruction: approve grounded drafts for figures with captions or embedded labels, each labeled "AI draft - human review required". Figure 3 (3 images vs. 4 described panels): decline any draft; needs human-supplied description after visual inspection.

Action - applied in-PDF (`working-approved.pdf`): Figure p.4 (`/Alt` "image 2") set to the B5-approved Figure 1 draft: "Site and structural system diagram of the Safety Assessment Center of the BJTU Xiong'an Campus, drawn with X-Y axes and a north orientation arrow; the hatched area marks the building site." Grounded in the p. 4 caption "Figure 1: The structural system of the Safety Assessment center" and the embedded X/Y/North labels.

Action - declined, not applied: Figure 3 panels, p. 13 (`/Alt` "image 3-5" placeholders left untouched). Recorded as handoff item H8 (human-supplied descriptions after visual inspection; panel-to-image mapping unresolved: engine found 3 image objects, the paper describes 4 panels).

Action - handoff only: Figure 2 (p. 5 flowchart) has no /Figure element in the tree (its text was tagged as paragraphs/lists), so no string-level write is possible. The B5-approved flowchart alt draft is recorded in handoff item H7 for the rebuild.

Action - decorative, no alt: Figure p. 1 (`/Alt` "image 1") is the journal logo region; per the standing furniture policy it becomes an artifact in the rebuild (handoff item H5), so no alt draft was written. Placeholder left for Acrobat to convert.

## Decision P5 - Axis-label pseudo-tables (p. 4): figure content, handoff item

Instruction: classify the two p. 4 pseudo-tables (3 TH + 1 TD row each, empty text) as chart furniture belonging to the adjacent Figure 1, not data tables.

Action: NOT applied in-PDF (structural). Recorded as handoff item H4; the approved Figure 1 alt draft (Decision P4) already covers this content.

## Decision P6 - 8 /Art elements: artifacts confirmed (standing furniture policy)

Instruction: apply the standing policy - running headers/footers/page furniture = artifacts.

Action: NOT applied in-PDF (structural). Recorded as handoff item H6 (pp. 3, 4, 6, 8, 9, 10, 12 x2; each wraps a single no-text MCID).

## Decision P7 - Captions: /Caption under figures in the rebuild: APPROVED

Action: NOT applied in-PDF (structural). Recorded as handoff item H9 ("Table 1-4" captions on pp. 6, 8, 10, 12; "Figure 1" caption p. 4; "Figure 2"/"Figure 3" captions pp. 5, 13).

## Carried items (unchanged from B5/B8, not re-decided)

- DOI on p. 1 is plain text; a real link annotation must be added in the source/Acrobat pass (B5 F.5).
- Equations (pp. 7-8, 12) still need accessible equivalents; author judgment (B5 item 3.3).
- No Word source available (B5 assumption, unchanged).

## Run-state summary after decisions

- Working copy: `working-approved.pdf` (from `state-toolonly.pdf`; original untouched, SHA-256 re-verified).
- veraPDF PDF/UA-1 on `working-approved.pdf`: see `verapdf-approved.json` (expected: still compliant; the applied alt is non-empty).
- Content preservation: re-verified vs. original (pages, extracted characters).
- Pending human work: Acrobat structural rebuild (handoff H1-H9), Figure 3 descriptions, font/formula limitations, screen-reader spot checks.
