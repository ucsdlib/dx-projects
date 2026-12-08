# Review Manifest: 239266096.pdf

Run date: 2026-12-08 | Working copy: `improved.pdf` (sha256 `afc8e095...e2cf2d`) | Original preserved: `testing/example-pdfs/239266096.pdf` (sha256 `61cddfba...d001554`, untouched)

**Non-claims:** This is not UCSD-approved automated remediation, and this run is not a compliance certification. Results are "aligned with the checks run" only; human review is required before the document is considered accessible.

Checks run: pypdf structure-tree walk, per-page text extraction, image/annotation/AcroForm survey, XMP and Info-dict inspection, veraPDF 1.30.4 PDF/UA-1 (baseline and improved).
Checks not run: screen-reader spot checks (NVDA/VoiceOver — human task); secondary Matterhorn checkers (outloud/horn not installed).

## Summary

- 12-page PDF: front matter of *Principles of Bioseparations Engineering*, Raja Ghosh, World Scientific, 2006 (title grounded on pages 1 and 3).
- Source app: XMP `xap:CreatorTool` = "PageMaker 7.0"; original XMP producer was "AFPL Ghostscript 8.50". Info-dict Producer/Creator were unset at baseline.
- Tagged status: `/StructTreeRoot` present but a shell - 1 `/Document` + 14 bare `/Part` elements, no semantic elements (no headings, paragraphs, lists, tables, figures). Pages 1-3 are absent from the tree. `/MarkInfo` absent.
- Pages 1-3 are full-page image scans (1700x2670 px) with an extractable text layer over them. All 12 pages have extractable text, so this is not a scanned document needing OCR.
- AcroForm dictionary present but contains zero fields; no form findings. No link annotations; no bookmarks/outline. Language: English (grounded from text).
- veraPDF PDF/UA-1, baseline: 99 rules passed, **7 failed rules, 465 failed checks**. After Tier 1: 103 rules passed, **3 failed rules, 72 failed checks**.

## Applied Changes (Tier 1)

Cumulative change log (old -> new; full machine-readable logs in `changelog-tier1-metadata.json` and `changelog-tier1-extra.json`):

| # | Change | Where | Old | New | Revert |
|---|---|---|---|---|---|
| 1 | Document title | Info `/Title` | "FRONT MATTER" | "Principles of Bioseparations Engineering" | restore original, re-run `apply_tier1.py` without `--title` |
| 2 | Document language | Catalog `/Lang` | absent | `en` | restore original, re-run `apply_tier1.py` without `--lang` |
| 3 | Show document title in window title | Catalog `/ViewerPreferences /DisplayDocTitle` | absent | `true` | restore original; flag set by `apply_b6_tier1_extra.py` |
| 4 | XMP title (language-qualified `x-default`) | XMP `dc:title` | "HueyLing - Principles of Bioseparations.pmd" | "Principles of Bioseparations Engineering" | restore original |
| 5 | Producer | XMP `pdf:Producer` + Info `/Producer` | "AFPL Ghostscript 8.50" / unset | "pikepdf 10.18.4" / synced | restore original |
| 6 | Creator | Info `/Creator` | unset | "PageMaker 7.0" (synced from existing XMP `xap:CreatorTool`) | restore original |
| 7 | PDF/UA-1 identification | XMP `pdfuaid:part` | absent | `1` | restore original |

Note on #7: the `pdfuaid` identifier declares the file's target standard (PDF/UA-1). It is a required UA metadata field and fixed 1 veraPDF rule, but it does not make the file conformant - 3 rules still fail until the tag tree is rebuilt and fonts are embedded.

**Deliberately not applied:** `/MarkInfo /Marked true`. The tag tree is a shell (bare `/Part` containers, nothing meaningful below `/Document`). Setting the tagged flag now would point screen readers at structure that cannot help them, so the tooling refused it. See Tier 3 question 1 for the override option.

## veraPDF Delta (baseline -> improved)

| Clause | Test | Finding | Baseline | Improved |
|---|---|---|---|---|
| 7.2 | 34 | Natural language for text in page content | 390 failed | **0 (resolved by `/Lang`)** |
| 7.1 | 3 | Content marked as Artifact or tagged | 65 failed | 65 failed (tag tree) |
| 6.2 | 1 | MarkInfo/Marked true | 1 failed | 1 failed (blocked by empty tree) |
| 7.21.4.1 | 1 | Fonts embedded | 6 failed | 6 failed |
| 5 | 1 | PDF/UA identification schema | 1 failed | **0 (resolved)** |
| 7.1 | 10 | DisplayDocTitle true | 1 failed | **0 (resolved)** |
| 7.2 | 33 | Natural language for document metadata | 1 failed | **0 (resolved)** |

