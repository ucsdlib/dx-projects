# Capability Probe: pypdf on a Tagged PDF/UA Specimen (2026-12-08)

Purpose: answer PRD open question 1 (apply-mechanism feasibility) for the Tier 1 path. Specimen: `research/artifacts/Matterhorn-Protocol-1-1.pdf` (reference-quality tagged PDF/UA). Environment: system Python 3.9.6, pypdf 6.19.0.

## Results

| Capability | Result | Notes |
|---|---|---|
| Read structure tree | WORKS | `/StructTreeRoot` `/K` recursion, `/RoleMap`-resolved tag types (`/Heading 1`, `/Heading 2`, `/Table`, `/THead`, `/TBody`, `/TH`, `/TD`, `/LI`, `/TOCI`, `/Span`...), `/Alt`, per-element types all traversable |
| Read document metadata, `/Lang`, `/MarkInfo` | WORKS | Full document-level profile available from pypdf alone |
| Write metadata + `/Lang` | WORKS | `add_metadata({'/Title': ...})`; catalog write requires `NameObject('/Lang')` key. Structure tree survives the write (verified by re-read) |
| In-place structural tag editing | NOT DEMONSTRATED | Insert/reorder of marked content untested; remains the known hard problem (PRD risk 1). Route to Tier 2/3 or Acrobat handoff until proven |

## API Notes

- pypdf `ArrayObject` does not support Python slicing; iterate with index loops.
- `/K` may resolve to `DictionaryObject` or `ArrayObject` depending on position; walker code must handle both.
- Direct catalog writes require pypdf generic wrappers (`NameObject`, `TextStringObject`).

## Environment Notes

- Not installed on this machine: veraPDF, ocrmypdf, tesseract, qpdf, pdftotext, mutool, ghostscript, pikepdf, pdfplumber, PyMuPDF. Confirms graceful degradation is a real path, not an edge case.
- pypdf 6.19.0 is present system-wide; pikepdf would need installation (MPL-2.0, safe import per licensing matrix).

## Conclusion for the Build

Tier 1 (metadata + language) is implementable now with pypdf. Analysis (full tag-tree inspection) is implementable now with pypdf. Structural tag writing needs the M2 evaluation pass (pikepdf, regeneration paths, or Acrobat handoff) before any structural auto-apply is promised.
