# Making Our PDFs Accessible: Project Overview and First End-to-End Test

## Why We Are Doing This

The Library's digital collections hold thousands of PDFs: scholarly articles, digitized letters, scanned books. Federal accessibility rules require these documents to work with screen readers, and getting them there by hand in Acrobat is slow, detailed work; a single article can take hours. No automated remediation tool is currently approved by UC San Diego, and most existing tools blur the line between fixes a machine can safely make (titles, language settings, structural tagging) and judgments that require a person (what an image shows, what a document is about).

We are building that missing tool: pdf-accessibility-assistant, a TritonAI skill for the Library's collection PDFs. It analyzes a PDF, proposes fixes in tiers, applies only what a human approves, and declines anything it cannot ground in the document itself. Before trusting it on collection materials, we tested it in stages: conversation-level behavior tests, a capability probe for writing structure tags, and then the end-to-end test summarized here, with Adobe Acrobat verifying the before-and-after.

Seven PDFs from our test collection went through the workflow. First, Adobe counted each document's errors: 99 across the set. Then the tool did the mechanical work: it rebuilt the internal structure that screen readers navigate by, wrote document titles and language settings, described images using evidence from the documents themselves, and produced readable text for a scanned letter. Finally, a human reviewer checked the tool's work, approved the corrections, and declined anything the tool could not verify. After all three steps, the error count stood at 27.

| Document | Errors before | Errors after |
|---|---|---|
| Scholarly article, 30 pages | 18 | 4 |
| Book front matter, 12 pages | 6 | 2 |
| Article with 4 data tables, 15 pages | 17 | 1 |
| Scanned letter, 1966 | 18 | 1 |
| Conference poster | 5 | 2 |
| Short article, 3 pages | 17 | 1 |
| Scanned hymnal, 1942 | 18 | 16 |
| **Total** | **99** | **27** |

The full set took about 45 minutes, including the human review time. Remediating documents like these by hand in Acrobat typically takes hours each.

Three results stand out. The structure errors, the ones that make documents hardest for screen-reader users to navigate, dropped to zero on all six documents the tool was allowed to remediate. The human reviewer caught and corrected real tool mistakes, including figure pieces that the tool had mislabeled as section headings. And the tool declined to work on the 1942 scanned hymnal beyond fixing its title and language, because its music notation had been scanned into unreadable characters; building a structure on that would have produced a document that looked compliant and read like nonsense.

The 27 remaining errors are accounted for. Most are repairs now documented step by step for Acrobat. Two are defects in the original publisher files that our tools cannot reach. Sixteen belong to the hymnal, which waits on transcription work only people can do.

One honest boundary: passing this technical check is real progress, and it is one step. Every document still needs a listening test with a screen reader before we consider it fully accessible, and the image descriptions the tool drafted are labeled for human review.