Net: 4 rules resolved, 0 regressed, 3 remaining (all unfixable by mechanical metadata edits).

## Proposals Awaiting Approval (Tier 2)

Each row is "AI draft - human review required." Nothing below has been applied.

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Alt text for the full-page front-cover image: "Front cover of the book Principles of Bioseparations Engineering, showing the book title and publisher branding." | title text on p.1 | 1 |
| 2 | Alt text for the full-page title-page image: "Title page showing the book title, author Raja Ghosh, McMaster University, and the World Scientific publisher logo." | title/author/publisher text on p.3 | 3 |
| 3 | Confirm proposed reading order (below). Extractable content-stream order matches the visual, single-column order on every page; no multi-column conflicts found. Footer band reads last on each page. | per-page extraction | 1-12 |
| 4 | Heading proposals: `H1` "Acknowledgements" (p.6), `H1` "Preface" (p.7), `H1` "Contents" (p.9). Recommend the dedication on p.5 ("To my wife, Sutapa") stays plain text, not a heading. | typography and layout | 6, 7, 9 |

**Proposed reading order (item 3), as Markdown list:**

1. p.1: book title lines; then footer band ("Downloaded from www.worldscientific.com...")
2. p.2: (page intentionally blank); then footer band
3. p.3: book title, author/affiliation, publisher logo and cities; then footer band
4. p.4: British Library cataloguing data, cover image credit, photocopying note, ISBN, copyright, publisher addresses; then footer band
5. p.5: dedication ("To my wife, Sutapa"); then footer band
6. p.6: running head "vii"; H1 Acknowledgements; acknowledgement paragraphs; footer band
7. p.7: running head "ix"; H1 Preface; preface paragraphs; footer band
8. p.8: running head "x" + book title; preface continuation; footer band
9. p.9: running head "xi"; H1 Contents; TOC entries (Preface, ch. 1-2); footer band
10. p.10: running head + book title; TOC entries (ch. 3-5); footer band
11. p.11: running head "Contents xiii"; TOC entries (6.4-ch. 10.2); footer band
12. p.12: running head + book title; TOC entries (10.3-ch. 12.4), "Index 257"; footer band

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Override and set `/MarkInfo /Marked true` now anyway? Not recommended: the tree has no semantic content, so the flag would mislead screen readers. Recommended: leave off until the tag tree is rebuilt. | The skill's tagged-claim rule blocks this pending semantic tag-tree work; overriding is a user judgment. |
| 2 | Pages 1-3 are full-page scans: keep p.1 and p.3 as meaningful images (see Tier 2 alt-text drafts 1-2), and treat the blank p.2 image as decorative/artifact? | Decorative vs. meaningful classification is a user judgment. |
| 3 | Repeated page furniture on every page - the footer band ("Downloaded from www.worldscientific.com...") and running heads/numbers: mark as artifacts (recommended) or keep as readable text? | Whether the access-notice footer is meaningful content is a user/policy judgment. |
| 4 | Do you have the source file (PageMaker 7.0-era layout) or access to a publisher-supplied tagged/accessible edition? If yes, regeneration is far more reliable than remediating this Ghostscript output. | Source availability is external information. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | Tag tree is a shell: 1 `/Document` + 14 bare `/Part`, no semantic elements, pages 1-3 missing from the tree; 65 untagged-content checks fail | Rebuild tags in Acrobat Pro (autotag as a starting point, then manual repair: headings, paragraphs, lists, figure/alt, artifact marking, reading order) or regenerate from source (Tier 3 question 4) |
| 2 | `/MarkInfo /Marked` cannot be set honestly until #1 is done | Follows the tag-tree rebuild |
| 3 | Fonts not embedded: Times-Roman, TimesNewRoman (x2), Times-Bold, Times-Italic (6 checks) | Embed fonts via Acrobat Preflight, or regenerate from source with embedded fonts |
| 4 | No bookmarks/outline for a 12-page front matter (recommended, WCAG 2.4.5 context) | Add during Acrobat tag-tree work; minor for this excerpt |

## Standards Mapping

