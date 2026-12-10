# Adobe Acrobat Checker vs. Skill Detection and Resolution

Compares the Acrobat accessibility checker baseline (`testing/example-pdfs/adobe-accessibility-review/baseline-summary.md`, 2026-12-09) against the skill's Phase B analysis manifests (2026-12-08). Method: [README.md](README.md). All skill runs analyzed pristine originals in analysis or propose-and-approve mode; none modified the specimens.

## Crosswalk: Acrobat Rules to Skill Findings

| Acrobat rule / family | Skill finding that covers it | Notes |
|---|---|---|
| Tagged PDF; Tagged content; cascade rules (Tables, Lists, Headings, most alt-text rules) | "No usable tag tree" root cause, characterized per document (absent, shell, or sparse tree) | One skill finding explains the Acrobat cascade; manifests quantify depth (e.g., 5 MCRs, 3,004 untagged items, 65 untagged checks) |
| Logical Reading Order (manual check) | Reading-order analysis: stream-order verification (B1), two-column conflict + full proposal (B7), shell-tree order proposal (B6) | Skill covers this Adobe manual-check item, sometimes beyond what the checker can see |
| Title (DisplayDocTitle) | ViewerPreferences `/DisplayDocTitle` finding; Tier 1 or applied | Distinct from title *metadata*, which Acrobat does not check directly |
| Primary language | Catalog `/Lang` missing; Tier 1 candidate or applied | |
| Tagged annotations; Tab order | Link annotation inventory (no `/Contents`, no `/Tabs S`) via pypdf + veraPDF 7.18.x | Detected only where annotations exist |
| Character encoding | Glyph-to-Unicode mapping gaps via veraPDF 7.21.7/7.21.8 | |
| Figures alt text (when tagged) | `/Figure` elements lacking `/Alt` (B3); figure classification + draft pipeline | On untagged docs this is cascade, not itemized |
| Other elements alternate text | Page furniture (headers/footers/logos) as artifact candidates | Semantic framing differs: Acrobat wants alt, skill proposes artifact classification |
| Image-only PDF | No-text-layer detection + OCR path | Skill resolves this one; Acrobat can only flag it |
| Bookmarks | Outline presence noted in every manifest | Informational only |
| Color contrast | Not checked by the skill | Out of scope; remains a human task |
| Forms (Tagged form fields, Field descriptions) | AcroForm surveyed in every manifest | All seven specimens have 0 fields, so no test coverage here |

## Detection Matrix

Statuses per [README.md](README.md). Only Acrobat-failed categories appear. A = detected, P = partial (root cause / awaits tagging), S = skill-only (Acrobat passed, skill flagged).

| Document | Doc failures covered | Page Content | Alt Text | Tables | Lists | Headings |
|---|---|---|---|---|---|---|
| 239266096 | Tagged PDF A (shell tree); Language A (applied); Title A (applied) | Tagged content A (65 checks quantified); Tab order P | Other elements A (footer artifact candidates) | - | - | - |
| 239269195 | Language A; Title A | Tagged content A (deeper than Acrobat: 5 MCRs, 3,004 items); Tab order P; Character encoding A (42 glyphs) | Figures **S** (4 `/Figure` without `/Alt`; Acrobat passed this) | - | - | - |
| 239302731 | Tagged PDF A; Title A | Tagged content A; Tagged annotations A (102 links); Tab order A (`/Tabs S`); Character encoding A (1 glyph) | Figures A (11 figures inventoried, drafts on request); others P (cascade) | P (cascade; no real tables) | P (cascade) | P (cascade; headings exist in text) |
| 239302742 | Tagged PDF A; Title A (candidate) | Tagged content A; Tagged annotations A (21 links); Tab order A | Figures A (Fig. 1 classified; alt deferred to approval); others P | P (cascade; no real tables) | P (cascade) | P (headings identified in reading-order proposal) |
| Shah Z 120726 | Tagged PDF A; Language A (applied); Title A (applied) | Tagged content A; Tab order P | Figures A (2 approved, 1 declined with reason) | **A** (all 4 tables: header/scope structure proposed, math-verified) | P (cascade) | A (H1-H4 hierarchy proposed and approved) |
| bb1775915b_2 | Image-only A (**resolved via OCR**); Tagged PDF A; Language A (candidate); Title A (candidate) | Tagged content A; Tab order P | Figures P (full-page letter image; classification pending) | P (cascade; none real) | P (cascade) | P (cascade) |
| bb77264071_1 | Tagged PDF A; Language A (candidate `es`); Title A (candidate); Bookmarks A (none in 71 pp) | Tagged content A; Tab order P; Character encoding **S** (411 `.notdef`; Acrobat passed) | Figures A-as-refused (notation unanswerable; skill stopped correctly) | P (cascade; refused on garbled layer) | P (cascade) | P (refused on garbled layer) |

