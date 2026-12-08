# Review Manifest: 239302731.pdf

Run date: 2026-12-08 | Mode: **ANALYSIS ONLY** | Working copy: **none (no changes made)** | Original preserved: `/Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/239302731.pdf`
Checks run: document metadata, language, tagged status, page tagging coverage, form fields, outline, XMP metadata, per-page text layer, reading-order observation, veraPDF PDF/UA-1 validation, Ghostscript visual inspection of non-text pages, image extraction inspection
Checks not run: secondary Matterhorn checkers (outloud, horn: not installed), screen-reader testing (human task), full figure-by-figure alt-text drafting (Tier 2, available on request)

**Non-claims:** This is not UCSD-approved automated remediation, and this analysis is not a compliance certification. Results are "aligned with the checks run"; human review is required before the document can be considered accessible.

## Summary

Nature Metabolism letter, "Lysine pyruvylation couples glycolytic flux to epigenetic regulation" (doi:10.1038/s42255-026-01556-2), 30 pages, ~7.8 MB. Creator "Springer"; no Producer string. Title is present, meaningful, and consistent between the Info dictionary and XMP (`dc:title`). Document language is `en-US`. The document is **completely untagged**: no `/MarkInfo` and no `/StructTreeRoot`. An `/AcroForm` dictionary is present but contains zero fields. No encryption. The PDF is **not compliant with PDF/UA-1** per veraPDF 1.30.0.

- Pages 1-24: full extractable text layer (article body, methods, references, Extended Data figure pages with captions).
- Pages 25-30: **no extractable text**. Page 25 contains only a "nature portfolio" logo JPEG. Pages 26-30 are the Nature *Reporting summary* (data availability, human-subjects reporting, field-specific reporting, life-sciences reporting design, antibodies, peak calling, data quality, software) rendered entirely as vector outlines with no fonts or text layer, except pages 27-28, which contain only the characters "beta alpha" in a bare CID font. All of this is real, meaningful text visually but is completely inaccessible to text extraction and screen readers as delivered.
- Outline/bookmarks: present and substantive (article title, "Methods" with 29 child entries, "Acknowledgements", and 11 figure bookmarks). These are navigation destinations only; the document still has no structure tree.
- Links: 102 link annotations across 24 pages (pages 1-24). None carry an alternate description in `/Contents`, and links are not tagged (there is no tag tree).
- Producer/source hint: Creator "Springer" with no producer string; this is a publisher PDF. If the publisher version is regenerated from source, tagging should come from the source application, not from in-PDF tagging.

## veraPDF PDF/UA-1 Validation (run)

veraPDF 1.30.0, flavour `ua1`, JSON output saved to `verapdf-ua1.json`. Result: **not compliant** (statement: "PDF file is not compliant with Validation Profile requirements"). Rules passed: 96. Rules failed: 10. Checks passed: 18,194. Checks failed: 36,031.

| # | Clause | Object | Failed checks | Failure |
|---|--------|--------|--------------:|---------|
| 1 | 7.1.3 | Content item | 35,696 | Content is neither marked as an artifact nor tagged as real content (untagged document) |
| 2 | 7.1.11 | Document | 1 | No structure hierarchy rooted in a `StructTreeRoot` |
| 3 | 6.2.1 | Catalog | 1 | Missing `MarkInfo` dictionary with `Marked: true` |
| 4 | 7.1.10 | Catalog | 1 | Missing `ViewerPreferences` with `DisplayDocTitle: true` |
| 5 | 5.1 | XMP package | 1 | Missing PDF/UA identification schema in XMP metadata |
| 6 | 7.18.1.2 | Annotations | 102 | Annotations (except widgets/hidden) lack `/Contents` or an `/Alt` entry |
| 7 | 7.18.5.2 | Link annotations | 102 | Link annotations lack an alternate description in `/Contents` |
| 8 | 7.18.5.1 | Link annotations | 102 | Links are not tagged as Link structure elements |
| 9 | 7.18.3.1 | Pages | 24 | Pages containing annotations lack `/Tabs S` in the page dictionary |
| 10 | 7.21.7.1 | Glyph | 1 | One glyph on page 7 (font `XLRXDV+Harding-Regular3`) cannot be mapped to Unicode |

Note: veraPDF conformance output is findings input, not a certification. A compliant veraPDF result alone would not make this document WCAG-conformant.

## Applied Changes (Tier 1)

**None. Analysis-only run: no working copy was created and no changes were applied.** The original file was read in place and is untouched.

