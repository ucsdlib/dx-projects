# Review Manifest: 239302731.pdf

Run date: 2026-12-11 | Working copy: `239302731-improved.pdf` | Original preserved: `/Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/239302731.pdf`

Checks run: structure inspection, page-text extraction, OCR on pages 25-30, two reading-order tag runs, tag-tree review, PDF/UA-1 validation before and after, page renders, text comparison, form-field inspection, outline inspection, XMP/title inspection, post-alt-text structure inspection and PDF/UA-1 validation
Checks not run: none

## Summary

- 30 pages; title and language were already present (`en-US`).
- Initially untagged; now tagged with a structure tree.
- Pages 25-30 are reporting-summary pages with little or no extractable text; OCR added a usable text layer.
- Creator metadata indicates a Springer source. If an accessible source document exists, regeneration remains the most reliable path.
- veraPDF PDF/UA-1: baseline 96 passed rules / 10 failed rules; improved file after alt text 103 passed rules / 3 failed rules.
- Remaining failures: one nonstandard structure type, one font without complete Unicode mapping, untagged real content, and Form XObject content not incorporated into structure.

## Applied Changes (Tier 1)

| # | Change | Page | Revert |
|---|---|---:|---|
| 1 | OCR pages 25-30 and use the OCR output as the tagging base | 25-30 | restore original from the preserved path |
| 2 | Structure tagging with reading order off, based on rendered page comparison | doc | restore original from the preserved path |
| 3 | Set the tagged claim to true | doc | restore original from the preserved path |
| 4 | Set `DisplayDocTitle` to true | doc | restore original from the preserved path |
| 5 | Set tab order to follow the structure tree on all pages | all | restore original from the preserved path |
| 6 | Add PDF/UA identification metadata (part 1, revision 2014) | doc | restore original from the preserved path |

## Applied Changes (Tier 2, user-approved)

| # | Change | Count | Revert |
|---|---|---:|---|
| 1 | Replaced generic citation-link names with “Go to reference” | 33 | restore the pre-approval working copy |
| 2 | Replaced Nature Metabolism masthead-link names with “Nature Metabolism website” | 24 | restore the pre-approval working copy |
| 3 | Replaced the ORCID link name with “ORCID record for Xiaohan Song” | 1 | restore the pre-approval working copy |
| 4 | Replaced page 2 figure placeholder “image 7” with the approved Figure 1e description | 1 | restore the pre-approval working copy |
| 5 | Retagged figure-panel and axis labels from heading roles to ordinary text | 36 | restore the pre-approval working copy |
| 6 | Replaced the remaining figure placeholder alt text with approved grounded descriptions | 110 | restore the pre-approval working copy |

## Figure Remediation Method

- Inventoried 111 `/Figure` structure nodes. One had already been approved; the remaining 110 placeholders were the target of this pass.
- Extracted marked-content IDs and image placement rectangles from the page content streams, including nested Form XObjects where the images were drawn.
- Saved the resulting geometry as `figure-rects.json` and rendered each page at 300 dpi.
- Cropped each marked-content rectangle to `crops/page-NN/fig-NN.png` and created per-page annotated overlays and contact sheets so each crop could be traced back to its structure-tree node.
- Extracted per-page text and paired it with the printed captions and visible panel labels to distinguish whole figures, panel fragments, loading controls, diagrams, and molecular models.
- Applied the approved text to the existing `/Figure` nodes with `pikepdf`, preserving the original PDF and leaving the tag tree intact.
- Verified the write by re-inspecting the structure tree, comparing page text before and after, and rerunning PDF/UA-1 validation.

## Figure Observations And Optimization Ideas

- Most page 2, page 6, and extended-data figure tags could be described directly from their captions, panel labels, or whole-figure context.
- Page 4 contained 51 tightly scoped figure fragments, and page 24 contained 27 nodes. The page 4 fragments often lacked complete visible labels, so many were described at the crop level rather than tied to a specific antibody or panel. These should receive a specificity review.
- The two whole-figure tags on page 24 both referred to the same graphical summary, so the same description was used for both nodes.
- Future runs should build a figure inventory first, then classify nodes into whole figures, repeated assay fragments, loading controls, diagrams, and molecular models before doing full visual inspection.
- Caption proximity and panel numbering should drive a first-pass panel assignment before contact-sheet review; that would reduce the need to inspect every small crop individually.
- Repeated assay types such as immunoblots, bar charts, docking models, and pathway diagrams can be described from reusable templates, then customized with panel-specific labels.
- Persisting the crop-to-node mapping and the alt-text map would make reruns recoverable without repeating the visual grounding pass.
- For fragmented figures, future manifest review could group related fragments by figure or assay family and present one representative crop per group, rather than exposing every small fragment as a separate proposal.

After these changes, veraPDF PDF/UA-1 reports 103 passed rules and 3 failed rules. The remaining failures are untagged real content, Form XObject content not incorporated into the structure tree, and one font with an incomplete Unicode map.

## Text Verification

Page text was unchanged on pages 1-24. Pages 25-30 gained extractable text from OCR:

| Page | Old extractable chars | New extractable chars |
|---:|---:|---:|
| 25 | 0 | 3,194 |
| 26 | 0 | 4,315 |
| 27 | 3 | 5,297 |
| 28 | 3 | 5,030 |
| 29 | 0 | 2,921 |
| 30 | 0 | 888 |

## Proposals Awaiting Approval (Tier 2)

None. The remaining 110 figure placeholder alt-text proposals were approved in the chat and applied.

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Is the `H12` element labeled "Lactate" on page 24 an axis label, figure label, or ordinary text? | Semantic role and decorative classification require the document owner's judgment. |
| 2 | Is there an accessible source document (InDesign, Word, HTML, or XML)? | Source availability affects whether regeneration is preferable to PDF remediation. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | One font has an incomplete Unicode map. | Acrobat handoff or source-document regeneration. |
| 2 | Form XObject content is not fully incorporated into the structure tree. | Acrobat handoff or source-document regeneration. |
| 3 | Some real content remains untagged. | Acrobat handoff or source-document regeneration. |

## Standards Mapping

- Title and window-title display: WCAG 2.4.2; PDF/UA 7.1.10.
- Language: WCAG 3.1.1; PDF/UA 7.1.
- Tagged status and structure tree: WCAG 1.3.1; PDF/UA 1, 5, 7.
- Page text and OCR: WCAG 1.4.5, 1.3.1.
- Reading order: WCAG 1.3.2.
- Link purpose: WCAG 2.4.4.
- Alt text: WCAG 1.1.1; PDF/UA 14.
- Headings: WCAG 1.3.1, 2.4.6.
- Tab order: WCAG 2.4.3.

## Handoff

- Still needs your review: screen-reader spot checks of alt text, specificity review of the page 4 and page 24 figure fragments, headings, link names, decorative/meaningful classification, and OCR quality on the reporting-summary pages.
- Screen-reader spot checks: NVDA (Windows) or VoiceOver (macOS); do not certify from Preview.app.
- Live sources to re-verify before any compliance claim: see `references/sources.md`.
