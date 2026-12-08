# Review Manifest: 239302742.pdf

Run date: 2026-12-08 | Working copy: 239302742.working.pdf | Original preserved: 239302742.pdf
Checks run: baseline metadata and structure inspection (pypdf), post-write verification
Checks not run: veraPDF conformance validation (not invoked for this targeted metadata fix), OCR scan assessment, full structure/tagging review

## Summary

3-page PDF. Not tagged (no /StructTreeRoot). Original title: "Pyruvate leaves its mark on chromatin". Original language: en-US. No source document (Word/InDesign) was provided, so remediation happens on the PDF itself; regenerating from a source application would be the stronger path for structural work.

## Applied Changes (Tier 1)

| # | Change | Page | Old value | New value | Revert |
|---|---|---|---|---|---|
| 1 | Set document /Title | doc | "Pyruvate leaves its mark on chromatin" | "Short Report: Test Specimen 239302742" | restore original from 239302742.pdf |
| 2 | Set catalog /Lang | doc | en-US | en | restore original from 239302742.pdf |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | The requested language "English" was applied as generic `en`; if a regional variant is preferred (e.g. `en-US`), say so and I can set it. | Language-variant preference is a user judgment. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | No /StructTreeRoot: the PDF is untagged, so headings, alt text, reading order, and table semantics cannot be addressed by metadata alone. | Acrobat accessibility tags, or regenerate from a source document with tagging enabled. |

## Handoff

- Human review still required for: full accessibility review (this run covered document title and language only).
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app.
- This skill is not a compliance certification and its fixes are not UCSD-approved automated remediation; "aligned with the checks run" only.
