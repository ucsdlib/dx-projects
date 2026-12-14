# Review Manifest: 239302731.pdf

Run date: 2026-12-14 | Working copy: /tmp/239302731-run/239302731-final-working.pdf
Original preserved: /Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/239302731.pdf (untouched)

Checks run: structure inspection (pypdf), tag-tree walk with marked-content text extraction, figure inventory (111 nodes / 111 placements), veraPDF PDF/UA-1 (before/after), rendered-page evidence (Ghostscript 72/150 dpi), reading-order variant comparison (opendataloader default vs --reading-order off), link annotation + tag pairing by page and vertical position.
Checks not run: none of the available checks were skipped. Secondary checkers (outloud/horn) not installed - reported as not available, not required.

## Summary
- 30 pages, Springer/Nature Metabolism Letter, "Lysine pyruvylation couples glycolytic flux to epigenetic regulation".
- Source app: Springer (XMP CreatorTool). Title present, language en-US present. Not encrypted. Outline: 1 entry. AcroForm present with 0 fields.
- Started untagged. Tagged with opendataloader-pdf 2.4.4, `--reading-order off` (chosen over default after comparing both outputs against the rendered page 3: the default interleaved the two columns; `off` matched the printed left-column-then-right-column flow).
- veraPDF PDF/UA-1: baseline 96 rules passed / 10 failed; after tagging + Tier 1: 102 passed / 4 failed.

## Applied Changes
| # | Change | Where | Revert |
|---|---|---|---|
| 1 | Structure tree written (opendataloader 2.4.4, reading-order off) | whole doc | discard working copy |
| 2 | /MarkInfo /Marked = true (tree verified meaningful) | catalog | restore original |
| 3 | /ViewerPreferences /DisplayDocTitle = true | catalog | restore original |
| 4 | /Tabs = S on all 24 pages with annotations | pages 1-24 | restore original |
| 5 | /StructTreeRoot /RoleMap: /H8 -> /P | catalog | restore original |

Note: the PDF/UA-1 identification XMP property (pdfuaid) was NOT written. Every XMP-modification method tried (pikepdf open_metadata, namespace-correct raw insert, minimal package) caused veraPDF 1.30.4 to fail parsing the whole metadata stream (regressing the dc:title check). Leaving the untouched Springer XMP keeps 5 other checks passing. Recommend adding PDF/UA identification in Acrobat (File > Properties > Advanced > Reading Options is not it; use the PDF/UA schema entry) or with an XMP-aware writer.

## veraPDF status (final working copy)
- Passed 102, failed 4 (failedChecks 208).
- 7.21.7: fonts on pages 25-30 (and figure pages) lack ToUnicode CMaps; text is visually present but not extractable. Screen readers get little or nothing on the Nature Portfolio Reporting Summary (pages 25-30). NOT fixable in-PDF by this skill (font surgery = Class C / source path).
- 7.20.2: Form XObject content not incorporated into structure. This is why printed figure captions and the Reporting Summary text are invisible to the tag tree and to the tagging engine.
- 7.1.3: some content is neither marked as artifact nor tagged as real content.
- 5.1: pdfuaid missing (see note above).

## Figure inventory (111 /Figure nodes -> 12 visual units)
| Unit | Pages | Nodes | Tagged? | Caption source |
|---|---|---|---|---|
| p1 "Check for updates" icon | 1 | 1 | yes | visible badge text |
| Fig. 1 | 2 | 17 | yes | printed caption p2 |
| Fig. 2 | 4 | 51 | yes | printed caption p3 |
| Fig. 3 | 6 | 5 | yes | printed caption p5 (continues p6 render: panels j-l kinetics) |
| ED Fig. 1 | 14-15 | 2 (p14 only) | partial | printed caption p15 |
| ED Fig. 2 | 16-17 | 3 (p16 only) | partial | printed caption p17 |
| ED Fig. 3 | 18-19 | 1 (p18 only) | partial | printed caption p19 |
| ED Fig. 4 | 20 | 1 | yes | printed caption p20 |
| ED Fig. 5 | 21 | 1 | yes | printed caption p21 |
| ED Fig. 6 | 22-23 | 1 (p22 only) | partial | printed caption p23 |
| ED Fig. 7 | 24 | 27 | yes | printed caption p24 |
| Reporting Summary banner | 25 | 1 | yes | visible banner text |

Coverage gaps: Fig. 4 (p7) is vector-drawn and has NO figure tags at all. ED figure continuation images on p15, p17, p19, p23 are untagged (Form XObject content). These need Acrobat/source work.