- Document title: WCAG 2.4.2; PDF/UA 7.1-10 (resolved)
- Document/content language: WCAG 3.1.1; PDF/UA 7.2-33/34 (resolved)
- Tagging / MarkInfo: PDF/UA 6.2-1, 7.1-3; WCAG 1.3.1 (open - tag tree)
- Font embedding: PDF/UA 7.21.4.1-1 (open)
- PDF/UA identification: PDF/UA 5-1 (resolved)
- Matterhorn document-level conditions (MC 01 series) correspond to the title, language, and tagging findings above.

## Handoff

- Human review still required for: all Tier 2 proposals above, Tier 3 decisions, and the Acrobat tag-tree rebuild.
- Screen-reader spot checks: NVDA (Windows) or VoiceOver (macOS) - check title announcement, language, and reading order on pages 1-3 and 9-12. Never certify from Preview.app.
- Live sources to re-verify before any compliance claim: see `skill/references/sources.md`.

---

# Run 2 Addendum: User Decisions (2026-12-08)

Working copy unchanged this run (sha256 still `afc8e095...e2cf2d`; veraPDF results in `verapdf-ua1.json` remain current: 3 failed rules / 72 failed checks).

## Decisions Received

| # | Item | Decision | Outcome |
|---|---|---|---|
| T2-1 | Alt text, p.1 cover image | **Approved** | Routed to Acrobat handoff (see below); exact text recorded |
| T2-2 | Alt text, p.3 title-page image | **Approved** | Routed to Acrobat handoff; exact text recorded |
| T2-3 | Reading order proposal | **Approved (as proposed)** | Recorded as the confirmed order for the rebuild |
| T2-4 | Heading proposals | **Approved** | H1: Acknowledgements (p.6), Preface (p.7), Contents (p.9); dedication (p.5) stays plain text |
| T3-1 | Set MarkInfo/Marked true | **Declined** | Flag stays off; do not re-propose until the tag tree has semantic content |
| T3-2 | Pages 1-3 scan classification | **Decided**: p.1 and p.3 meaningful images; p.2 blank-page image decorative/artifact | Routed to Acrobat handoff |
| T3-3 | Page furniture (download footer band, running heads) | **Decided**: mark as artifacts | Routed to Acrobat handoff |
| T3-4 | Source file availability | **Answered: not available** | Acrobat tag-tree rebuild is the recommended path |

## Why the approved items were not machine-applied

All approved changes require structural edits: creating tagged elements (`/Figure` with `/Alt`, `/H1` headings) or wrapping content streams in artifact marked-content operators. This skill's toolchain has demonstrated metadata and catalog writes only; in-place structural tag editing is unproven and attempting it by hand risks corrupting the content streams. Plain language: I can safely relabel the file's wrapper (title, language, flags), but I cannot safely reach inside its pages to attach meaning to specific words and images - that needs a real tagging tool.

## Acrobat Handoff Package (approved values, ready to apply)

1. Tag the document (Acrobat Pro: Accessibility > Autotag as a starting point, then repair manually against the confirmed reading order above).
2. Alt text - p.1 cover image: "Front cover of the book Principles of Bioseparations Engineering, showing the book title and publisher branding." (approved draft, human-reviewed)
3. Alt text - p.3 title-page image: "Title page showing the book title, author Raja Ghosh, McMaster University, and the World Scientific publisher logo." (approved draft, human-reviewed)
4. Mark the p.2 blank-page image as an artifact (decorative; user decision T3-2).
5. Mark as artifacts on every page: the footer band ("Downloaded from www.worldscientific.com ... except for Open Access articles.") and running heads/page numbers (user decision T3-3).
6. Assign headings: H1 "Acknowledgements" (p.6), H1 "Preface" (p.7), H1 "Contents" (p.9). Dedication on p.5 stays plain text (user decision T2-4).
7. Verify pages 1-3 appear in the rebuilt tree and reading order matches the confirmed proposal (T2-3).
8. Embed the six missing fonts (Times-Roman, TimesNewRoman x2, Times-Bold, Times-Italic) via Preflight.
9. Only after the tree has semantic content: reconsider the tagged flag (Tier 3 item T3-1 remains declined until then).

## Final State

- `improved.pdf`: Tier 1 complete (7 rules resolved since baseline); no Tier 2/3 structural changes applied (out of toolchain capability).
- Remaining to reach the checks run cleanly: Acrobat items 1-8 above. Screen-reader spot checks after the rebuild. No certification claims made or implied.
