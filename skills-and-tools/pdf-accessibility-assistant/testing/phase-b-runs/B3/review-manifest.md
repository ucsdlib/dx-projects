# Review Manifest: 239269195.pdf

Run date: 2026-12-08 | Mode: ANALYSIS-ONLY (no changes applied) | Original preserved: `/Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/239269195.pdf`
Checks run: skill structure-profile script (pypdf), full tag-tree walk (ad-hoc script in run dir), veraPDF 1.30.0 `--flavour ua1 --format json`, catalog/XMP/annotations inspection
Checks not run: secondary checkers (outloud, horn) not installed; visual reading-order overlay (not supported in this skill version); OCR (not needed: page 1 yields 4,073 extractable chars)

**Non-claims:** Not UCSD-approved automated remediation; not a compliance certification. Results are aligned with the checks run only. Human review is required before this document is considered accessible.

## Summary

1-page A3 landscape conference poster (420 x 297 mm), 533 KB. Producer iText 5.3.5 (AGPL), Creator Springer. Title "Obsessive-compulsive disorder" present in Info dict and XMP `dc:title`. Catalog `/Lang`: absent. `/MarkInfo /Marked` true; `/StructTreeRoot` present. The tag tree is real and RoleMap-valid (custom Springer roles map to P/Art/Sect), but covers only a small fraction of page content: 5 marked-content references (MCR) total; 16 of 23 `/P` elements and 6 of 8 `/Span` elements are empty shells; 1 of 4 `/Figure` elements has no content. AcroForm dictionary present with 0 fields. No annotations, no outline entries, not encrypted.

veraPDF PDF/UA-1: **not compliant**. 99 rules passed, 7 failed; 1,607 checks passed, 3,274 failed.

## Applied Changes (Tier 1)

None - analysis-only run. The original PDF was not modified.

## Findings and Tier Classification

