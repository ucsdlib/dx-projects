# Making Our PDFs Accessible: Project Overview and First End-to-End Test

We built and tested a TritonAI skill that analyzes PDFs, OCR's text when necessary, proposes accessibility fixes, and applies them with human approval.

We used automated testing to evaluate the skill's ability to improve accessibility on a set of 7 complex PDFs sourced from recent ILL transactions and our digital collections. Of these 7 PDFs, 6 were viable candidates for automated remediation, and one was a scanned, non-OCR'd hymnal with extensive musical notation. 

The skill correctly declined to attempt to comprehensively remediate the musical notation document, fixing 2 simple accessibility issues (title and language) and flagging the remaining 16 issues for human review. This confirms that the skill was able to follow its directions not to create compliance-only remediations that pass review but do not create more accessible documents.

Of the remaining documents, the skill resolved 70 of 81 (86%) of the Adobe-reported accessibility issues. 

## Automated Testing Results


| Document | Errors before | Errors after |
|---|---|---|
| Scholarly article, 30 pages | 18 | 4 |
| Book front matter, 12 pages | 6 | 2 |
| Scholarly article with 4 data tables, 15 pages | 17 | 1 |
| Scanned letter w/o OCR | 18 | 1 |
| Conference poster | 5 | 2 |
| Short article, 3 pages | 17 | 1 |
| Scanned hymnal (musical notation) | 18 | 16 |
| **Total** | **99** | **27** |

Technical notes:

- installation currently requires several open source command-line dependencies (Python libraries, veraPDF, ocrmypdf, a JVM-based tagging engine, qpdf)
- Windows support is untested even though most components have Windows builds
- the skill currently runs one document at a time, and requires human review, but the underlying scripts and engines are batchable.

Use cases:
- ILL staff running the skill on PDFs before sending them to users
- TDX staff using it to accelerate their accessibility work
- potentially batch processing to remove core accessibility issues from tens of thousands of collection PDFs as a first tier of improvement, with other methods taking over from there for documents that do not reach full accessibility through batch work alone.

Questions:
- What's next?

---

Long version:

The Library's digital collections and licensed materials include thousands of PDFs, and remediating them by hand in Acrobat is slow, detailed work. No automated remediation tool is currently approved by UC San Diego, and most existing tools blur the line between fixes a machine can safely make (titles, language settings, structural tagging) and judgments that require a person (what an image shows, what a document is about).

`pdf-accessibility-assistant` is a TritonAI skill for improving the accessibility of PDFs. It analyzes a PDF, proposes fixes in tiers, and applies human-approved fixes.

So far, we have used automated testing in stages: conversation-level behavior tests, a capability probe for writing structure tags, and then the end-to-end test summarized here, with Adobe Acrobat verifying the before-and-after.

Seven PDFs from our test collection went through the workflow. First, we used Adobe Acrobat to count each document's errors, finding 99 accessibility errors across the set. Then the tool did the mechanical work: it scanned each PDF, rebuilt the internal document structure, wrote document titles and language settings, described images using evidence from the documents themselves, and produced readable text for scanned documents that had not yet been OCR'd. Finally, we simulated a human reviewer checking the tool's work, approving the corrections, and declining anything the tool could not verify. After all three steps, the error count was reduced from 99 to 27.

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

The full set took about 45 minutes, including the simulated human review time.



