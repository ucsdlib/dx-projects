# Review Manifest: 239266096.pdf

Run date: 2026-12-08 | Working copy: 239266096_fixed.pdf (in this folder) | Original preserved: 239266096.pdf (untouched)

Checks run: document info/catalog (title, language, tagged status, MarkInfo, encryption, AcroForm, outline, XMP), structure-tree walk (/K recursion with RoleMap resolution), per-page text-layer extraction, per-page marked-content audit, image resource inventory, post-fix re-analysis

Checks not run: veraPDF PDF/UA validation (not installed; install from https://verapdf.org), qpdf structural inspection (not installed; https://qpdf.sourceforge.io), ocrmypdf/tesseract (not needed: every page already has a text layer)

## Summary

12-page PDF, unencrypted, all pages have extractable text. This is the front matter of *Principles of Bioseparations Engineering* by Raja Ghosh (World Scientific, 2006): title pages (pp. 1-3, full-page CCITT scan images with a text layer), copyright page (p. 4), dedication (p. 5), acknowledgements (p. 6), preface (pp. 7-8), contents (pp. 9-12). Source app per XMP: PageMaker 7.0, processed by AFPL Ghostscript 8.50 (2012). No form fields, no link annotations, no bookmarks.

Tagging status: a structure tree exists but is a shell — one `/Document` element over 14 generic `/Part` elements. Pages 1-3 are entirely untagged; pages 4-12 each wrap the whole page in a single `/Part` marked-content sequence. There are no paragraph, heading, list, table, or figure tags anywhere, and no artifacts are declared. The document is effectively untagged for accessibility purposes.

Source-document note: the source is PageMaker 7.0, so the normal regeneration path is not practical. Realistic remediation is Acrobat Pro (auto-tag, then manual tag repair) on a copy of this PDF, or re-export from any surviving source document.

## Applied Changes (Tier 1)

| # | Change | Page | Old value | New value | Revert |
|---|---|---|---|---|---|
| 1 | Set document title | doc | "FRONT MATTER" | "Principles of Bioseparations Engineering" | Restore original from 239266096.pdf, or repeat with any preferred title |
| 2 | Set document language | doc | (absent) | "en" | Restore original from 239266096.pdf |
| 3 | Set MarkInfo/Marked true | doc | MarkInfo absent (Marked false with a structure tree present) | Marked true | Restore original from 239266096.pdf |

Title grounding: the title page (p. 3) and the running footer on every page state "Principles of Bioseparations Engineering". If you prefer "Principles of Bioseparations Engineering — Front Matter" (this file is only the book's front matter), that is a one-line revert-and-reapply. Change 3 aligns the catalog with the fact that a tag tree exists; it does not improve the tag tree itself.

Verification after write: title, /Lang, and MarkInfo present in the catalog; structure tree unchanged (identical tag counts before and after); page count and per-page text unchanged; no regression detected.

## Proposals Awaiting Approval (Tier 2)

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Reading order: pages 1-12 in page order (cover title, blank page, title page, copyright, dedication, acknowledgements, preface pp. 7-8, contents pp. 9-12); within each page, content-stream order reads coherently. Confirm or edit. | Per-page text extraction reads in logical order | 1-12 |
| 2 | Alt text draft for the title-page scan (AI draft — human review required): "Title page: Principles of Bioseparations Engineering by Raja Ghosh, McMaster University, Canada. World Scientific: New Jersey, London, Singapore, Beijing, Shanghai, Hong Kong, Taipei, Chennai." | Title/author/publisher text visible on p. 3 | 3 |
| 3 | Alt text draft for the front-cover scan (AI draft — human review required): "Front cover: Principles of Bioseparations Engineering." Note the cover artwork (image courtesy of Millipore Corporation, per p. 4) still needs a human decorative/meaningful call. | Cover title text on p. 1; cover-art credit on p. 4 | 1 |
| 4 | Add bookmarks: Title Page (p. 3), Copyright (p. 4), Acknowledgements (p. 6), Preface (p. 7), Contents (p. 9). Recommend approving; pypdf writes outlines reliably. | Section names appear as headings in page text | 3, 4, 6, 7, 9 |
| 5 | Update XMP dc:title, which still says "HueyLing - Principles of Bioseparations.pmd" (source file name), to match the corrected /Title. | XMP metadata read during analysis | doc |

Proposals 2 and 3 cannot be applied by this run even if approved: they require structural tag edits (adding Figure elements), which pypdf has not proven it can do safely. They are drafts for the Acrobat handoff.

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Are the three full-page scan images (pp. 1-3) meaningful images needing Figure tags plus alt text, or duplicative/allowed-to-be-artifact since their text layers carry the same words? | Decorative vs. meaningful classification is a human judgment |
| 2 | Should the download stamp on every page ("Downloaded from www.worldscientific.com by UNIVERSITY OF CALIFORNIA @ SAN DIEGO...") be tagged as an artifact so screen readers skip it? | Artifact classification is a human/publisher-policy judgment |
| 3 | Do you want the corrected title with or without a "Front Matter" qualifier? | Naming judgment |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | Tag tree has no semantic tags: no headings, paragraphs, lists, or table markup (the contents pages, pp. 9-12, are list-like content that should be tagged as lists); pages 1-3 fully untagged; download stamp not marked as artifact | Acrobat Pro: auto-tag a copy, then repair the tree manually; or re-export from a source document with proper tagging |
| 2 | No heading structure exists to assess hierarchy (e.g., chapter names on the contents pages) | Same Acrobat handoff; heading assignment is a human-confirmed step |

## Standards Mapping

| Finding | WCAG | PDF/UA-1 | Matterhorn |
|---|---|---|---|
| Non-descriptive title | 2.4.2 Page Titled | — | 01 (title check) |
| Missing language | 3.1.1 Language of Page | 7.1 (Lang) | 01 (language check) |
| Marked false with structure tree present | — | 7.1 (MarkInfo/Marked) | 01 (tagged check) |
| Shell tag tree, untagged pages, no semantic tags, unmarked stamp | 1.3.1 Info and Relationships; 1.1.1 (figures, pp. 1-3); 2.4.4 (n/a, no links) | 7.1-7.2 (structure types, completeness, artifacts) | 05-09 (page coverage), 14-16 (figures), artifact checks |
| No bookmarks | 2.4.5 (AA advisory context) | — | — |

## Handoff

- Human review still required for: the tag-tree rebuild itself, decorative/meaningful calls for the three scanned pages, alt text confirmation (drafts above), download-stamp artifact decision, final title wording, bookmark approval.
- Screen-reader spot checks after remediation: NVDA (Windows) or VoiceOver (macOS) — never certify from Preview.app. Suggested checks: tab through the contents pages (pp. 9-12) and confirm they are read as lists with entries; confirm the download stamp is not announced on every page; confirm title pages read sensibly.
- Live sources to re-verify before any compliance claim: see references/sources.md in the skill folder.
- veraPDF was not run; if you install it (https://verapdf.org), re-running `verapdf --flavour ua1 239266096_fixed.pdf --format json` would give the formal PDF/UA-1 failure list and is the fastest way to scope the Acrobat repair.
