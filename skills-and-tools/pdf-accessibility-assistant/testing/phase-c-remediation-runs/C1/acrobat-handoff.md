# Acrobat Handoff Package - Run C1 (239302731.pdf)

Prepared: 2026-12-09 | Source for handoff: [working-approved.pdf](working-approved.pdf) | Pristine post-tagging snapshot: [state-toolonly.pdf](state-toolonly.pdf)

This package carries every approved item that could not be applied in-PDF by this toolchain, with approved values, plus the applied drafts that require final human review.

## 1. Tag rebuild: heading corrections (APPROVED values)

Perform in Acrobat's Tags panel (or via source regeneration). Current heading state: 66 tags (19 H1 / 16 H2 / 30 H3 / 1 H4).

### Remove (figure-content mis-tags and page furniture) - 40 tags

| Page | Tag | Content | Disposition |
|---|---|---|---|
| 1 | H1 | "nature metabolism" | Remove heading role; mark masthead as Artifact |
| 1 | H1 | DOI URL (https://doi.org/10.1038/s42255-026-01556-2) | Remove heading role; keep as Link content only |
| 2 | H2 x3 | glyph fragments in figure region | Remove (artifact or figure content) |
| 4 | H2 x4 | glyph fragments in figure region | Remove |
| 6 | H2 x4 | glyph fragments ("b", axis fragments) | Remove |
| 7 | H2 x1 | glyph fragment | Remove |
| 14 | H1 | "A" (panel letter) | Remove |
| 14 | H2 | "y10 y9 y8 y7 y6 y4" (ion labels) | Remove |
| 14 | H3 | "b2b3" (ion label) | Remove |
| 16 | H1 x12 | panel letters A-L | Remove |
| 18 | H2 x2 | "E", "M N O" (panel letters) | Remove |
| 20 | H3 | "A" (panel letter) | Remove |
| 21 | H1 x2 | "A", "B C D E" (panel letters) | Remove |
| 21 | H2 | "H I" (panel letters) | Remove |
| 24 | H1 x2 | "Lactate", "Glycolysis" (graphical-summary panel titles) | Remove |
| 12 | H4 | "The online version" | Review: likely body text; recommend removing heading role |

### Set as headings (real section titles visible in text) - 7 tags

| Page | Text | Proposed level |
|---|---|---|
| 7 | Methods | H2 |
| 11 | Data availability | H2 |
| 11 | Code availability | H2 |
| 12 | References | H2 |
| 12 | Acknowledgements | H2 |
| 12 | Author contributions | H2 |
| 12 | Competing interests | H2 |

Note: "Results" and "Discussion" do not appear as visible headings in the document text (Nature-family Letter format); nothing to set for them, per the approved instruction.

### Keep

- H1 (p1): article title "Lysine pyruvylation couples glycolytic flux to epigenetic regulation"
- H3 (p8-11): Methods subsections - Materials; Cell culture; Cell transfection; Construction of knockdown cell lines / and yeast cell culture and protein extraction (verify split); Immunofluorescence staining; Western blot analysis; Pyruvate quantification assay; Hypoxia treatment; CoA extraction and detection; Synthesis of pyruvyl-CoA / proteins (verify split); HAT activity assay; In vitro de-pyruvylation assay; SIRT3 activity assay; Luciferase reporter assay; Histone extraction; Protein extraction for proteomics; Chemical propionylation; HPLC-MS/MS analysis; Protein sequence database searching; CUT&Tag sequencing analyses; RNA-seq analyses; CUT&Tag-qPCR analysis; RT-qPCR analysis; Molecular docking; Statistical analysis; Reporting summary

## 2. Figure alt text - review and finish (109 applied drafts; 2 open)

- 109 figures now carry grounded drafts ("Figure N panel: <caption first sentence>"), each **AI draft - human review required**. Full old/new values: [changelog-approved-tier2.json](changelog-approved-tier2.json) and [applied-values.txt](applied-values.txt). Review wording; refine to panel level where desired (panel-to-image assignment was not automated).
- 2 figures remain with placeholder alt and need a decision: page 1 (logo/Crossmark region - likely Artifact) and page 25 (stray image - classify or describe).
- True captions, for grounding during review: Fig. 1 (p2), Fig. 2 (p3), Fig. 3 (p5), Fig. 4 (p7), ED Fig. 1 (p15), ED Fig. 2 (p17), ED Fig. 3 (p19), ED Fig. 4 (p20), ED Fig. 5 (p21), ED Fig. 6 (p23), ED Fig. 7 / Graphical summary (p24). Full caption strings: [true-captions.json](true-captions.json).

## 3. Links - review (63 applied drafts; 39 pending skim)

- 63 citation links renamed from "Annotation" to "Citation N" / "Citations N" drafts (**AI draft - human review required**), applied to both /Alt and annotation /Contents. Values: [applied-values.txt](applied-values.txt).
- 39 URL-text links (doi.org, orcid.org, nature.com, GEO accessions, mailto, crossmark, reprints, rascar, iprox) left as-is, pending reviewer skim.

## 4. Reading order - spot-check (APPROVED as presented)

Engine order approved. Spot-check in a screen reader: pages 2, 4, 16 (multi-panel figure pages).

## 5. Blank pages 26-30 - Tier 3 (standing policy: keep)

Content stays. Making these pages accessible requires source regeneration or Acrobat vector-text repair; removal is not approved.

## 6. Residual conformance item

- veraPDF PDF/UA-1: 1 failed check - one glyph in font XLRXDV+Harding-Regular3 (p7) cannot map to Unicode. Pre-existing in the original; fix via source regeneration or Acrobat font tools.