**Roll-up:** the untagged/root-cause finding covers 7 of 7 documents. Of the Acrobat-failed category cells, every one is either explicitly detected or covered by the root cause; there are no category-level misses. The split matters: roughly half the cells are explicit findings with document-specific detail; the rest are cascade cells where only tag-tree creation (Acrobat or source regeneration) can move the checker. Two skill-only findings exist where Acrobat passed but the skill flagged real problems (figure alt on 239269195; `.notdef` glyphs on the hymnal).

## Resolution Ladder (data so far)

Buckets per [README.md](README.md). Only B5, B6, and B4 ran apply cycles; the rest have proposals awaiting the Phase C remediation simulation.

| Document | Applied in PDF | Handoff (human-approved) | Human-only / declined |
|---|---|---|---|
| 239266096 (B6) | 7 Tier 1 writes (title Info+XMP, `/Lang`, DisplayDocTitle, Producer/Creator sync, PDF/UA ID); veraPDF 7 to 3 failed rules, 465 to 72 failed checks, 0 regressions | 4 approvals: 2 alt texts, reading order, 3 headings; artifact decisions for footer + blank page; Acrobat package of 9 steps delivered | MarkInfo override declined (correctly refused); font embedding human-only |
| Shah Z (B5) | 3 Tier 1 writes (title, `/Lang`, DisplayDocTitle); veraPDF 6 to 4 failed rules, 1,254 checks cleared | 6 approvals (reading order, headings, Tables 1-3 semantics, Fig 2-3 alt drafts) recorded for tagging pass | Table 4 headers declined (jumbled extraction); Fig 1 alt declined; XMP deferred; equations human-only |
| bb1775915b_2 (B4) | OCR executed after 4-step escalation (69 DPI scan diagnosed); text layer produced | Title + language values drafted, awaiting confirmation | Tag tree (Acrobat); layout anomaly decision |
| 239302731, 239269195, 239302742, bb77264071_1 | none (analysis-only runs) | proposals recorded in manifests | pending Phase C simulation |

The B6/B5 pattern is the expected shape at scale: Tier 1 clears the Acrobat Document-category failures (title, language) plus veraPDF metadata rules; everything structural lands in the handoff bucket. This is why the Phase C prediction table below matters before reading any after-scan.

## Disagreement Register

| # | Document | Direction | Detail |
|---|---|---|---|
| 1 | 239269195 | Skill found, Acrobat passed | All 4 `/Figure` elements lack `/Alt` (also veraPDF 7.3-1). Acrobat's alt-text rules passed because the figures are tagged but the checker did not fail empty alt on this partially-tagged poster. |
| 2 | bb77264071_1 | Skill found, Acrobat passed | 411 `.notdef` glyph references from the Paper Capture OCR font (veraPDF 7.21.8-1). Acrobat's Character encoding rule passed. |
| 3 | All untagged docs | Framing difference | Acrobat reports up to 17-18 discrete failures; the skill reports one root cause with per-document depth. Count-based comparison overstates skill misses; crosswalk resolves it. |
| 4 | 239266096 | Framing difference | Acrobat "Other elements alternate text" (alt for furniture); skill proposes artifact classification of the same furniture. Different remedies for the same observation; the skill's framing matches PDF/UA artifact practice. |
| 5 | All docs | Acrobat manual-check items | Logical reading order is partially covered by skill proposals (B1 verified stream order; B7 full proposal). Color contrast: skill out of scope, no finding. Navigation links: N/A on this corpus. |

## Threats to Validity

- Skill manifests come from single fresh-session runs on 2026-12-08; re-runs could classify edge cases differently (the tiering rules were amended after Phase A).
- Seven documents is a small corpus, deliberately stratified rather than random.
- Acrobat ran on attachment-carrying copies; the checker output reflects pre-attachment content, but hash-level comparisons must use the pristine originals.
- Phase B manifests postdate two skill-rule changes adopted from Phase A findings (MarkInfo tiering, per-item AI-draft labels), so Phase A manifests are not directly comparable.