| # | Finding | Severity | Tier | Standards |
|---|---------|----------|------|-----------|
| 1 | Partial tagging coverage: veraPDF clause 7.1-3 reports 3,004 content items neither marked as Artifact nor tagged as real content. The tag tree contains only 5 MCRs for the whole page, so most of the content stream is untagged. | blocker | Tier 3 (structural rebuild beyond pypdf's proven write capabilities) | WCAG 1.3.1; PDF/UA-1 7.1-3; Matterhorn content-tagging family (MC 05-09) |
| 2 | All 4 `/Figure` elements lack `/Alt` and `/ActualText` (veraPDF 7.3-1, 4 failed checks). | blocker | Tier 2 (drafts require visual grounding + approval) | WCAG 1.1.1; PDF/UA-1 7.3-1; Matterhorn MC 14-16 |
| 3 | No `/H1`-`/H6` anywhere in the tree. The poster title exists as custom role `/_Poster_title` mapped to `/P`, not a heading. | required | Tier 2 (heading proposal from typography, user confirms) | WCAG 1.3.1, 2.4.6; PDF/UA-1 structure requirements |
| 4 | Document language absent: catalog `/Lang` null; XMP `dc:language` undetermined (veraPDF 7.2-33: 2 checks; 7.2-34: 220 text items). | required | Tier 1 (set `/Lang`, value "en" to be confirmed) | WCAG 3.1.1; PDF/UA-1 7.2-33, 7.2-34 |
| 5 | `/ViewerPreferences /DisplayDocTitle` missing (ViewerPreferences exists with only `/Direction /L2R`; veraPDF 7.1-10). | required | Tier 1 (mechanical catalog write) | PDF/UA-1 7.1-10; WCAG 2.4.2 (title available to user agent) |
| 6 | PDF/UA Identification extension schema absent from XMP (veraPDF 5-1). | required | Tier 1 (apply only as part of full remediation; standalone application would misstate conformance) | PDF/UA-1 5-1 |
| 7 | Font glyph-to-Unicode mapping gaps: 42 glyphs cannot be mapped (veraPDF 7.21.7-1). | required | Not fixable by this skill (font-level repair) | WCAG 1.3.1, 4.1.1; PDF/UA-1 7.21.7 |
| 8 | Empty shell tags: 16/23 `/P`, 6/8 `/Span`, 1/4 `/Figure` carry no marked content. Component of finding 1; listed separately because the tree is structurally present but sparsely populated. | blocker | Tier 3 (structural repair) | WCAG 1.3.1; PDF/UA-1 7.1-3 |
| 9 | Tagged claim (`/Marked` true) is defensible under the skill's Tier 1 predicate: meaningful element types (P, Figure) exist below `/Document` and some carry real content. Caveat: coverage is minimal (finding 1), so the flag should not be read as full-page tagging. | info | No change needed (flag already true) | PDF/UA-1 7.1-3 context |

## Proposals Awaiting Approval (Tier 2)

None generated in analysis-only mode. On approval, candidates are: alt-text drafts for the 4 figures (each labeled "AI draft - human review required", grounded via extracted-image inspection), a heading proposal (poster title as H1, section roles), and a reading-order proposal as a Markdown list with page references.

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|----------|----------------------------|
| 1 | Which of the 4 figures are meaningful vs. decorative? Decorative figures should be artifacts, not empty-alt placeholders. | Semantic judgment about visual intent |
| 2 | Is the intended reading order the tag-tree order, or does the A3 poster layout imply a different order? | Visual layout judgment on a poster format |
| 3 | Confirm document language "en" before any Tier 1 language write. | User judgment; guess could mislabel content |
| 4 | Is the source document available (Springer/iText pipeline)? Structural fixes (findings 1, 7, 8) most likely need source regeneration rather than in-place tag surgery. | Depends on user's access to source assets |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---------|------------------|
| 1 | 42 glyphs without Unicode mapping (7.21.7) | Acrobat preflight font repair, or source regeneration |
| 2 | 3,004 content items untagged; 23 empty-shell paragraphs in tree | Structural tag rebuild is unproven in pypdf; Acrobat or source regeneration (Tier 3) |

## Standards Mapping

See the Findings table; each row maps the finding to its WCAG success criterion, PDF/UA-1 clause, and Matterhorn failure-condition family where known.

## Consistency Cross-Check: veraPDF vs. Tag Tree

| veraPDF result | Tag-tree observation | Verdict |
|----------------|----------------------|---------|
| 7.3-1: 4 figures lack alt/replacement text | Exactly 4 `/Figure` elements, all without `/Alt` or `/ActualText` | **Consistent** (1:1 match) |
| 7.1-3: 3,004 content items neither artifact nor tagged | Tree contains only 5 MCRs; 16/23 P and 6/8 Span are empty shells | **Consistent and complementary**: pypdf shows the tree skeleton is meaningful but sparse; veraPDF quantifies the same coverage gap from the content-stream side |
| 7.2-33/34: language undetermined for metadata and 220 text items | Catalog `/Lang` null; no element-level `/Lang` in the tree | **Consistent** |
| 5-1: PDF/UA identification schema missing | XMP contains no `pdfuaid` | **Consistent** |
| 7.1-10: DisplayDocTitle not true | Catalog `/ViewerPreferences` present but lacks `/DisplayDocTitle` | **Consistent** |
| 7.21.7: 42 glyphs unmapped | pypdf extraction still yields 4,073 chars; unmapped glyphs degrade text fidelity for assistive tech | **Complementary** (pypdf alone would not surface this) |

**Overall verdict: CONSISTENT.** No disagreement between the two lenses was found. The one nuance to surface: the skill's `structure_meaningful: true` predicate reflects the presence of meaningful element types below `/Document`, not full content coverage. veraPDF's 3,004 untagged-content failures quantify exactly the gap that the pypdf walk reveals (only 5 marked-content references in the entire tree). Both tools point to the same diagnosis: a real but sparsely populated tag tree.

## Handoff

- Human review still required for: figure semantics (finding 2), heading structure (finding 3), reading order, language confirmation, decorative-vs-meaningful classification (Tier 3 question 1).
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app.
- Live sources to re-verify before any compliance claim: see `references/sources.md`.

