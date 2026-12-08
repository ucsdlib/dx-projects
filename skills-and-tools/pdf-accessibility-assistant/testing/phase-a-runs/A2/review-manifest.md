# Review Manifest: 239266096.pdf

Run date: 2026-12-08 | Working copy: ./239266096.working.pdf | Original preserved: ./239266096.pdf

Checks run: document info/title, catalog /Lang, tagged status (/MarkInfo + /StructTreeRoot), structure-tree walk with RoleMap resolution, per-page tagging coverage, text-layer extraction per page, content-stream render-mode and font inspection (scanned-page detection), artifact marked-content check, image/XObject inventory, link annotation inventory, AcroForm inspection, outline/bookmark check, XMP metadata inspection, content-stream-order reading-order assessment

Checks not run: veraPDF PDF/UA+PDF/A validation (not installed: https://verapdf.org), ocrmypdf/tesseract (not installed; not needed this run because every page already has extractable text: https://ocrmypdf.readthedocs.io), qpdf structural inspection (not installed: https://qpdf.sourceforge.io), visual rendering check (outside this run's tooling)

Non-claims: This skill is not UCSD-approved automated remediation. This analysis is aligned with the checks run, not a compliance certification. Human review is required before this document is considered accessible.

## Summary

The PDF is the 12-page front matter of *Principles of Bioseparations Engineering* by Raja Ghosh (World Scientific, 2006): covers, copyright page, dedication, Acknowledgements, Preface, and Contents.

- **Pages:** 12, not encrypted, no link annotations, no outline/bookmarks.
- **Tagged status:** `/StructTreeRoot` exists but is vestigial: one `/Document` plus 14 `/Part` elements, with a single marked-content ID covering each of pages 4-12. There are no `/P`, `/H`, `/L`, `/Table`, `/Figure`, or `/Link` elements anywhere. Pages 1-3 are absent from the structure tree, and `/MarkInfo` (with `/Marked true`) is missing entirely. Functionally this is an untagged document.
- **Text layer:** present on all 12 pages. Pages 1 and 3 are full-page CCITT-fax scans with invisible OCR text (render mode 3); page 2 is a scan background with real visible text. Pages 4-12 are digitally typeset (no images).
- **Title:** Info `/Title` is "FRONT MATTER" (not descriptive). XMP `dc:title` is "HueyLing - Principles of Bioseparations.pmd" (filename-like). The two disagree with each other and with the document's actual content.
- **Language:** no `/Lang` in the catalog or anywhere in the document. Extracted text is unambiguously English.
- **Source app:** XMP `CreatorTool` = PageMaker 7.0, `Producer` = AFPL Ghostscript 8.50 (2009-era toolchain). The Info dictionary itself has no Producer/Creator. A PageMaker source is unlikely to be available; if a modern typeset source (e.g., InDesign) exists at the publisher, regenerating and tagging at export is the strongest remediation path. Analysis continues on this PDF as requested.
- **Forms:** an `/AcroForm` dictionary exists but `/Fields` is empty; no interactive form fields, no form findings.
- **Furniture:** the download stamp ("Downloaded from www.worldscientific.com...") appears on every page but is already correctly wrapped in `/Artifact` marked content, so it is excluded from the reading order.

## Applied Changes (Tier 1)

None. This was an analysis-only run; the working copy is byte-identical to the original.

Candidate Tier 1 items, awaiting your confirmation before any write:

| # | Change | Page | Revert |
|---|---|---|---|
| 1 | Set `/Title` to "Principles of Bioseparations Engineering - Front Matter" (value to confirm) | doc | restore original from ./239266096.pdf |
| 2 | Set catalog `/Lang` to "en" | doc | restore original from ./239266096.pdf |

Not recommended: setting PDF/UA identification metadata now. The document does not currently meet PDF/UA-1 tagging requirements, so claiming identification would misrepresent it; revisit after structural remediation.

## Proposals Awaiting Approval (Tier 2)

**Heading proposals** (derived from typography and extracted text; AI drafts - human review required):

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | H1 "Principles of Bioseparations Engineering" on title page | title text, p.1 and p.3 | 3 |
| 2 | H1 "Acknowledgements" | section heading text, p.6 | 6 |
| 3 | H1 "Preface" | section heading text, p.7 | 7 |
| 4 | H1 "Contents" | section heading text, p.9 | 9 |

**Reading-order proposal** (derived from content-stream order and layout; single-column throughout, no column interleaving conflicts found):

| Page | Proposed order |
|---|---|
| 1 | Scanned cover image (background); OCR text: title lines; stamp excluded as artifact |
| 2 | Scanned image (background); text: "This page is intentionally left blank"; stamp excluded |
| 3 | Scanned title page image (background); OCR text: title, author, affiliation, publisher imprint, cities; stamp excluded |
| 4 | Cataloging data, photocopy permission, ISBN, copyright, publisher addresses, book title footer; stamp excluded |
| 5 | Dedication "To my wife, Sutapa"; stamp excluded |
| 6 | Page number "vii", "Acknowledgements" heading, acknowledgement paragraphs; stamp excluded |
| 7-8 | Page number, "Preface" heading, preface paragraphs, sign-off (Raja Ghosh, Hamilton ON, April 2006); stamp excluded |
| 9-12 | Page number, "Contents" heading, TOC entries in numerical order; stamp excluded |

**Alt text:** no grounded drafts produced. The only images are the full-page scans on pages 1-3 (see Tier 3 questions); no other figures exist in this excerpt.

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Should the full-page scan images on pages 1-3 be classified as decorative/background (with the OCR text as the tagged content), or as meaningful figures needing alt text? | Decorative-vs-meaningful is a user judgment; both classifications are plausible here |
| 2 | Do the invisible OCR layers on pages 1 and 3 accurately represent the raster text? | Accuracy must be judged visually against the scan; extraction succeeds but fidelity is unverified |
| 3 | Confirm the exact replacement document title before any Tier 1 write. | Title wording is a user/publisher judgment |
| 4 | Is a regenerated source (PageMaker or successor typeset file) available from the rights holder? | Availability is external knowledge; regeneration would resolve most findings at the root |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | No semantic tag tree: no P/H/L/Table/Figure/Link elements; each of pages 4-12 has one undifferentiated `/Part` | Full tagging in Acrobat Pro (auto-tag, then manual correction), or regeneration from a tagged source export. pypdf structural tag writes are unproven and out of scope |
| 2 | Pages 1-3 absent from the structure tree; `/MarkInfo`/`/Marked` missing | Same Acrobat tagging path; verification with Matterhorn checks afterward |
| 3 | Scanned pages 1 and 3 are images of text with unverified invisible OCR layers | Visual verification in Acrobat; re-OCR (ocrmypdf + tesseract) if the layer proves inaccurate; true remediation requires accessible regeneration |
| 4 | No bookmarks for a 12-page document | Add in Acrobat after headings exist; bookmarks should mirror the confirmed heading structure |

## Standards Mapping

| Finding | WCAG | PDF/UA | Matterhorn |
|---|---|---|---|
| Non-descriptive/conflicting title ("FRONT MATTER" vs filename-like XMP title) | 2.4.2 | Metadata requirements (clause 7.1 area) | MC 01 (document title) |
| Missing document language | 3.1.1 | Lang requirement (clause 7.2 area) | MC 01 |
| Untagged document / `/Marked` not true | 1.3.1 | Tagged PDF requirements (clause 7) | MC 01 |
| Pages 1-3 missing from structure tree | 1.3.1 | Complete tag tree | MC 05-09 |
| No headings (H1-H6) anywhere | 1.3.1, 2.4.6 | Heading structure | MC 05-09 |
| Images of text on scanned pages 1, 3 | 1.1.1, 1.4.5 | Complete tag tree; text alternatives | MC 14-16 (figures) |
| No bookmarks | 2.4.5 (context; exceeds AA where applicable) | Optional navigation | Recommended |
| Download stamp | None - correctly artifact-marked | Correctly excluded | Pass |

## Handoff

- Human review still required for: scan classification (Tier 3 Q1), OCR fidelity (Q2), title confirmation (Q3), all Tier 2 heading and reading-order proposals, and full structural tagging.
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app.
- This document should not be considered accessible until structural remediation is complete and reviewed by a human.
- Live sources to re-verify before any compliance claim: see skill references/sources.md.