## Proposals awaiting approval (Tier 2)
All alt-text drafts are AI drafts - needs your review. Grounded in printed captions and rendered pages.

| # | Proposal | Grounding | Nodes |
|---|---|---|---|
| 1 | Fig. 1 alt (below) | caption p2 + page render | p2 x17 |
| 2 | Fig. 2 alt | caption p3 + render | p4 x51 |
| 3 | Fig. 3 alt | caption p5 + render | p6 x5 |
| 4 | ED1 alt | caption p15 + render | p14 x2 |
| 5 | ED2 alt | caption p17 + render | p16 x3 |
| 6 | ED3 alt | caption p19 + render | p18 x1 |
| 7 | ED4 alt | caption p20 + render | p20 x1 |
| 8 | ED5 alt | caption p21 + render | p21 x1 |
| 9 | ED6 alt | caption p23 + render | p22 x1 |
| 10 | ED7 alt | caption p24 + render | p24 x27 |
| 11 | Retag 38 false headings (see list) | rendered pages | 38 elements |
| 12 | Link descriptions (see link table) | URIs + visible link text | 75 paired + URI-grouped |
| 13 | Keep current reading order (recommended) | verified vs p3 render | doc-level |

### Alt-text drafts (unit-level; applied to all nodes of the unit)
1. Fig. 1: "Figure 1. Comprehensive characterization of histone Kpy. Panel a: chemical illustration of lysine pyruvylation. Panel b: extracted ion chromatograms comparing endogenous H3K23py from MCF-7 cells, its synthetic standard, and their co-elution. Panel c: MS/MS spectra of the in vivo peptide, synthetic counterpart, and mixture. Panel d: table of Kpy sites identified on core histones from HEK293T and MCF-7 cells. Panel e: dot-blot specificity test of the pan-anti-Kpy antibody on a 13-mer peptide library bearing different lysine acylations. Panels f-j: western blots of histone Kpy in HEK293T and HepG2 cells treated with pyruvate, glucose, 2-deoxyglucose, and hypoxia, with quantifications."
2. Fig. 2: "Figure 2. SIRT3 removes histone Kpy both in vitro and in cells. Panel a: schematic of the writer-eraser paradigm for histone modifications. Panels b-c: western blots of global Kpy and histone Kac in HEK293T cells treated with the HDAC inhibitors NAM and NaBu. Panel d: in vitro assay of Kpy and Kac after incubation with recombinant SIRT1, SIRT2, or SIRT3. Panels e-g: western blots after DOX-inducible knockdown of SIRT1, SIRT2, or SIRT3 in HEK293T cells. Panels h-l: quantifications and rescue experiments with wild-type and catalytic-mutant sirtuins (as labeled). Panel m: molecular docking of the Kpy-modified H3 peptide into the SIRT3 pocket (PDB ID 4DGC; binding energy -9.8 kcal/mol). Panel n: enzyme-kinetics plots for H3K23ac and H3K23py with fitted Km, Vmax, and kcat values."
3. Fig. 3: "Figure 3. Identification of HAT1 and p300 as Kpy writers. Panel a: schematic of the screening strategy for Kpy-depositing enzymes. Panels b-d: western blots of Kpy, Kac, and Kla after DOX-inducible knockdown of p300 (b) and HAT1 (c) in HEK293T cells, and of HAT1 in HCT116 cells (d). Panel e: quantification of Kpy levels. Panels f-h: western blots after overexpression of Flag-tagged p300 (f) and HAT1 (g) in HEK293T cells and of HAT1 in HepG2 cells (h). Panel i: quantification of Kpy levels. Panel j: western blots of Kpy, Kac, and Kla in HEK293T and HepG2 cells. Panels k-l: enzyme kinetics of HAT1 (k) and p300 (l) on acetyl-CoA versus pyruvyl-CoA, with Km, Vmax, and kcat tables."
4. ED1: "Extended Data Figure 1, first page. MS/MS spectra of histone Kpy peptides in MCF-7 cells. Panels A-E: spectra of the endogenous heavy and synthetic light H3K23py peptide (A), representative spectra of H3K23py, H3K122py, and H4K31py sites (B), landscape of Kpy, Kac, and Kla on core histones (C), direct comparison of Kpy, Kla, and Kac abundance (D), and spectra showing cyclic and linear immonium ions of Kpy peptides (E)."
5. ED2: "Extended Data Figure 2, first page. Kpy is dynamically regulated by metabolic perturbations of pyruvate and glycolysis and is elevated in ESCC tumor tissues. Panel A: schematic of glycolytic pathway regulation and pyruvate-modulating agents. Panels B-L: western blots of Kpy and Kla in MCF-7 cells treated with pyruvate, glucose, and 2-DG (B-D); rotenone, oxamate, and DCA treatments of HEK293T and MCF-7 cells with pyruvate quantifications (E-J); EGF-stimulation time course with p-ERK1/2 control (K); and Kpy/Kla in ESCC tumor versus adjacent tissues (L)."
6. ED3: "Extended Data Figure 3, first page. SIRT3 removes histone Kpy in vitro and in cells. Panels A-P: western blots of Kpy, Kac, and Kla in HepG2 cells treated with NAM (A) and a NaBu time course (B); MS275 treatment of HEK293T cells (C); shRNA knockdown of SIRT1-3 (D-F); overexpression of sirtuins 1-3 (G-I); SIRT3 diminishing Kpy staining in HeLa cells (J); HDAC1-3 overexpression (K-M) and knockdown (N-P), with quantifications."
7. ED4: "Extended Data Figure 4. Reduction of HAT1 and p300 decreases global Kpy. Panel A: MS/MS spectra of endogenous and synthetic pyruvyl-CoA and their mixture. Panels B-J: western blots of Kpy, Kac, and Kla after shRNA knockdown of HAT1 (B), p300 (C), PCAF (D), GCN5 (E), Tip60 (F), MOF (G), KAT6A (H), KAT6B (I), and HBO1 (J), with Coomassie-stained total protein."
8. ED5: "Extended Data Figure 5. Systematic screening of candidate acetyltransferases for Kpy. Panels A-G: western blots of Kpy and Kac in HEK293T cells overexpressing Flag-tagged PCAF, GCN5, Tip60, MOF, KAT6A, KAT6B, and HBO1. Panels H-I: HAT1 (H) and p300 (I) catalyze histone Kac and Kpy. Panels J-K: immunofluorescence co-localization of HAT1 with Kpy in HeLa cells (J) and p300 with Kpy in U2OS cells (K)."
9. ED6: "Extended Data Figure 6, first page. RNA-seq analysis of 2-DG-treated HEK293T cells. Panel A: principal component analysis separating control (n=4) and 2-DG-treated (n=4) samples. Panel B: Reactome pathway enrichment of differentially expressed genes. Panels C-F: CUT&Tag tracks at FGFR4, EGR1, and CRABP2 loci (C), western blot validation of FGFR4 and EGR1 reduction (D), immunoblot of Kla, Kpy, and Kac after 2-DG (E), and CUT&Tag tracks at the RSPH4A locus after oxamate treatment (F)."
10. ED7: "Extended Data Figure 7. Graphical summary of Kpy regulation. In the cytoplasm, glucose feeds glycolysis to pyruvate, whose levels are influenced by glycolytic flux; pyruvate also enters the mitochondrion for the TCA cycle. The writers p300 and HAT1 add Kpy to histones and SIRT3 removes it as an eraser. Kpy-regulated gene expression controls targets including ESR1, ESRRA, and CRABP2."

