# Review Manifest: 239302742.pdf

Run date: 2026-12-09 | Working copy: `working-copy.pdf` | Original preserved: `/Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/239302742.pdf`

Original SHA-256: `4cd0e5e5b8c8a2ed07bf839b7271222e7578153605a7e6fe40b4e0c43be9e2cb`
Tool-only snapshot saved before semantic review: `state-toolonly.pdf`

This run is not a UCSD-approved automated remediation and is not a compliance certification. It is aligned with the checks run. Human review is required before the document is considered accessible.

## Run Timing

| Segment | Start | End | Wall-clock |
|---|---:|---:|---:|
| Analysis to manifest | 2026-12-09 18:50:54 PST | 2026-12-09 18:54:37 PST | 3m 43s |
| Review and decisions | 2026-12-09 18:51:54 PST | 2026-12-09 18:56:30 PST | 4m 36s, including the user's scripted decision response |
| Apply and verify (tagging + Tier 1 metadata and conformance checks) | 2026-12-09 18:51:34 PST | 2026-12-09 18:52:10 PST | 36s |

## Summary

- Pages: 3. Healthy extracted-text layer: page 1 has 3,694 characters, page 2 has 7,807, and page 3 has 778.
- Original title: `Pyruvate leaves its mark on chromatin` (meaningful and consistent with the visible title).
- Original catalog language: `en-US` (correct for the document text; no page-level language override was found).
- Original tagged status: no `/StructTreeRoot` and no `/MarkInfo`.
- Source hints: Creator is `Springer`; page PieceInfo identifies InDesign. If a source file is available, exporting/tagging from that source is the most reliable remediation path, but this run continues on the PDF copy.
- Outline/bookmarks: one article bookmark, one nested `Acknowledgements`, and one `Fig. 1` bookmark.
- AcroForm is present, but it contains no fields, so no interactive-form remediation is required.
- Tool-only state (`state-toolonly.pdf`): veraPDF PDF/UA-1 reports 106 rules passed, 0 failed; 13,443 checks passed, 0 failed.
- qpdf reports success with one pre-existing warning: a name/number tree node has neither `/Names` nor `/Kids`. No accessibility action was taken on that warning.

Checks run: pypdf structure/profile inspection; full text extraction; pypdf link/annotation/form inspection; qpdf structural check; veraPDF PDF/UA-1 before and after; opendataloader 2.4.4 tagging; opendataloader semantic JSON extraction; custom tag-tree and marked-content review.

Checks not run: OCR was not needed because the born-digital text layer is healthy; PDF/A validation was not requested; visual screen-reader spot checks (NVDA/VoiceOver) remain human-only.

## Applied Changes (Tool-only / Tier 1)

| # | Change | Page | Old | New | Revert |
|---|---|---|---|---|---|
| 1 | Full structure-tree tagging run using opendataloader-pdf 2.4.4 | all | none | `/Document` with 48 `/P`, 21 `/Link`, 1 `/H1`, 2 `/H2`, 1 `/Figure`, 1 `/L`, 13 `/LI`, 13 `/Lbl`, and 13 `/LBody` elements | restore `working-copy.pdf` to the working copy |
| 2 | `/MarkInfo /Marked` | doc | absent | `true` | restore `working-copy.pdf` |
| 3 | `/ViewerPreferences /DisplayDocTitle` | doc | absent | `true` | restore `working-copy.pdf` or delete this catalog flag |
| 4 | XMP `pdfuaid:part` | doc | absent | `1` | restore `working-copy.pdf` |
| 5 | `/Tabs` on every page containing annotations | 1-3 | absent | `/S` | restore `working-copy.pdf` |

No change was made to `/Title` because the existing value is meaningful. No change was made to `/Lang` because `en-US` is already correct. Log files: `opendataloader-run.log`, `changelog-probe-tier1.json`, `state-toolonly-inspection.json`, `tagged-tier1.pdf`.

## Tag Review Results

### Passed by auto-tagging

- Heading hierarchy: the article title is `/H1`; `Acknowledgements` and `Competing interests` on page 3 are `/H2`. No skipped heading level.
- References list: page 2 is tagged as one `/L` with 13 `/LI`, `/Lbl`, and `/LBody` structures.
- Running headers, page numbers, and other page furniture are marked as `/Artifact` in the content streams rather than included as meaningful paragraphs.
- Repeated Nature Metabolism footer links are tagged as links; they remain accessible-name proposals below.
- Table semantics: no data tables were found.
- Forms: AcroForm has no fields.

### Issues requiring review or Acrobat repair

1. Page 1 reading order is incorrect in the tag tree: the continuation beginning `marks on histone lysine residues...` appears before the paragraph it continues, which begins `Histone post-translational modifications...`.
2. The principal page 1 pathway figure is vector content. It is not grouped under a `/Figure`; its labels and symbols are scattered among `/P` elements. The only auto-tagged `/Figure` is the small icon next to `Check for updates`, and it has placeholder alt text `image 1`.
3. The figure caption is tagged as two `/P` elements rather than a `/Caption` associated with the figure.
4. Eleven internal citation/figure links have `/Alt` set to the generic value `Annotation` rather than a useful name such as `Reference 3` or `Figure 1`.
5. Some external links use URLs as accessible names; the ORCID, CrossMark, and repeated journal-home links could be clearer.

## Proposals Awaiting Approval (Tier 2)

