# Acrobat Handoff Package: 239302742.pdf

Source for repair: `state-toolonly.pdf` (also copied as `final-improved.pdf`)
Run: C6 | Date: 2026-12-09

This package records only the approved semantic repairs that the skill's current toolchain cannot safely apply in-PDF. The tagging engine and Tier 1 metadata writes have already been applied to `state-toolonly.pdf`; do not restart from the original because that would undo the existing structure tree, `/MarkInfo /Marked`, `/ViewerPreferences /DisplayDocTitle`, PDF/UA identification, and `/Tabs S`.

All alt-text values below are the approved grounded AI drafts. Human review remains required before final publication, but the reviewer approved these exact values in this run.

## Repair Instructions

### 1. Page 1 reading order

Approved: correct the continuation-paragraph placement.

Use the following page 1 sequence:

1. Header/page furniture artifacts.
2. Category label `Post-translational modifications`.
3. DOI link `https://doi.org/10.1038/s42255-026-01561-5`.
4. `/H1`: `Pyruvate leaves its mark on chromatin`.
5. Authors: `Xin Li & Xiang David Li`.
6. `Check for updates`, with its small icon treated as layout furniture per item 4 below.
7. Abstract paragraph beginning `Lysine pyruvylation, a newly discovered histone modification...`.
8. Paragraph beginning `Histone post-translational modifications...`.
9. Its continuation paragraph beginning `marks on histone lysine residues...`.
10. Paragraph beginning `Pyruvate is arguably a central metabolic hub...`.
11. The pathway figure and its internal labels/content, per items 2 and 3.
12. Figure caption beginning `Fig. 1 | Kpy is a newly identified...`.
13. Footer/link artifacts.

### 2. Main pathway figure alt text

Approved exact value:

`Figure 1: Pathway diagram showing how pyruvate from cytosolic glycolysis can be converted to pyruvyl-CoA by short-chain acyl-CoA ligases; HAT1 and p300 install lysine pyruvylation (Kpy) on histones, SIRT3 removes Kpy, and Kpy participates in the regulation of gene expression.`

Label in the Acrobat/manifest record: `AI draft - human review required`.

### 3. Vector figure grouping and internal content

Approved: group the page 1 vector pathway diagram as a meaningful `/Figure`. Do **not** mark its labels, symbols, or pathway names as artifacts; the reviewer decided these are figure content. Keep them inside the figure structure so the figure is coherent and the approved alt text supplements rather than erases the pathway labels.

### 4. Small `Check for updates` icon

Approved: treat the icon-only `/Figure` near `Check for updates` on page 1 as Springer layout furniture and mark it as an artifact. Remove or suppress the auto-generated `/Alt` value `image 1` for that icon. The adjacent visible text `Check for updates` remains meaningful.

### 5. Internal link accessible names

Approved replacement names for the 11 links currently tagged with generic `/Alt` of `Annotation`:

| Page | Link annotation object | Current `/Alt` | Approved accessible name |
|---:|---:|---|---|
| 1 | 32 | `Annotation` | `Reference 1` |
| 1 | 33 | `Annotation` | `Reference 2` |
| 1 | 34 | `Annotation` | `Reference 3` |
| 1 | 35 | `Annotation` | `Reference 7` |
| 1 | 36 | `Annotation` | `Reference 8` |
| 1 | 37 | `Annotation` | `Reference 9` |
| 1 | 38 | `Annotation` | `Reference 10` |
| 1 | 39 | `Annotation` | `Figure 1` |
| 2 | 243 | `Annotation` | `Reference 11` |
| 2 | 244 | `Annotation` | `Reference 12` |
| 2 | 245 | `Annotation` | `Reference 13` |

These values are grounded in the visible superscript text and the destination entries in `link-accessible-names.json`.

### 6. Selected external link accessible names

Approved replacement names:

| Page | Link annotation object | Current `/Alt` | Approved accessible name |
|---:|---:|---|---|
| 1 | 30 | `http://www.nature.com/natmetab` | `Nature Metabolism website` |
| 1 | 40 | `http://crossmark.crossref.org/dialog/?doi=10.1038/s42255-026-01561-5&domain=pdf` | `Check for updates (CrossMark)` |
| 2 | 242 | `http://www.nature.com/natmetab` | `Nature Metabolism website` |
| 2 | 246 | `http://orcid.org/0000-0001-9698-1883` | `ORCID profile for Xin Li` |
| 2 | 247 | `http://orcid.org/0000-0002-2797-4134` | `ORCID profile for Xiang David Li` |
| 2 | 258 | `http://www.nature.com/natmetab` | `Nature Metabolism website` |

The repeated journal link on page 3 is annotation object 258. DOI and email links retain their existing URL/email accessible names.

### 7. `References` heading

Approved: tag the visible page 2 section label `References` as `/H2`.

### 8. Figure caption association

Approved: associate the page 1 caption paragraphs beginning `Fig. 1 | Kpy is a newly identified...` and `Pyruvate, the product of cytosolic glycolysis...` with the approved pathway `/Figure` as `/Caption` content. Preserve the existing visible caption text.

## Decision Summary

| Proposal | Decision |
|---|---|
| 1 Reading order | Approved |
| 2 Pathway figure alt text | Approved; AI draft - human review required |
| 3 Artifacting diagram labels | Declined; labels are approved as figure content |
| 4 Artifacting update icon | Approved |
| 5 Internal link names | Approved |
| 6 External link names | Approved |
| 7 `References` heading | Approved |
| 8 Caption association | Approved |

No other semantic proposals remain open from this run.