### Heading retags (proposal 11)
All are false headings produced by the tag engine (panel letters, publication furniture, axis labels). Retag to /P; each verified against rendered pages:
- p1: DOI-link H1 -> P; "Received/Accepted/Published online" H2 -> P
- p2: 3 empty/control H1s (panel letters a-c region) -> P
- p4: 4 H1s (panel letters d-g region) -> P
- p6: 4 H1s (panel letters) -> P
- p7: 1 empty H1 -> P
- p12: "Supplementary information" H3 -> P
- p14: "y10y9..." H4 and "b2b3" H5 -> P
- p16: 12 H1s A-L -> P
- p18: H2s E, MNO -> P
- p20: H3 A -> P
- p21: H1s A, BCDE; H2 HI -> P
- p22: H1s A, B -> P
- p24: H2 Glycolysis -> P (diagram label)
Kept as real headings: title H1 (p1); "Materials" and 27 Methods sub-headings H2 (p8-11).

### Link descriptions (proposal 12)
Values by URI group (verified from each annotation's /A URI):
- 24 x http://www.nature.com/natmetab -> "Nature Metabolism journal home page (masthead)"
- 4 x article DOI -> "Article DOI: 10.1038/s42255-026-01556-2"
- 1 x ORCID -> "ORCID record for He Huang (corresponding author)"
- 1 x Crossmark -> "Check for publisher updates (Crossmark)"
- 1 x mailto:hhuang@simm.ac.cn -> "Email corresponding author hhuang@simm.ac.cn"
- 4 x GEO accessions -> "GEO accession GSE315215" / GSE315216 / GSE295067 / GSE295252
- 1 x iProX -> "iProX proteomics data repository"
- 2 x HADDOCK -> "HADDOCK 2.4 molecular docking web server"
Internal links (no URI), paired to visible text by page and vertical position (75 paired; 8 with >20pt offset flagged):
- superscript numbers -> "Go to reference N" (e.g., "Go to reference 10")
- paired numbers "1,2" -> "Go to references 1 and 2"
- lettered refs "1a", "2m", "1b,c" -> "View figure panel 1a" / "View figure panel 2m" / "View figure panels 1b and 1c" (note: the visible text alone cannot distinguish Fig. from Extended Data Fig.; "panel" is used deliberately)
- p1 author-area superscripts 1-5 -> "Author affiliation 1..5"
- 27 annotations could not be uniquely paired to a tag or are split rects of the same link: URI-based ones get their URI-group value; internal ones are listed for the Acrobat pass (full list in link-proposal-rows.json).

## Open questions (Tier 3)
| # | Question | Recommendation |
|---|---|---|
| 1 | p1 "Check for updates" icon (1 figure node): decorative badge or meaningful? | Treat as decoration; mark as artifact in Acrobat (in-PDF artifact marking is Class C) |
| 2 | p25 Reporting Summary masthead banner: decorative? | Same treatment |
| 3 | Figure-panel alt: unit-level text is written to every fragment node of a figure (tree cannot be restructured in-PDF). Acceptable? | If not, restructure in Acrobat/source |
| 4 | ORCID identity: confirmed from page render as He Huang's icon; confirm before delivery | Keep proposed value |

## Findings not fixable by this skill (Acrobat or source path)
1. Reporting Summary pages 25-30: text not extractable (missing ToUnicode). Screen readers read almost nothing there. Regenerate from source (Nature reporting summary) or repair fonts in Acrobat.
2. Printed figure captions and ED continuation text are in Form XObjects and outside the tag tree; captions are not reachable by screen readers.
3. Fig. 4 (p7) vector graphics completely untagged; needs figure structure + alt in Acrobat.
4. ED figure continuation images on p15, p17, p19, p23 untagged.
5. Unmarked content (7.1.3) and Form XObject incorporation (7.20.2).
6. Header/footer masthead links: consider artifact treatment in Acrobat.
7. pdfuaid XMP property (see note above).

## Standards mapping
- Missing alt text: WCAG 1.1.1; PDF/UA 7.5; Matterhorn 14-16
- False headings: WCAG 1.3.1, 2.4.6; PDF/UA 7.1.5
- Link names: WCAG 2.4.4; PDF/UA 7.18.5
- Reading order: WCAG 1.3.2; PDF/UA 7.2
- Non-extractable text (fonts): WCAG 1.3.1/4.1.2; PDF/UA 7.21.7
- Document title display: WCAG 2.4.2; PDF/UA 7.1.10 (fixed)

## Handoff
- File to open in Acrobat after approved writes are applied: (path will be provided with the delivery file)
- Still needs your review: items 1-13 above, plus Acrobat work listed under "not fixable".
- Screen-reader spot checks: NVDA (Windows) or VoiceOver (macOS). Never certify from Preview.app. Suggested: p1 title/date flow, p3 reading order, p8 Methods headings, p25-30 Reporting Summary (expected to fail until the font issue is fixed).
- Live sources: verify any compliance-claim dates against references/sources.md before making claims.

## Applied Changes (Tier 2, approved 2026-12-14)
| # | Change | Count | Status |
|---|---|---|---|
| 1 | Figure /Alt written at unit level to all fragment nodes (user approved figure-level application with structural caveat disclosed) | 111 nodes, 12 units | applied |
| 2 | False-heading retags to /P (panel letters, furniture, axis labels, diagram labels) | 38 elements | applied |
| 3 | Link /Contents: URI-based names + confident superscript/figure-ref values | 56 annotations | applied |
| 4 | Engine "Annotation" placeholders replaced with truthful generic names; reprints link named | 46 annotations | applied (generic values flagged for Acrobat refinement) |
| 5 | Decorative candidates (p1 icon, p25 banner): interim concise alt; artifact marking remains Acrobat work | 2 | partially applied |

Post-apply verification: veraPDF 102 passed / 4 failed (unchanged); page text identical to original on all 30 pages; 0 placeholder /Alt or /Contents values remain; H1 count now 1 (title), H2 28 (Methods), H8 mapped to /P via RoleMap.

Deliverable: /Users/d2worsham/Code/239302731-improved.pdf
