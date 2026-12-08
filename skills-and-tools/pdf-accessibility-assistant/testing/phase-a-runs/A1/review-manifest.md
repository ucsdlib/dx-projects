# Review Manifest: 239302731.pdf

Run date: 2026-12-08 | Working copy: working-copy.pdf | Original preserved: 239302731.pdf (untouched)

Checks run: pypdf document metadata, catalog /Lang, MarkInfo/Marked, StructTreeRoot presence, encryption status, page count, AcroForm, outline, XMP metadata, structure-tree walk (n/a: no tree), per-page text extraction, per-page XObject and content-stream operator analysis, caption extraction, reading-order spot check.

Checks not run: veraPDF PDF/UA-1 validation (not installed; https://verapdf.org), ocrmypdf + tesseract OCR (not installed; https://ocrmypdf.readthedocs.io), qpdf structural inspection (not installed; https://qpdf.sourceforge.io), fontTools font-encoding parsing (not installed; pypdf reported limited CFF Type1 encoding parsing), visual rendering of pages 25-30 (no PDF renderer available without installing software).

This skill is not UCSD-approved automated remediation and this review is not a compliance certification. Findings below are aligned with the checks run; human review is required before the document is considered accessible.

## Summary

- 30 pages; not encrypted; no AcroForm.
- Untagged: no `/StructTreeRoot` and no `/MarkInfo /Marked`. The document has no accessibility tag tree at all.
- Title: "Lysine pyruvylation couples glycolytic flux to epigenetic regulation" (present, meaningful; matches XMP dc:title).
- Language: catalog `/Lang` = `en-US` (present).
- Source app: Creator = "Springer", Producer empty. This is a publisher-typeset PDF; if a tagged source exists from the publisher or authoring system, regenerating from it is the highest-value remediation path.
- Outline: present but minimal (2 entries: article title, Methods).
- Text layer: pages 1-24 have extractable text (body pp. 1-13, Extended Data figure pages pp. 14-24 with captions and axis labels). Pages 25-30 have no usable text layer: megabytes of vector path operators with no text-showing operators (pages 27-28 contain only the real-text symbols α and β). Text on these pages appears converted to outlines.

## Applied Changes (Tier 1)

None. This was an analysis-only run; no changes were written. The working copy is byte-identical to the original.

## Proposals Awaiting Approval (Tier 2)

All alt-text drafts are labeled AI draft - human review required. They are grounded in the extracted captions only; panel-level detail needs your review. Note: none of these can be applied until the document has a tag tree (see Findings Not Fixable by This Skill).

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Alt text for Fig. 1: "Comprehensive characterization of histone Kpy: illustration of lysine pyruvylation; HPLC-MS/MS extracted ion chromatograms of a Kpy-containing histone peptide (H3K23py) isolated from MCF-7 cells; related validation panels." | Caption, p. 2 | 2 |
| 2 | Alt text for Fig. 2: "SIRT3 removes histone Kpy in vitro and in cells: schematic of writer/eraser regulation of histone modifications, plus global Kpy and histone-site analyses." | Caption, p. 3 | 3 |
| 3 | Alt text for Fig. 3: "Identification of HAT1 and p300 as Kpy writers: screening strategy for enzymatic catalysts of Kpy deposition and conditional knockdown results for p300 and HAT1." | Caption, p. 5 | 5 |
| 4 | Alt text for Fig. 4: "Genome-wide profiling of histone Kpy in HEK293T cells: chromosomal distribution of CUT&Tag peaks with promoter-proximal enrichment, plus functional characterization panels." | Caption, p. 7 | 7 |
| 5 | Alt text for Extended Data Fig. 1: "MS/MS spectra of histone Kpy peptides in MCF-7 cells: endogenous heavy and synthetic light H3K23py peptide spectra and representative spectra of additional Kpy sites." | Caption, p. 15 | 15 |
| 6 | Alt text for Extended Data Fig. 2: "Kpy is dynamically regulated by pyruvate and glycolysis perturbations and is elevated in ESCC tumor tissues: glycolytic pathway schematic and perturbation data." | Caption, p. 17 | 17 |
| 7 | Alt text for Extended Data Fig. 3: "SIRT3 removes histone Kpy in vitro and in cells (related to Fig. 2): NAM dose-response immunoblots of global Kpy and Kac in HepG2 cells." | Caption, p. 19 | 19 |
| 8 | Alt text for Extended Data Fig. 4: "Reduction of HAT1 and p300 decreases global Kpy: MS/MS spectra of pyruvyl-CoA from 293T cells versus synthetic standard, plus HAT1/p300 knockdown panels." | Caption, p. 20 | 20 |
| 9 | Alt text for Extended Data Fig. 5: "Systematic screening of candidate acetyltransferases for Kpy modification: Flag-tagged PCAF, GCN5, Tip60, MOF, KAT6A, KAT6B, and other candidates transfected into HEK293T cells." | Caption, p. 21 | 21 |
| 10 | Alt text for Extended Data Fig. 6: "RNA-seq analysis of 2-DG-treated HEK293 cells (related to Fig. 4): principal component analysis separating control and treated samples, plus pathway analysis." | Caption, p. 23 | 23 |
| 11 | Alt text for Extended Data Fig. 7: "Graphical summary of Kpy dynamic regulation and enzymatic control by SIRT3, HAT1, and p300." | Caption, p. 24 | 24 |
| 12 | Reading-order proposal, body pages (pp. 1-13): running header and footer marked as artifacts; then page 1: article title, authors, affiliations, abstract, main text; body pages: left column top-to-bottom, then right column, then any figure with caption preceding panels; p. 7: "Methods" heading and subsections; pp. 11-12: Reporting summary, Data availability, Code availability, References, Acknowledgements, Author contributions. | Extraction order is coherent for body text; headers/footers currently extract first | 1-13 |
| 13 | Reading-order proposal, Extended Data figure pages (pp. 14-24): running header/footer as artifacts; figure caption first; then panel labels in visual order (a, b, c, ...); axis labels attached to their panels. | Captions extract cleanly; panel/axis text order is currently jumbled (verified on p. 14) | 14-24 |
| 14 | Heading proposal: H1 = article title (p. 1); H2 = Methods (p. 7), Reporting summary, Data availability, Code availability (p. 11), References, Acknowledgements, Author contributions (p. 12). Nature Letter body sections are unlabeled in the text layer; confirm with the publisher version whether additional H2/H3 sections exist. | Extracted section lines; outline entries | 1-13 |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Pages 25-30 contain six full-page graphics with text converted to outlines. What are these pages (main figures? supplementary panels?), and are they essential to the article? | Visual inspection is needed; no PDF renderer is available without installing software, and semantic purpose is a user judgment. |
| 2 | Do you want to pursue OCR for pages 25-30 (ocrmypdf + tesseract, currently not installed)? OCR output would become a new analysis target. | Installing tools requires your explicit consent, and OCR quality on outlined scientific figures must be reviewed by a human. |
| 3 | Is a tagged source available (publisher accessible version, or the authoring/production source)? If yes, regeneration is preferred over remediating this PDF. | Source availability is user knowledge. |
| 4 | For pages 14-24, are any graphic elements decorative (backgrounds, dividers) versus meaningful? | Decorative vs. meaningful classification is a semantic judgment. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | No structure tree: the document is entirely untagged (blocker). Full tagging involves semantic decisions (headings, lists, tables, reading order, artifacts). | Acrobat Pro autotag followed by human correction, or regeneration from a tagged source. This skill cannot build a tag tree from scratch. |
| 2 | Pages 25-30: text converted to outlines; no text layer (blocker). | Obtain the figures as accessible source images/text, or run OCR (pending your approval of question 2), or regenerate the PDF from source. |
| 3 | Figures have no alt text and no tag tree to hold it. | Apply Tier 2 drafts (items 1-11) during Acrobat remediation after tagging; panel-level descriptions need human authoring. |

## Standards Mapping

| Finding | Severity | WCAG | PDF/UA | Matterhorn |
|---|---|---|---|---|
| Untagged document, no structure tree | blocker | 1.3.1, 1.3.2, 4.1.2 | clause 7 | 01-04 |
| No heading tags (title, Methods, back matter) | required | 1.3.1, 2.4.6 | clause 7 | 05-09 |
| Figures lack alt text (no tree, no /Alt) | required | 1.1.1 | clause 7, 14 | 14-16 |
| Reading order not established; header/footer extract first; figure-page text order jumbled | required | 1.3.2 | clause 7 | 09 |
| Pages 25-30: outlined text, no extractable text | blocker | 1.1.1, 1.4.5, 1.3.1 | clause 7 | 10, 14-16 |
| Outline has only 2 entries for a 30-page document | recommended | 2.4.5 (context) | clause 14 | - |
| Title present and meaningful; /Lang = en-US; XMP consistent | pass | 2.4.2, 3.1.1 | clause 4, 7 | 01 |

## Handoff

- Human review still required for: all Tier 2 proposals (items 1-14), Tier 3 questions 1-4, and the complete tag-tree remediation itself.
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app. Suggested checks: tab through p. 1 (title, authors, abstract order), navigate by heading to Methods, and read any Extended Data figure page to hear caption-vs-panel ordering.
- Live sources to re-verify before any compliance claim: see references/sources.md.