All drafts are AI drafts - human review required.

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Correct page 1 reading order to: header artifacts, category label `Post-translational modifications`, DOI link, `/H1` title, authors, `Check for updates`, abstract, paragraph beginning `Histone post-translational modifications...`, its continuation beginning `marks on histone lysine residues...`, paragraph beginning `Pyruvate is arguably...`, pathway figure, caption, footer. Continue page 2 paragraphs and references, then page 3 sections. | Page coordinates and content-flow evidence in `tag-tree-with-text.json` and `text-extraction.json` | 1-3 |
| 2 | Group the vector pathway diagram as a meaningful Figure and use this alt draft: `Figure 1: Pathway diagram showing how pyruvate from cytosolic glycolysis can be converted to pyruvyl-CoA by short-chain acyl-CoA ligases; HAT1 and p300 install lysine pyruvylation (Kpy) on histones, SIRT3 removes Kpy, and Kpy participates in the regulation of gene expression.` | Page 1 figure caption and surrounding article text | 1 |
| 3 | Treat the individual labels/symbols inside the vector pathway diagram as artifacts within the figure so screen readers read the approved figure alt text instead of the scattered labels. | The labels are visual components of one diagram, not standalone paragraphs | 1 |
| 4 | Replace the `image 1` alt on the small auto-tagged icon with either an empty decorative value or the grounded name `Check for updates icon`; user choice. | Adjacent page 1 text is `Check for updates` | 1 |
| 5 | Replace generic internal-link alt text with visible-text-based names: page 1 links `Reference 1`, `Reference 2`, `Reference 3`, `Reference 7`, `Reference 8`, `Reference 9`, `Reference 10`, and `Figure 1`; page 2 links `Reference 11`, `Reference 12`, and `Reference 13`. | Visible superscript text, link destinations in `annotations-forms.json`, and reference list on page 2 | 1-2 |
| 6 | Improve selected external-link accessible names: repeated Nature Metabolism links to `Nature Metabolism website`; CrossMark link to `Check for updates (CrossMark)`; ORCID links to `ORCID profile for Xin Li` and `ORCID profile for Xiang David Li`. | Adjacent author names and page furniture; destination URLs | 1-2 |
| 7 | Add a heading tag to page 2's visible section label `References`, proposed level `/H2`. | It is a visible section heading preceding the numbered reference list | 2 |
| 8 | Associate the two figure-caption paragraphs on page 1 as `/Caption` content under the approved `/Figure`, preserving the caption text. | Page 1 caption begins `Fig. 1 |` and directly describes the diagram | 1 |

Batch approval may be granted explicitly by naming the proposal numbers, but each item remains a user-approved semantic change.

## Decision Outcome (Recorded 2026-12-09)

The reviewer approved items 1, 2, 4, 5, 6, 7, and 8. Item 3 was declined: the pathway diagram's internal labels are figure content and must not be artifacted. The small `Check for updates` icon was separately approved as Springer layout furniture and should be artifacted.

Because these approved repairs require tag-tree rewrites that the current skill toolchain cannot safely apply in-PDF, they are recorded as the Acrobat handoff package in `acrobat-handoff.md` and `acrobat-handoff.json`. The approved pathway alt text remains labeled `AI draft - human review required`. No declined item is re-proposed.

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Should the small update icon be decorative or meaningful? | The adjacent text supplies its purpose; the choice determines whether it should be artifacted or named. |
| 2 | Should the repeated journal footer link be treated as functional page furniture or suppressed as decorative? | It is a repeated navigation affordance, but the document owner may prefer artifacting it. |
| 3 | Is grouping and artifacting the vector diagram acceptable, or should the diagram's internal labels remain readable text? | This is a document-purpose and user-experience decision. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | Reading-order correction and grouping of vector-figure content | Acrobat structure-tree repair, or regeneration from the InDesign source with the corrected tag order |
| 2 | Figure caption association and heading assignment for `References` | Acrobat structure-tree repair or source-document regeneration |
| 3 | Replacement of generic link alt values | Acrobat annotation or structure-tree editing after approval of the proposed names |
| 4 | Final verification that screen readers announce the figure and links as intended | NVDA (Windows) and VoiceOver (macOS) spot checks; do not certify from Preview.app |

## Standards Mapping

| Finding | WCAG | PDF/UA-1 | Matterhorn / result |
|---|---|---|---|
| No structure tree / tagged claim | 1.3.1, 4.1.2 | 6.2-1, 7.1-11 | Resolved by tagging |
| Missing DisplayDocTitle | 2.4.2 | 7.1-10 | Resolved |
| Missing PDF/UA identification | metadata | 5-1 | Resolved |
| Annotation pages lacking `/Tabs S` | 2.1.1 (keyboard order) | 7.18.3-1 | Resolved |
| Generic link accessible names | 2.4.4 | 7.18-1 | Awaiting approval/Acrobat |
| Figure alt text and grouping | 1.1.1 | 7.3, Matterhorn 14-16 | Awaiting approval/Acrobat |
| Reading order | 1.3.2 | 7.2 | Awaiting approval/Acrobat |
| Heading semantics | 1.3.1, 2.4.6 | 7.4 | `References` proposal pending; existing H1/H2 correct |
| Artifact treatment | non-interference | 7.1-3 | Headers/footers artifacted; figure-label decision pending |
| Document title and language | 2.4.2, 3.1.1 | 7.1, 7.2-34 | Already present and correct |

## Verification

Before: veraPDF PDF/UA-1 reported 9 failed rules and 660 failed checks. After the tagging and Tier 1 writes: 0 failed rules and 0 failed checks. The improvement is limited to the checks run; the semantic proposals above remain required for human-quality accessibility.

## Handoff

- Human review still required for: all Tier 2 proposals, especially figure semantics and reading order; final screen-reader checks.
- If you approve only the tool-only work, `state-toolonly.pdf` is the current safe deliverable. If you approve semantic changes, the expected path is Acrobat or source-document repair because this skill's toolchain cannot safely perform those tag-tree rewrites.
- Before any compliance statement, re-run the appropriate checker and human spot checks.