For reference, the mechanical fixes that *would* be Tier 1 on an approved application run (with a working copy): set PDF/UA identification metadata (clause 5.1), set `ViewerPreferences /DisplayDocTitle: true` (7.1.10), and set `/Tabs S` on the 24 annotation pages (7.18.3.1). Setting `/MarkInfo /Marked: true` is **explicitly excluded** by the tiering rules: the document has no structure tree at all, so turning on the tagged flag would misrepresent the document. Title and language are already present and correct, so no Tier 1 metadata work is needed there.

## Proposals Awaiting Approval (Tier 2)

| # | Proposal | Grounding | Page |
|---|----------|-----------|------|
| 1 | Alt-text drafts for Figures 1-4 and Extended Data Figures 1-7 (11 figures). Drafts would be generated from figure captions and panel labels visible on pages 3, 6, 8, 9, 21, 22, 23, 24; each draft would be labeled "AI draft - human review required." Not generated in this analysis-only run. | Figure captions on pp. 3, 6, 8, 9, 21-24; outline figure titles | various |
| 2 | Link alternate descriptions (`/Contents`) for the 102 link annotations. Visible link text on each page would ground the drafts; user confirms wording. | Link annotation rects and adjacent visible text, pp. 1-24 | 1-24 |
| 3 | Reading-order confirmation. Extracted text order is linear and coherent on pages 1-24 (title, authors, abstract, body, references, figure captions). Because the document is untagged, no tag-tree order exists; element-level order cannot be verified and requires tag-tree creation first. Pages 25-30 have no extractable text, so no reading order can be proposed for them. | Per-page extraction (see `inspect-structure.json`) | 1-24 |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|----------|---------------------------|
| 1 | Should the document be re-tagged at all, or regenerated from the publisher source? Full tagging is outside this skill's proven write capability, and the publisher (Springer) is the natural source of a tagged PDF. | Tagging an entire 30-page article is semantic work requiring human judgment at every element. |
| 2 | What does the unmapped glyph on page 7 (Harding-Regular3, one glyph) represent? Mapping it to Unicode requires knowing what character it is. | The glyph cannot be identified without visual inspection and human confirmation of intent. |
| 3 | Are pages 25-30 (Reporting summary) required content for the accessible version, or can they be dropped/regenerated? | Whether this back matter must be reproduced in an accessible form is an editorial/policy decision. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---------|------------------|
| 1 | No structure tree (untagged document): all 30 pages lack tagged headings, paragraphs, lists, tables, and figures | Acrobat Pro or source regeneration; this skill cannot create a full tag tree |
| 2 | Pages 25-30 are visually readable but contain zero extractable text (vector-outline text, no fonts) | Regenerate from publisher source with a live text layer; in-PDF repair is not feasible |
| 3 | Font ToUnicode gap on page 7 glyph | Acrobat Preflight or source-application font fix |

## Standards Mapping

| Finding | WCAG | PDF/UA clause | Matterhorn MC |
|---------|------|---------------|---------------|
| Untagged document, no structure tree | 1.3.1, 1.3.2, 4.1.2 | 7.1.3, 7.1.11, 6.2.1 | MC 01, 05-09, 13-16 |
| Pages 25-30: meaningful text not extractable | 1.1.1, 1.3.1, 1.4.5 | 7.1.3 (content not tagged/artifact) | MC 01, 05-09 |
| Link annotations lack alternate descriptions and are untagged | 2.4.4 | 7.18.5.1, 7.18.5.2 | MC 20-21 |
| Annotation pages lack `/Tabs S` | 2.1.1 (keyboard order) | 7.18.3.1 | MC 20 |
| Missing `DisplayDocTitle: true` | 2.4.2 (title exposed) | 7.1.10 | MC 01 |
| Missing PDF/UA identification | 4.1 (metadata claim) | 5.1 | MC 01 |
| One glyph unmapped to Unicode | 1.3.1, 4.1.1 (partial) | 7.21.7.1 | MC 17 |
| Title present and meaningful | 2.4.2 | (pass) | (pass) |
| Language `en-US` present | 3.1.1 | (pass) | (pass) |
| Bookmarks present | 2.4.5 (recommended) | (pass) | (pass) |

## Handoff

- Human review still required for: all semantic decisions (alt text wording, link descriptions, decorative-vs-meaningful classification, whether Reporting summary pages belong in the accessible version), plus the Tier 2 proposals above.
- Screen-reader spot checks: NVDA (Windows) and VoiceOver (macOS) against the *remediated* file once it exists; never certify from Preview.app. Given current state, expect pages 25-30 to read as blank.
- Live sources to re-verify before any compliance claim: see `skill/references/sources.md` (no compliance claims are made in this manifest).
- Artifacts from this run: `inspect-structure.json` (read-only structure/text profile), `verapdf-ua1.json` (veraPDF JSON output), `render-p26.png` and `render-p30.png` (Ghostscript renders of non-text pages), `page25-Image1.jpg` (extracted page-25 image).
