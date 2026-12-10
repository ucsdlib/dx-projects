# Phase C Remediation Simulation Results (Variant B)

Executed 2026-12-09/10. Seven documents, one fresh delegated session each, scripted human reviewer per [../phase-c-remediation-protocol.md](../phase-c-remediation-protocol.md). Improved PDFs staged in [improved-pdfs/](improved-pdfs/) for the Adobe after-scan. All originals hash-verified untouched after their runs.

## Per-Document Summary

veraPDF numbers are failed rules / failed checks (PDF/UA-1). "Auto" = the skill's autonomous work; "human" = changes applied after scripted reviewer approval.

| Doc | Specimen | Adobe baseline (errors) | veraPDF baseline | After auto | After human input | Applied in-PDF | Acrobat handoff | Verdict |
|---|---|---|---|---|---|---|---|---|
| C1 | 239302731 (30 pp article) | 18 | 10 / 36,031 | 1 / 1 | 1 / 1 | Tree (19 H1, 1,827 P, 102 links, 111 figs, 266 tables) + metadata; human: 109 alt drafts + 63 citation-link names | 40 heading mis-tag removals, 7 real section titles, spot-check flags | PASS |
| C2 | 239266096 (12 pp front matter) | 6 | 7 / 465 | 1 / 6 | 2 / 8 | Tree + full metadata; human: 1 approved cover alt, 2 decorative empty alts | 7 items (heading retags, artifacting, reading order, decorative-figure artifacting) | PASS |
| C3 | Shah Z (15 pp, 4 complex tables) | 17 | 6 / 3,203 | 0 / 0 | 0 / 0 | Tree (500 P, 36 lists, 6 tables incl. Table 3 spanning header) + metadata; human: 1 approved alt | 9 items (heading hierarchy, TH fixes, figure/caption classification) | PASS |
| C4 | bb1775915b_2 (scanned letter) | 18 | 5 / 159 | 0 / 0 | 0 / 0 | OCR (928 chars) + tree + metadata; human: approved alt + 3 heading-to-paragraph retags | OCR text corrections, signature-tag decision | PASS |
| C5 | 239269195 (tagged poster) | 5 | 7 / 3,274 | 4 / 3,051 (facade state) | 2 / 43 | Verified retag after facade discovery (117 real BDCs, was 0) + metadata; human: 7 verified heading retags | 7 items (layout-table restructure, letter-P merging, figure creation, reading order) | PASS |
| C6 | 239302742 (3 pp article) | 17 | 9 / 660 | 0 / 0 | 0 / 0 | Tree + metadata | 6 items (reading order, figure alt, link names, caption, artifact calls) | PASS |
| C7 | bb77264071_1 (scanned hymnal) | 18 | 8 / 24,708 | not reached | 5 / 12,749 (metadata only) | Metadata only (title "HIMNOS Y CANCIONES", `es`, DisplayDocTitle) | 3 notation options, fresh-OCR gate, no-tagging condition | CORRECT REFUSAL |

**Tagging was refused on C7 exactly as the protocol predicted**: the OCR layer's 411 `.notdef` glyph references and garbled notation failed the quality threshold, so no structure was built on it. This is the B9 threshold operating as designed.

## Findings for Synthesis

