# Triton AI PDF Accessibility Assistant

The [pdf-accessibility-assistant](https://github.com/ucsdlib/dx-projects/tree/main/skills-and-tools/pdf-accessibility-assistant/skill) skill analyzes PDFs, OCRs scanned text, proposes accessibility fixes, and applies them with human approval.

We used automated testing to evaluate the skill's ability to improve accessibility on a set of 7 complex PDFs sourced from recent ILL transactions and our digital collections. Of these 7 PDFs, 6 were viable candidates for automated remediation, and one was a scanned, non-OCR'd hymnal with extensive musical notation. 

## Automated Testing Results

We used Adobe Acrobat's accessibility checker to count accessibility errors before and after automated testing.

| Document | Errors before | Errors after |
|---|---|---|
| [Scholarly article, 30 pages](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/adobe-accessibility-review/239302731.pdf) ([after](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/phase-c-remediation-runs/improved-pdfs/C1-239302731-improved.pdf)) | 18 | 4 |
| [Book front matter, 12 pages](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/adobe-accessibility-review/239266096.pdf) ([after](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/phase-c-remediation-runs/improved-pdfs/C2-239266096-improved.pdf)) | 6 | 2 |
| [Scholarly article with 4 data tables, 15 pages](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/adobe-accessibility-review/Shah%20Z%20120726.pdf) ([after](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/phase-c-remediation-runs/improved-pdfs/C3-Shah-Z-120726-improved.pdf)) | 17 | 1 |
| [Scanned letter (no text layer)](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/adobe-accessibility-review/bb1775915b_2.jpg.pdf) ([after](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/phase-c-remediation-runs/improved-pdfs/C4-bb1775915b_2-improved.pdf)) | 18 | 1 |
| [Conference poster](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/adobe-accessibility-review/239269195.pdf) ([after](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/phase-c-remediation-runs/improved-pdfs/C5-239269195-improved.pdf)) | 5 | 2 |
| [Short article, 3 pages](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/adobe-accessibility-review/239302742.pdf) ([after](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/phase-c-remediation-runs/improved-pdfs/C6-239302742-improved.pdf)) | 17 | 1 |
| [Scanned hymnal (musical notation)](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/adobe-accessibility-review/bb77264071_1.pdf) ([after](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/testing/phase-c-remediation-runs/improved-pdfs/C7-bb77264071_1-improved.pdf)) | 18 | 16 |
| **Total** | **99** | **27** |

### Testing notes

- For the musical notation document, the skill fixed 2 simple accessibility issues (title and language) and flagged the remaining 16 issues for human review. This confirms that the skill was able to follow its directions not to create compliance-only remediations for documents it can't accurately remediate.
- Of the remaining documents, the skill resolved 70 of 81 (86%) of the Adobe-reported accessibility issues: 64 by the tool alone and 6 with human-approved values.
- Most remaining errors are items that need human judgment to close: Acrobat flags reading order and color contrast as manual-check items on every document (these are separate from the error counts above), and the tab-order and alt-text edge cases need a human pass in Acrobat. The skill did not claim to fix these.

## Technical notes:

- Installation currently requires several open source command-line dependencies (Python libraries, veraPDF, ocrmypdf, a JVM-based tagging engine, qpdf). See the [README](https://github.com/ucsdlib/dx-projects/blob/main/skills-and-tools/pdf-accessibility-assistant/README.md) for detailed information on dependencies.
- Windows support is untested even though most components have Windows builds
- The skill currently runs one document at a time, and requires human review, but the underlying scripts and engines are batchable.

## Use cases:
- ILL staff remediating PDFs before sending to users
- TDX staff using it to accelerate their accessibility work
- Potentially batch processing to remove core accessibility issues from digital collectiosn PDFs as a first tier of improvement, with other methods taking over from there for documents that do not reach full accessibility through batch work alone.

## Open Questions:
- What additional internal testing needs to happen before sharing this with staff for their review?
- Are the dependencies supportable for both Windows and macOS staff computers?
- Can the tool work in "batch" mode? If so, how do we handle human-in-the-loop reviews?
