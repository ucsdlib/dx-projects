# Review Manifest: 239302731.pdf

Run date: 2026-12-08 | Working copy: ./239302731_working.pdf | Original preserved: ./239302731.pdf (byte-identical working copy; no changes applied)

Checks run: document-level metadata via pypdf; tagged-status and structure-tree presence; per-page text extraction; per-page image inventory (including nested Form XObjects); link-annotation inventory; outline/bookmark review; figure caption extraction; manual visual inspection of extracted plate JPEGs

Checks not run: veraPDF PDF/UA-1 conformance validation (not installed; https://verapdf.org); qpdf structural inspection (not installed; https://qpdf.sourceforge.io); OCR tools ocrmypdf/tesseract (not installed; https://ocrmypdf.readthedocs.io - not needed for pages 1-24, which have a text layer); fontTools-assisted font encoding parse (not installed; pypdf reported reduced-precision parsing for the embedded CFF Type1 fonts, but text extraction succeeded)

## Non-Claims

This skill is not UCSD-approved automated remediation. This analysis is aligned with the checks run and is not a compliance certification. Human review is required before this document is considered accessible.

## Summary

30-page Nature Metabolism letter: "Lysine pyruvylation couples glycolytic flux to epigenetic regulation" (Xiaohan Song; DOI 10.1038/s42255-026-01556-2). 4 main figures (pages 2, 4, 6, 7) and 7 Extended Data figures (pages 14-24). Creator "Springer"; Producer empty. No encryption. Title present and meaningful. Language /Lang = en-US. Meaningful bookmarks for the document, Methods, and all 11 figures. Untagged: no /StructTreeRoot and no /MarkInfo, so every structural requirement of PDF/UA and WCAG 1.3.1 / 4.1.2 is unmet at the file level. Pages 1-24 have an extractable text layer; pages 25-30 are vector-only with no extractable text. AcroForm dictionary present but contains zero fields (no form findings). 102 link annotations, all URL or internal-destination links with no /Contents tooltips; without a tag tree, no link is exposed as a link to assistive technology.

## Applied Changes (Tier 1)

None. No run mode was confirmed, nothing mechanical required fixing (title and language are already correct), and no PDF/UA identification metadata was added because the document is untagged and setting such metadata would misrepresent it.

## Proposals Awaiting Approval (Tier 2)

All alt-text drafts below are AI drafts - human review required. Drafts are grounded in the figures' own captions, panel labels in the extracted text, and (where noted) direct visual inspection of the extracted plate image. This PDF has no structure tree, so drafts cannot be applied with pypdf; they are intended for use when a tagged copy is produced (see "Findings Not Fixable by This Skill").

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Fig. 1 alt text: "Multi-panel figure characterizing histone lysine pyruvylation (Kpy): the chemical illustration of lysine pyruvylation (a); HPLC-MS/MS co-elution chromatograms and MS/MS spectra identifying the H3K23py peptide from MCF-7 cells against a synthetic standard (b, c); Kpy sites mapped across core histones in HEK293T and MCF-7 cells (d); dot-blot specificity validation of the pan-anti-Kpy antibody against other lysine acylations (e); evolutionary conservation of Kpy across E. coli, yeast, RAW 264.7, HEK293T, MCF-7 and HepG2 cells (f); and immunoblots with intracellular pyruvate quantification showing Kpy and lactylation respond to pyruvate, glucose, 2-DG and hypoxia (g-j)." | Full caption on p.2 | 2 |
| 2 | Fig. 2 alt text: "Multi-panel figure showing SIRT3 as the principal Kpy 'eraser': a writer/eraser regulatory schematic (a); immunoblots of Kpy, Kac and Kla after HDAC inhibitor treatment (b, c); in vitro assays testing recombinant SIRT1, SIRT2 and SIRT3 against modified histones (d); DOX-inducible SIRT knockdowns in HEK293T cells (e-g); HA-tagged SIRT overexpression (i-k); and signal quantifications showing only SIRT3 knockdown significantly raises Kpy and only SIRT3 overexpression significantly lowers it (h, l)." | Full caption on p.3; plate on p.4 composed of 51 raster sub-images (blot panels) | 3-4 |
| 3 | Fig. 3 alt text: "Multi-panel figure identifying HAT1 and p300 as Kpy 'writers': a screening-strategy schematic (a); immunoblots of Kpy, Kac and Kla after DOX-inducible knockdown of p300 and HAT1 in HEK293T cells and of HAT1 in HCT116 cells (b-d); Flag-tagged p300 and HAT1 overexpression blots in HEK293T and HepG2 cells (f-h); quantifications with P values (e, i); and enzyme-kinetic tables showing both enzymes use pyruvyl-CoA and acetyl-CoA as substrates." | Full caption on p.5; plate on p.6 (5 raster sub-images; panels visually confirm writer-screening blots and kinetic tables) | 5-6 |
| 4 | Fig. 4 alt text: "Multi-panel figure profiling histone Kpy genome-wide in HEK293T cells: chromosomal distribution of CUT&Tag peaks showing promoter-proximal enrichment within 3 kb of TSSs (a); Kpy signal stratified by RNA-seq expression tertile (high/medium/low) across TSS-proximal regions (b); Reactome pathway analysis of candidate Kpy-regulated genes (c); RT-qPCR and CUT&Tag-qPCR validation of Kpy, Kac and Kla at FGFR4, EGR1 and CRABP2 promoters after 2-DG and oxamate treatment (d-g); and luciferase reporter assays of LGALS8, RSPH4A, ARMCX4 and SHISA4 promoters under oxamate (h)." | Full caption on p.7; plate on p.7 is vector art whose extracted labels (Promoter, -Log10(FDR), Normalized RPM, gene names) match the caption | 7 |
| 5 | Extended Data Fig. 1 alt text: "Mass-spectrometry validation of histone Kpy in MCF-7 cells: endogenous 'heavy' and synthetic 'light' H3K23py peptide spectra (a); representative MS/MS spectra of H3K23py, H3K122py and H4K31py (b); the landscape of Kpy, Kac and Kla across core histones H3, H4 and H2B (c); semi-quantitative comparison of the three modifications (d); and MS/MS spectra showing cyclic and linear immonium ions of Kpy-modified peptides (e)." | Full caption on p.15; plate on p.14 (2 raster spectra images; extracted b/y-ion labels match) | 14-15 |
| 6 | Extended Data Fig. 2 alt text: "Western blots and a glycolysis schematic showing histone Kpy tracks pyruvate availability: a schematic of glycolytic flux interventions - glucose to pyruvate, TCA cycle, and the action points of 2-DG, DCA, PDK, rotenone, oxamate and LDH (a); Kpy and Kla immunoblots with Coomassie loading controls in MCF-7 and HEK293T cells treated with pyruvate, glucose, 2-DG, rotenone, oxamate and DCA (b-j); an EGF stimulation time course with p-ERK validation (k); and elevated Kpy and Kla in ESCC tumor (T) versus adjacent normal (N) tissues from six patients (l)." | Full caption on p.17; plate on p.16 visually confirmed (schematic + blot grid) | 16-17 |
| 7 | Extended Data Fig. 3 alt text: "Immunoblots identifying SIRT3 as the Kpy demodifying enzyme: NAM dose-response and NaBu time course in HepG2 cells (a, b); MS275 treatment (c); shRNA knockdowns of SIRT1, SIRT2 and SIRT3 in HEK293T cells (d-f); HA-tagged sirtuin overexpression in HepG2 cells (g-i); SIRT3 immunofluorescence in HeLa cells (j); and HDAC1, HDAC2 and HDAC3 overexpression and DOX-inducible knockdown blots (k-p). SIRT3 loss increases Kpy; SIRT3 gain decreases it." | Full caption on p.19; plate on p.18 (1 large raster blot grid, visually consistent) | 18-19 |
| 8 | Extended Data Fig. 4 alt text: "Pyruvyl-CoA structure and paired immunoblots for nine acetyltransferase knockdowns in HEK293T cells - HAT1, p300, PCAF, GCN5, Tip60, MOF, KAT6A, KAT6B and HBO1 (b-j) - each with Kpy, Kac and Kla blots plus Coomassie blue loading controls; panel a shows MS/MS confirmation of endogenous pyruvyl-CoA against a synthetic standard and mixture. HAT1 and p300 knockdowns reduce global Kpy." | Full caption on p.20; plate on p.20 visually confirmed (chemical structure + paired shRNA blots) | 20 |
| 9 | Extended Data Fig. 5 alt text: "Overexpression blots for Flag-tagged PCAF, GCN5, Tip60, MOF, KAT6A, KAT6B and HBO1 in HEK293T cells (a-g); in vitro HAT1 and p300 reactions comparing acetyl-CoA and pyruvyl-CoA substrates (h, i); and immunofluorescence showing HAT1 co-localizes with Kpy in HeLa cells and p300 co-localizes with Kpy in U2OS cells (j, k)." | Full caption on p.21; plate on p.21 visually consistent | 21 |
| 10 | Extended Data Fig. 6 alt text: "RNA-seq and CUT&Tag evidence linking Kpy to transcription: PCA of control versus 2-DG-treated HEK293T samples (a); Reactome pathway enrichment of differentially expressed genes (b); CUT&Tag tracks showing Kpy occupancy at FGFR4, EGR1 and CRABP2 promoters (c); western blot validation of FGFR4 and EGR1 protein reduction (d); loss of Kpy, Kac and Kla after 2-DG treatment (e); and oxamate effects on Kpy, Kac and Kla enrichment at the RSPH4A promoter (f)." | Full caption on p.23; plate on p.22 visually consistent | 22-23 |
| 11 | Extended Data Fig. 7 alt text: "Diagram summarizing the Kpy regulatory axis: glycolysis converts glucose to pyruvate, whose flux influences Kpy deposition by the writers p300 and HAT1 at promoters of genes such as EGR1, FGFR4 and CRABP2 in the nucleus, with SIRT3 as the eraser; the chemical structure of lysine pyruvylation is shown alongside the pathway." | Full caption on p.24; plate on p.24 (large raster is a decorative dashed arc within a vector illustration) | 24 |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | What are pages 25-30? They contain no extractable text and no raster images (except the decorative "nature portfolio" logo on p.25); their content is flattened into pure vector paths with tiny beta/alpha labels on pages 27-28. This pattern is consistent with flattened back matter such as the Nature Portfolio reporting summary or uncropped blots, but the content must be confirmed by human review. | The pages have no text layer and no renderer is installed; semantic identification is a human judgment. |
| 2 | Is there an accessible source for regeneration (publisher HTML/EPUB, or author-supplied Word/LaTeX/InDesign)? Mentioned once per skill scope notes: for a Springer-published article, the accessible HTML version on nature.com and any author source files are far better remediation paths than fixing this PDF. | Requires user knowledge of available sources. |
| 3 | Should the "nature portfolio" logo (p.25) be marked decorative or given alt text? | Decorative-vs-meaningful classification is a user judgment. |
| 4 | Reading order for the figure-plate pages (2, 4, 6, 7, 14-24): extracted text interleaves panel labels and blot lanes, so a per-plate reading order must be proposed from the visual layout and confirmed by the user once a tagged copy exists. Body-text pages 1-13 extract in coherent order. | Visual layout judgment on untagged multi-panel plates. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | Entire document is untagged (no /StructTreeRoot, no /MarkInfo). This is the root blocker for headings, lists, tables, figures, link semantics, and reading order. pypdf cannot rebuild a tag tree. | Regenerate a tagged PDF from source (Word/InDesign/LaTeX with accessibility export), or remediate the tag tree in Adobe Acrobat Pro. pypdf structural tag writes are unproven in this toolchain. |
| 2 | Pages 25-30 have no extractable text (flattened vector content). | Identify content (Tier 3 question 1); if these pages must keep meaning, rebuild them from source; OCR will not recover vector-flattened text. |
| 3 | 102 links lack tagged link structure (WCAG 2.4.4; PDF/UA link requirements). | Resolved automatically when a properly tagged PDF is generated from source. |
| 4 | No alt text exists anywhere (11 meaningful figures, 0 alt entries). | Apply the Tier 2 drafts during regeneration/Acrobat tagging; each draft needs human review before use. |

## Standards Mapping

| Finding | WCAG | PDF/UA | Matterhorn |
|---|---|---|---|
| Untagged document / no structure tree | 1.3.1, 1.3.2, 4.1.2 | Clause 7 (structure), 6 (tags) | MC 01 |
| No alt text for 11 figures | 1.1.1 | Clause 14 (figures) | MC 14-16 |
| Pages 25-30 image-equivalent/vector-only, no text alternative | 1.1.1, 1.4.5 | Clause 5 (text), 7 | MC 05-09 (page-level coverage) |
| Links not tagged | 2.4.4 | Clause 7.18 / link annotation rules | MC (link checks) |
| Title present and meaningful (pass) | 2.4.2 | Clause 7.1 | MC 01 (pass) |
| Language en-US (pass) | 3.1.1 | Clause 7.2 | MC 01 (pass) |
| Bookmarks present and meaningful (pass) | 2.4.5 (context) | Clause 8.3 | - |
| No encryption, no form fields (pass) | - | - | - |

## Handoff

- Human review still required for: all 11 alt-text drafts (Tier 2), identification of pages 25-30 (Tier 3), decorative classification of the nature portfolio logo, reading-order confirmation on plate pages, and regeneration-source decision.
- Screen-reader spot checks: NVDA (Windows) and VoiceOver (macOS); never certify from Preview.app.
- Live sources to re-verify before any compliance claim: see references/sources.md. No compliance dates, deadlines, or policy positions were asserted in this run, so no live fetch was required.
- If you approve any Tier 1 work in a future run (there is currently nothing mechanical to apply) or provide a regenerated tagged copy, the alt-text drafts can be applied there.