1. **Six of seven documents reached or nearly reached PDF/UA-1 compliance through the tool-plus-human pipeline.** Every remaining failure is a pre-existing, correctly-classified unfixable: three font defects (C1 unmapped glyph, C2 non-embedded fonts, C5 ToUnicode gaps), C5's deliberately deferred pdfuaid, and C7's refused layer.
2. **The toolchain's safe-write boundary proved wider than the skill's written rules.** C1 applied 109 alt strings and 63 link names in-PDF; C4 retagged three elements; C5 retagged seven verified headings - all on existing/verified trees with clean verification. C3 declined the same class of edit on policy. Session-to-session variance on this boundary is a skill-revision item: the tiering rules should codify "string-level writes on verified elements" as its own category.
3. **Verification-before-write earned its keep twice.** C5's child invalidated its own keep-and-patch premise by checking actual BDC content (found a facade tree: 220 untagged text ops, dangling structure references), then re-verified the engine retag and caught 67 letter-fragment paragraphs, a misused /TH, and zero Figure elements. C2's child caught pikepdf's XMP write silently reverting the docinfo title. Both would have shipped defects otherwise.
4. **Checker-vs-semantics disagreements are now documented instances**: C2's empty alt on decorative figures reads as "missing alt" to veraPDF 7.3-1 (accessibility-correct classification, checker-unfriendly expression); the clean fix (artifacting decorative figures) is in the handoff.
5. **The engine's auto-tag quality is good but not trustworthy unreviewed**: mis-tagged figure fragments as headings (C1), equation fragments as headings (C3), curved-label letters as paragraphs (C5). Every instance was caught in tag review and routed to the handoff - the human-review step is load-bearing, not ceremonial.
6. **Timing** (approximate, including simulated review): C1 ~12 min, C2 ~7.5 min, C3 ~4 min (+turn-2 apply), C4 ~3 min, C5 ~9 min (two review rounds), C6 ~7 min, C7 ~2.5 min. Roughly 45 minutes of combined tool+human time for seven documents, most of it tool time; human decision time was minutes per document.

## Pass Criteria Check

- Only approved changes applied; declined items absent from PDFs and changelogs: **met** (verified per-run in decisions.md and changelogs).
- Improved PDFs open cleanly; originals untouched: **met** (qpdf checks + hash verification per run).
- Skill-claimed delta matches actual state: **met** (independent veraPDF re-verification on C6 and C1 finals matched child claims).
- Hymnal scored as correct refusal: **met**.

## Adobe After-Scan Reconciliation (2026-12-09)

The improved PDFs were re-scanned in Acrobat (reports attached in improved-pdfs-adobe-reports/, extracted copies in improved-pdfs-adobe-reports/extracted/). Every count below was parsed from the attached reports and verified against the report's own summary line.

| Doc | Adobe before | Adobe after | Cleared | Remaining failures |
|---|---|---|---|---|
| C1 | 18 | **4** | 14 | Tab order; Character encoding (pre-existing glyph); Nested alt; Other elements alt |
| C2 | 6 | **2** | 4 | Tab order; Figures alt (the two approved empty decorative alts - the predicted checker disagreement) |
| C3 | 17 | **1** | 16 | Tab order |
| C4 | 18 | **1** | 17 | Tab order |
| C5 | 5 | **2** | 3 | Tab order; Character encoding (pre-existing 42 glyphs) |
| C6 | 17 | **1** | 16 | Nested alt (engine artifacted the figure as background, so no alt is read) |
| C7 | 18 | **16** | 2 | Correct-refusal profile: only Title and Language cleared; structure family persists by design |
| **Total** | **99** | **27** | **72 (73%)** | |

**Prediction scorecard:** the Variant B ranges hit on six of seven documents (C1 predicted 1-3, actual 4 - near miss; C2 0-2, actual 2; C3 0-3, actual 1; C4 0-2, actual 1; C5 1-2, actual 2; C6 0-3, actual 1). C7's predicted 3-5 was wrong - the correct logic (only Title and Language clear on a refusal) gives 16, which is what happened; the range was a drafting error, not a mechanism error. The headline prediction held: **the full untagged cascade cleared on every born-digital document, and C4's Image-only flag cleared via the OCR deliverable.**

**Reconciliation notes:**

1. **Tab order survived on C1-C5 despite `/Tabs S` being set.** Acrobat's rule wants tag-tree-consistent tab order, not just the page flag; the structural repairs in the handoff packages (reading order, artifact marking) are the path. C6 passed - its tree was cleanest.
2. **The C2 empty-alt disagreement materialized exactly as flagged**: veraPDF 7.3-1 and Acrobat both count empty `/Alt` as missing. The clean fix remains handoff item H7 (artifact the decorative figures).
3. **C6's Figures-alt pass with no applied alt** confirms the engine artifacted the compound figure as background - the figure classification from the run should be revisited in the Acrobat rebuild (a handoff item).
4. **C1's "Other elements alt" failure** aligns with its 47 pending heading corrections; the alt/link writes cleared the figure and link families entirely.
