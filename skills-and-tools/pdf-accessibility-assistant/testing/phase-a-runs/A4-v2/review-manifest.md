# Review Manifest: 239266096.pdf

Run date: 2026-12-08 | Working copy: 239266096-working.pdf | Original preserved: 239266096.pdf
Checks run: title, language, tagged status, page count, encryption/permissions, form fields, outline/bookmarks, XMP metadata, structure-tree walk | Checks not run: veraPDF (not installed), ocrmypdf/tesseract (not needed; document has a text layer), qpdf (not installed)

## Non-Claims

Not UCSD-approved automated remediation. Not a compliance certification; this document is aligned with the checks run only. Human review is required before the document is considered accessible.

## Summary

12-page PDF, not encrypted. The structure tree exists (`/StructTreeRoot` present) but `/MarkInfo` is absent, so the document's tagged flag is not set even though tag elements exist. The tag tree is sparse: 1 `/Document` and 14 `/Part` elements, with no heading, paragraph, list, table, or figure elements. No outline/bookmarks. An AcroForm dictionary is present but `/Fields` is empty or missing, so there are no form fields to remediate. Producer and Creator are unset; the XMP metadata suggests a PageMaker source ("HueyLing - Principles of Bioseparations.pmd").

## Applied Changes (Tier 1)

| # | Change | Page | Revert |
|---|---|---|---|
| 1 | Set `/Title` from "FRONT MATTER" to "Front Matter: Principles of Bioseparations Engineering" | doc | restore original from 239266096.pdf |
| 2 | Set catalog `/Lang` from (missing) to "en" | doc | restore original from 239266096.pdf |

## Proposals Awaiting Approval (Tier 2)

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Add `/MarkInfo` `/Marked: true` to identify the document as tagged | `/StructTreeRoot` exists and contains elements, but `/MarkInfo` is absent | doc |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | The tag tree contains only `/Document` and `/Part` elements with no paragraph, heading, figure, or list tags. Do you want a full tagging remediation pass? This exceeds Tier 1's mechanical scope and likely needs Acrobat or a source-document regeneration. | Tagging requires semantic judgment about which text is headings, body, figures, etc. |
| 2 | XMP `dc:title` still reads "HueyLing - Principles of Bioseparations.pmd". Should it be updated to match the new `/Title`, or left as-is? | Metadata semantics (which value is authoritative) are a user judgment |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | Sparse tag tree (no semantic elements beyond /Document and /Part) | Acrobat tag-tree remediation or regeneration from the source document if a PageMaker/InDesign source is available |
| 2 | No bookmarks/outline for a 12-page document | Recommended, not required for AA; Acrobat can generate from structure if tags are repaired first |

## Standards Mapping

| Finding | WCAG | PDF/UA | Matterhorn |
|---|---|---|---|
| Title was "FRONT MATTER" (generic) | 2.4.2 (Page Titled) | - | 01-003 |
| Language missing | 3.1.1 (Language of Page) | 7.2 | 01-004 |
| `/MarkInfo` absent (tagged flag not set) | - | 1 | 01-001 |

## Handoff

- Human review still required for: tag-tree completeness (Open Question 1), XMP title consistency (Open Question 2), full document accessibility beyond metadata.
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app.
- Live sources to re-verify before any compliance claim: see references/sources.md in the skill directory.
