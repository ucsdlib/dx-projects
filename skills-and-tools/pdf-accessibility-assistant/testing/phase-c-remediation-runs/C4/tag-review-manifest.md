# Tag Review Manifest: bb1775915b_2.jpg.pdf

Run date: 2026-12-09 | Working file: `bb1775915b_2.jpg.ocr.tagged.approved.pdf` | Tagging engine: opendataloader-pdf 2.4.4

**Non-claims:** This is not UCSD-approved automated remediation and not a compliance certification. Human review is required before the document is considered accessible.

## Current Tag-to-Content Map

| # | Current tag | Visible/OCR content | Assessment |
|---|---|---|---|
| 1 | `/Figure` | Whole scanned page image; auto alt is `image 1` | Placeholder alt must be replaced |
| 2 | `/H1` | `Lamont Geological Observatory of Columbia University \| Palisades, N.Y. 10964` | Plausible letterhead heading; confirm or change to paragraph |
| 3 | `/P` | `Oftice of the Ovector Code 014, ELmwooa 2000` | Correct tag; OCR correction needed |
| 4 | `/P` | `October 7, 1966` | Correct tag |
| 5 | `/P` | `Dr. H. W. Menard, Jr.` | Correct tag |
| 6 | `/P` | Full address block after the recipient line | Correct tag; possibly split for finer reading order |
| 7 | `/H2` | `Dear Bill:` | Heading is semantically wrong; should be paragraph |
| 8-10 | `/P` | Body paragraph about VEMA, CONRAD, Coral Sea, and Tasman Sea | Correct paragraph tags; may be one paragraph or three line groups |
| 11 | `/P` | `With best regards,` | Correct paragraph tag |
| 12 | `/P` | `Sincerely yours,` | Correct paragraph tag |
| 13 | `/H1` | `rT is` / handwritten signature OCR | Semantically wrong; signature should not be a heading |
| 14 | `/H2` | `ce Ewing` | Semantically wrong; likely `Maurice Ewing` and should be paragraph |
| 15 | `/P` | `MEsnm` | Correct tag; likely `ME: nm` and needs correction |
| 16 | `/P` | Garbled footer | Correct tag; needs correction |

## Proposals Awaiting Approval (Tier 2)

| # | Proposal | Grounding | Page | Review status |
|---|---|---|---|---|
| 1 | Replace Figure alt `image 1` with: **AI draft - human review required, human approved: "Scanned page of a typed one-page letter from Lamont Geological Observatory to Dr. H. W. Menard at Scripps Institution of Oceanography, dated October 7, 1966, about planned oceanographic expeditions."** | Letterhead, date, recipient, body text, and direct visual inspection of the scan | 1 | Approved and applied in PDF |
| 2 | Keep the letterhead as `/H1`; change `Dear Bill:`, the handwritten signature OCR, and `ce Ewing` from headings to paragraphs | Letter layout; no true section headings exist beyond the letterhead | 1 | Approved and applied in PDF |
| 3 | Treat letterhead, office line, date, signature, typist initials, and footer as meaningful content rather than artifacts | They are one-time substantive content in a scanned letter, not repeated page furniture | 1 | Approved; no change needed |
| 4 | Proposed reading order: whole scanned page image; letterhead; office line; date; recipient and address; salutation; body; closing; signature and typed name; typist initials; footer | OCR coordinates and visual layout | 1 | Approved; matches current tree order |
| 5 | Correct signature/footer text with Acrobat edit: `Office of the Director`, `Code 014, Elmwood 9-2000`, `Maurice Ewing`, `ME: nm`, `CABLE ADDRESS, LAMONT, PALISADES, NEW YORK STATE` | Direct visual inspection; current OCR is visibly garbled | 1 | Approved as Acrobat handoff; not hand-edited |
| 6 | Confirm title `Lamont Geological Observatory to Scripps Institution of Oceanography, 1966-10-07` and language `en-US` | Sender/recipient/date on letter and American place names/spelling | doc | Approved and already applied |
| 7 | Accept the rescaled 603.97 x 795.63 pt page (scan now fills the page) or return to the original tiny-drawn-size layout | OCR legibility and usability; original layout anomaly | doc | Approved; recorded as layout remediation, not content change |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Is the handwritten signature meaningful enough to describe separately, or should it be represented only through the typed name? | Semantic and archival judgment |
| 2 | Should the whole-page scan be marked as a figure with alt text, or should the hidden text layer alone carry the content? | Affects screen-reader verbosity and redundancy |

## Findings Not Fixable Safely by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | In-place correction of OCR text through tag `ActualText` requires structural tag editing | Acrobat Pro or a dedicated corrected-OCR/tagging pipeline |
| 2 | Fine-grained paragraph grouping/splitting and artifact treatment beyond the proposals | Acrobat Pro tag-tree editing after human review |
