# Governed Batch Review Manifest

Run date: 2026-12-14 | Policy: **best-effort** | Mode: improve | Run ID: 20261214-171913

This batch is **assistant-improved and pending review**. It is not UCSD-approved automated
remediation, not a compliance certification, and not approved remediation. No files were sent.

## Checks Run

- Intake, checksums, item classification, and page-text profiling.
- pypdf structure inspection and figure inventory.
- opendataloader structure tagging with default and `off` reading-order variants.
- Tier 1 metadata and catalog writes through the skill scripts.
- Verified Class B string writes on reachable, verified elements.
- Direct visual inspection of rendered pages for grounded descriptions.
- Ghostscript page renders for the visually grounded decisions.
- PDF/UA-1 checks with veraPDF on every improved PDF.
- Source-to-improved page count and extracted-text comparison.

## Checks Not Run

- OCR on image-only or low-text pages; no OCR was performed in this unattended first pass.
- Full screen-reader testing with NVDA or VoiceOver.
- Interactive-form remediation, where applicable.
- Source-document regeneration from Word, InDesign, or the publisher system.

## Items

| Item | Readiness | Improved PDF | Main review needs |
|---|---|---|---|
| 239269195 | Light-check | [improved.pdf](items/239269195/improved.pdf) | Confirm the three direct figure descriptions and the diagnosis-panel description. |
| 239302742 | Moderate | [improved.pdf](items/239302742/improved.pdf) | Confirm the printed-caption fallback for Figure 1 and the selected two-column reading order. |
| 239266096 | Intensive review | [improved.pdf](items/239266096/improved.pdf) | Confirm provisional reading order; review cover/front-matter fallbacks. |
| 239302731 | Intensive review | [improved.pdf](items/239302731/improved.pdf) | Confirm provisional reading order, caption fallbacks, and pages 25-30 OCR/source path. |
| Shah-Z-120726 | Intensive review | [improved.pdf](items/Shah-Z-120726/improved.pdf) | Confirm provisional reading order and caption fallbacks for Figures 1 and 3. |
| bb77264071_1 | Intensive review | [improved.pdf](items/bb77264071_1/improved.pdf) | Confirm provisional reading order; OCR/source review pages 1, 2, 4, 7, 8, 14, 20-22, 28-30, 45, 46, 62-64. |
| bb1775915b_2.jpg | Blocked | none | Image-only PDF needs OCR or a source document. |

## Applied Changes Summary

- Structure tagging was applied to the previously untagged candidates: 239266096, 239302731,
  239302742, Shah-Z-120726, and bb77264071_1.
- Titles and languages were set where grounded: "Principles of Bioseparations Engineering"
  (`en-US`), "Obsessive–compulsive disorder" (`en-US`), "Lysine pyruvylation couples glycolytic
  flux to epigenetic regulation" (`en-US`), "Pyruvate leaves its mark on chromatin" (`en-US`),
  the full housing-article title (`en-US`), and "Himnos y canciones" (`es-ES`).
- Standard PDF/UA identification metadata and window-title display were set.
- Figure alternative text was applied to verified figure nodes. Printed captions or honest
  unavailable statements were used when a confident visual description was not available.
- XMP `dc:title` was added for Shah-Z-120726 and bb77264071_1.
- Tab order follows the structure tree on newly tagged pages with annotations.

## Remaining Findings and Standards Mapping

| Finding | Standards / clause | Recommended path |
|---|---|---|
| Provisional reading order on four completed candidates | WCAG 1.3.1 / 1.3.2; PDF/UA structure order | Intensive review in Acrobat or source regeneration. |
| Caption fallbacks on several figures | WCAG 1.1.1; PDF/UA Figure alternatives | Review and replace with concise, purpose-specific descriptions. |
| Pages without usable text in 239302731 and bb77264071_1 | WCAG 1.1.1 / 1.3.1; PDF/UA tagging requirements | OCR or source-document review before treating as fully usable. |
| Image-only bb1775915b_2.jpg | WCAG 1.1.1; PDF/UA tagging requirements | OCR or source-document review; do not tag the original image-only PDF. |
| 239269195 unmarked content and glyph-to-Unicode mapping failures | WCAG 1.3.1; PDF/UA 7.1 and 7.21.7 | Acrobat/source-document remediation. |
| 239302731 nonstandard structure roles and form-XObject tagging failures | PDF/UA 7.1 and 7.20 | Acrobat/source-document remediation. |
| 239266096 unembedded fonts | PDF/UA 7.21.4.1 | Obtain a PDF with embedded fonts or regenerate from source. |
| bb77264071_1 `.notdef` glyph references | PDF/UA 7.21.8 | Re-OCR cleanly from the source scan or regenerate. |

## Handoff

- Review queue: [review-queue.csv](review-queue.csv)
- Staff summary: [batch-summary.md](batch-summary.md)
- Per-item status notes: `items/<item-id>/accessibility-status-note.txt`
- Per-item logs and verification: `items/<item-id>/result.json`, `tier1-log.json`,
  `figure-inventory-final.json`, `class-b-log.json`, and the direct-write logs where present.
- veraPDF JSON: `verification/<item-id>-verapdf.json`
- Suggested review: open each `improved.pdf` in Acrobat, check headings/reading order and every
  figure description, then spot-check with VoiceOver on macOS or NVDA on Windows.
