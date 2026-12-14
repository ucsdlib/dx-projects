# Analysis Checklist

Run what is possible with available tools; report the rest as "not run." Map every finding to WCAG 2.1/2.2 success criteria and, where known, the PDF/UA clause and Matterhorn failure condition. Use these severity classes: **blocker** (prevents access), **required** (must fix for AA), **recommended** (exceeds AA), **needs-judgment** (semantic judgment required).

## Document-Level Checks

| Check | How | Finding examples |
|---|---|---|
| Title | Read `/Title` in document info; empty or filename-like is a finding (WCAG 2.4.2; Matterhorn 01) | Missing title; title equals filename |
| Language | Read `/Lang` in the catalog (WCAG 3.1.1; Matterhorn 01) | Missing; wrong; page-level overrides worth noting |
| Tagged status | `/MarkInfo` `/Marked` true and `/StructTreeRoot` present (PDF/UA 1; Matterhorn 01) | Untagged document; Marked true but no tree |
| Page tagging coverage | Per-page presence in the structure tree (Matterhorn 05-09) | Some pages untagged |
| Producer / creator | Info dictionary; hints at source app (Word, InDesign, LaTeX, Google Docs export) | Google-Docs-origin PDFs are never tagged: flag regeneration path |
| Encryption / permissions | Trailer; encrypted files restrict remediation | Ask user how to proceed |
| Form fields | AcroForm presence; per-field `/TU` tooltip, label association (analysis only) | Fields without tooltips; missing labels |
| Outline/bookmarks | PDF outline vs. heading structure (WCAG 2.4.5 context) | Missing outline for long documents |
| XMP metadata | `pdf:Keywords`, `dc:title`, `dc:format` consistency with Info dict | Mismatches worth flagging |

## Structure-Tree Checks (pypdf path; see tooling reference for code)

Walk `/StructTreeRoot` `/K` recursively. For each marked-content element record: tag type (`/S`, resolving through `/RoleMap`), page (via `/Pg`), alt text (`/Alt`), actual text (`/ActualText`), and language (`/Lang`).

- Heading hierarchy: sequence of `/H1`-`/H6` (or RoleMap equivalents). Findings: skipped levels, no `H1`, headings used for visual styling only. (WCAG 1.3.1, 2.4.6)
- Tables: `/Table` with `/TR` / `/TH` / `/TD`; check for `/THead` `/TBody` grouping and header-cell `/Scope` or `/Headers`. Findings: layout tables marked as data tables, missing header markup. (WCAG 1.3.1)
- Lists: `/L` `/LI` `/Lbl` `/LBody` structure. (WCAG 1.3.1)
- Figures: `/Figure` elements; every meaningful figure needs `/Alt` or adjacent grounded text; decorative figures should be artifacts, not empty-alt placeholders. If node count exceeds visually meaningful images, run the figure inventory and group fragments into visual units before proposing alternatives (WCAG 1.1.1; Matterhorn 14-16; see figures.md).
- Links: `/Link` annotations with meaningful children text. (WCAG 2.4.4)
- Artifacts: `/Artifact` marked content should not contain meaningful text. (Matterhorn)
- RoleMap: custom roles must map to standard types; unmapped custom roles are a finding. (PDF/UA)

## Text-Layer and Reading-Order Checks

- Extractable text per page: if a page yields no extractable text, it is image-only; classify the document as scanned and stop structure analysis until OCR runs.
- Proposed reading order: derive from content-stream element order combined with layout positions; present as a Markdown list with page references. Flag conflicts (e.g., multi-column layouts where content-stream order interleaves columns).
- Note: the visual order proposal is a Tier 2 artifact; the user confirms it.

## Conformance Validation (external tools)

- veraPDF CLI (preferred): `verapdf --flavour ua1 <file> --format json`. PDF/UA-1 and PDF/A validation. If not installed, report as "not run" with install link.
- Secondary checkers if installed (outloud, horn): cross-check Matterhorn-derived findings. Optional; never let a missing secondary tool block a run.

## Source-Document Awareness

Producer hints (e.g., Google Docs, Word) can indicate a regeneration path is available. Mention it once in the manifest (with the authoring-guideline pointer from the research library), then continue with analysis as requested.
