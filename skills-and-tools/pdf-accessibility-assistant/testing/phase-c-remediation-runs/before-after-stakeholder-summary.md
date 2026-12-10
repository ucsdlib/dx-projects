# PDF Accessibility Remediation: Before-and-After Results

*Plain-language summary for stakeholders. Technical detail lives in phase-c-results.md and the per-document run folders.*

## What We Did

We took seven representative PDFs from the test collection and ran each through a three-stage remediation workflow:

1. **Before** - Adobe Acrobat's accessibility checker measured every document's errors. This is the baseline.
2. **After automatic remediation** - the pdf-accessibility-assistant tool analyzed each PDF and, on its own, rebuilt each document's internal "structure layer" (the map screen readers use to navigate), fixed metadata like titles and language, and produced a text layer for a scanned letter using OCR.
3. **After human input** - a reviewer answered the tool's questions: approving corrected image descriptions, link names, and heading assignments; declining anything the tool could not ground in the document; and recording repairs that need Acrobat Pro.

Total time for all seven documents, including human review: **about 45 minutes**. Comparable manual remediation in Acrobat is typically hours per document.

## Results at a Glance

| Document | Adobe errors (before) | What the tool fixed automatically | What human review added | Still needs Acrobat Pro | Adobe errors (after) |
|---|---|---|---|---|---|
| Nature Metabolism article (30 pp) | 18 | Full structure map: 1,827 paragraphs, 102 links, 111 figures; titles, language, tab order | 109 image descriptions + 63 citation-link names written in | 47 heading corrections | **4** |
| Book front matter (12 pp) | 6 | Structure map + metadata fixes | Approved cover description; decorative scans marked skippable | 7 structural repairs | **2** |
| Campus-design article with 4 complex tables (15 pp) | 17 | Structure map with real table headers (including a complex two-row header) + metadata | Approved figure description | 9 structural repairs | **1** |
| Scanned letter, 1966 (1 p) | 18 | OCR text layer + structure map + metadata | Approved page description; fixed heading mislabels | Small OCR corrections | **1** |
| Conference poster (1 p) | 5 | Verified rebuild of a fake structure map + metadata | 7 verified heading fixes | 7 structural repairs | **2** |
| Nature Metabolism News & Views (3 pp) | 17 | Structure map + metadata | 6 approved repairs documented for Acrobat | 6 structural repairs | **1** |
| Scanned hymnal, 1942 (71 pp) | 18 | Title + language only - **the tool correctly refused to go further** | Notation strategy deferred with options recorded | Full rebuild after OCR repair | **16** |

**Total: 99 Adobe errors before remediation, 27 after - a 73% reduction, with the entire structure-related error family (untagged content, tables, lists, headings) eliminated on every document the tool was allowed to remediate.** Every improved document was re-scanned in Adobe Acrobat on 2026-12-09 (reports attached to the files in improved-pdfs-adobe-reports/); all counts below were parsed from those attached reports and verified against each report's own summary line. Independent validation (veraPDF) confirms six of the seven documents meet the technical PDF/UA-1 standard, most with zero failures.

What the 27 remaining errors are, in plain terms: 5 are "tab order" flags that the Acrobat rebuild should resolve once the approved structural repairs are applied; 3 involve alternative-text edge cases (two are the checker disagreeing with the correct "decorative image" classification, one is a pre-existing font defect); 2 are pre-existing font problems inside the original publisher files (unreadable characters the tools cannot fix); and 16 belong to the hymnal, which was correctly left untagged pending an OCR repair that only a human-led effort can provide.

## Three Things Worth Knowing

**The hymnal "failure" is a success.** Its scanned music notation was garbled beyond safe use. A less careful tool would have built a structure layer on that garbage and shipped a document that *looks* compliant while confusing screen-reader users. This tool stopped, explained why, and asked for a human decision instead. That restraint is the product working correctly.

**Human review caught real mistakes.** The automatic tagging was good but not perfect: it mislabeled figure fragments as section headings, spelled out a logo letter-by-letter as paragraphs, and - in one case caught only by verification - nearly shipped descriptions attached to invisible content. Every one of those was caught and fixed because a human reviewed the tool's work. The workflow is designed so that the human is the meaning-maker; the tool does the exhaustive mechanical work.

**The remaining Acrobat work is real but small.** What remains is mostly re-labeling a few hundred individual headings inside Acrobat - straightforward, guided work with every value already approved and documented in each run's handoff package. The hard part (building the structure layer, OCR, table semantics, metadata) is done.

## Honest Caveats

- Meeting a technical standard (PDF/UA-1) is not the same as being accessible. A screen-reader listening pass (NVDA or VoiceOver) on each final document is still required before these are considered fully remediated.
- The tool is not UCSD-approved automated remediation (no automated tool currently is), and nothing here is a compliance certification.
- Image descriptions written during this test are AI drafts, each labeled in the logs as "AI draft - human review required." A final human pass on the wording is part of the remaining work.
