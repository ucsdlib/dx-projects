# Review Manifest: 239266096.pdf (front matter, Principles of Bioseparations Engineering)

Run date: 2026-12-09 | Original preserved: `testing/example-pdfs/239266096.pdf` (SHA-256 `61cddfb...554`) | Working copy: `239266096-working.pdf` in this folder

Non-claims: not UCSD-approved automated remediation; not a compliance certification; aligned with the checks run only. Human review is required before this document is considered accessible.

## Summary

12-page front matter of *Principles of Bioseparations Engineering* (Raja Ghosh, World Scientific, 2006): cover, blank page, title page, copyright page, dedication, acknowledgements, preface (2 pp), contents (4 pp). Source: PageMaker 7.0 via Ghostscript (2012); XMP source filename "HueyLing - Principles of Bioseparations.pmd" (regeneration path exists if the publisher can re-export from a modern source). Pages 1-3 are full-page scans with a usable text layer; pages 4-12 are born-digital. A "Downloaded from www.worldscientific.com ... not permitted" notice is printed on every page. No annotations, no form fields (empty AcroForm), no bookmarks, no tables.

Checks run: pypdf structure inspection, veraPDF 1.30.4 (ua1), qpdf available (not needed), text-layer and word-preservation check, full structure-tree walk with MCID text mapping (`tag-review-dump.json`).
Checks not run: none declined; OCR not needed (text layer present on all pages); secondary checkers not installed.

## Applied Changes (Tier 1)

| # | Change | Page | Revert |
|---|---|---|---|
| 1 | Structure tagging run (opendataloader-pdf 2.4.4, pre-approved) -> `239266096-working_tagged.pdf` | all | delete tagged/tier1/toolonly files; original untouched |
| 2 | Info /Title: "FRONT MATTER" -> "Principles of Bioseparations Engineering" (grounded: title page) | doc | restore from `239266096-working.pdf` |
| 3 | Catalog /Lang: (none) -> `en` | doc | restore from `239266096-working.pdf` |
| 4 | MarkInfo /Marked: (none) -> true (meaningful tree present after tagging) | doc | restore from `239266096-working.pdf` |
| 5 | ViewerPreferences /DisplayDocTitle -> true | doc | changelog-probe-tier1.json |
| 6 | XMP pdfuaid:part -> 1 | doc | changelog-probe-tier1.json |
| 7 | /Tabs -> /S on pages with annotations (0 pages: no annotations exist) | n/a | no-op, recorded |
| 8 | XMP dc:title + Info /Title synced to "Principles of Bioseparations Engineering" (pikepdf XMP write had re-synced docinfo from stale XMP; caught and corrected) | doc | changelog-title-sync.json |

Snapshot after tagging + Tier 1 metadata: `state-toolonly.pdf` (SHA-256 `79255c3...29f`).

## Verification (apply-and-verify)

- veraPDF ua1 on `state-toolonly.pdf`: 1 rule / 6 checks failed - only 7.21.4.1 t1 (6 non-embedded font instances). Baseline was 7 rules / 465 failed checks.
- Content preservation: 12 pages, 1,847 extracted words identical (first/last words match) before and after.
- Structure: /Document, 42 /P, 18 /L (109 /LI, 108 /Lbl, 109 /LBody), 7 headings, 3 /Figure with placeholder alt. No RoleMap, no ActualText, no tables, no links.

## Tag Review + Decisions (Tier 2)

All 9 proposals were approved by the reviewer on 2026-12-09 19:23:26 PST (scripted, pre-registered answer policy). Original proposal rows are preserved below with status; full rationale in [decisions.md](decisions.md); applied values in [changelog-approved-tier2.json](changelog-approved-tier2.json); approved-but-not-applied structural values in [acrobat-handoff.md](acrobat-handoff.md).

| # | Proposal | Grounding | Page | Status |
|---|---|---|---|---|
| 1 | Heading fix: publisher logo "World Scientific" tagged /H2 -> /P; title-page title (currently /P) -> /H1 | visual layout p.3; cover already H1 | 3 | APPROVED -> Acrobat handoff H1 |
| 2 | Running header "PRINCIPLES OF BIOSEPARATIONS ENGINEERING" tagged /H3 -> artifact (matches artifacted headers on pp. 4, 8, 10-12) | element order; consistent engine treatment elsewhere | 4 | APPROVED -> Acrobat handoff H2 |
| 3 | Dedication "To my wife, Sutapa" tagged /H1 -> /P (decorative dedication, not a section) | visual layout p.5 | 5 | APPROVED -> Acrobat handoff H3 |
| 4 | Page numbers "vii" (p6), "ix" (p7), "xi" (p9) tagged /P -> artifacts (headers/footers on pp. 4, 8, 10-12 already artifacted) | tag-review-dump.json | 6, 7, 9 | APPROVED -> Acrobat handoff H4 |
| 5 | Download-notice lines on pp. 1-3 tagged /P -> artifacts; resolved by reviewer standing policy (page furniture on every page; licensing text retained in handoff) | tag-review-dump.json; artifacted on pp. 4-12 | 1, 2, 3 | APPROVED -> Acrobat handoff H5 |
| 6 | Alt text for Figure p.1 (placeholder "image 1"): AI draft - human review required: "Book cover: Principles of Bioseparations Engineering, by Raja Ghosh, published by World Scientific, 2006." | title page text; cover scan | 1 | APPROVED as written; APPLIED in-PDF |
| 7 | Alt text for Figure p.2 (placeholder "image 2"): decorative blank-page scan; empty alt (screen readers skip it) | page text "This page is intentionally left blank" | 2 | APPROVED decorative; APPLIED in-PDF (empty) |
| 8 | Alt text for Figure p.3 (placeholder "image 3"): decorative title-page scan duplicating tagged text; empty alt | tagged text on p.3 conveys the same content | 3 | APPROVED decorative; APPLIED in-PDF (empty) |
| 9 | Reading order p.1: H1 first, then cover figure, then notice lines as artifacts | tag-review-dump.json element order vs layout | 1 | APPROVED -> Acrobat handoff H6 |

Applied-change verification on `working-approved.pdf` (SHA-256 `4977b1f797a72f9351130c8698a5a01e1faa62cca2d48e1fd3f87606638aed34`): structure tree intact (same tag census), 1,847 words preserved, veraPDF 2 rules / 8 checks failed - the pre-existing 6 non-embedded fonts plus 7.3-1 x2 (the approved empty decorative alts; the PDF/UA checker treats empty /Alt as missing alt). The decorative classification is accessibility-correct; the PDF/UA-clean expression (artifacting the two decorative figures in the Acrobat rebuild) is recorded as handoff item H7 and would clear 7.3-1.

Structural note (no action proposed): one of 109 TOC list items carries its number inside /LBody instead of a separate /Lbl - benign in a TOC, listed for completeness.

## Open Questions (Tier 3)

All three answered 2026-12-09: (1) resolved by reviewer standing policy under proposal 5 - access-notice band is page furniture (artifact) on every page, licensing text retained verbatim in the handoff; (2) cover scan meaningful, blank-page and title-page scans decorative; (3) title value confirmed as "Principles of Bioseparations Engineering". Full rationale in decisions.md.

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | 6 non-embedded font instances: Times-Roman, TimesNewRoman, Times-Bold (veraPDF 7.21.4.1 t1; the only remaining failure) | Acrobat preflight "embed fonts" or re-export from a modern source document; embedding by this toolchain is not supported |
| 2 | No bookmarks/outline for the contents pages (WCAG 2.4.5 context; optional at 12 pages) | Acrobat or regeneration path |
| 3 | TOC has no link annotations (nothing to fix; noted so nobody expects clickable contents) | Regeneration path if clickable TOC is wanted |
| 4 | PageMaker/Ghostscript 2012 origin; XMP/Info history is filename-like | Long-term: regenerate from an authored source (Word/InDesign) with accessibility export |

## Standards Mapping

- Title: WCAG 2.4.2, PDF/UA 7.1-9/7.2 - fixed.
- Language: WCAG 3.1.1, PDF/UA 7.2 t33/t34 - fixed (catalog /Lang en; page-content language rule passed after tagging + lang).
- Tagged claim / structure: PDF/UA 6.2 t1, 7.1 t3 - fixed via tagging engine.
- DisplayDocTitle: PDF/UA 7.1 t10 - fixed. PDF/UA identification: PDF/UA 5 t1 - fixed.
- Alt text: WCAG 1.1.1, PDF/UA 7.3, Matterhorn 14-16 - pending proposals 6-8.
- Heading semantics: WCAG 1.3.1 / 2.4.6 - pending proposals 1-3.
- Artifact treatment: PDF/UA 7.1, Matterhorn 13 - pending proposals 2, 4, 5 and Tier 3 q1.
- Fonts: PDF/UA 7.21.4.1 (Matterhorn 4) - handoff.

## Timing (wall-clock, PST)

| Segment | Window | Duration |
|---|---|---|
| analysis-to-manifest | 19:18:56 - 19:21:34 | 2 min 38 s |
| review-and-decisions | 19:21:34 - 19:23:26 (scripted pre-registered responses received at turn start 19:23:26) | 1 min 52 s |
| apply-and-verify | 19:19:30 - 19:21:15 (tagging -> snapshot verification incl. title re-sync) + 19:23:26 - 19:24:40 (approved Tier 2 application -> final verification) | 1 min 45 s + 1 min 14 s = 2 min 59 s total |

## Handoff

- Human review still required for: the Acrobat structural rebuild ([acrobat-handoff.md](acrobat-handoff.md), approved values H1-H7), font embedding, final review of the applied cover alt draft (AI draft - human review required), and screen-reader spot checks.
- Screen-reader spot checks: VoiceOver (macOS) or NVDA (Windows) on the cover, title page, preface, and one contents page; never certify from Preview.app.
- Live sources to re-verify before any compliance claim: see skill references/sources.md.
- Approve or edit proposals by number; I will apply approved items to the working copy and re-verify.
