# Adobe Accessibility Checker Baseline Summary

Baseline for Phase C before/after comparison. Reports were run in Adobe Acrobat ("Accessibility Full Check") and attached to each document on 2026-12-09; each PDF embeds two identical copies of the report (`accreport.html` and `<filename>.accreport.html`). Extracted copies live in `extracted-reports/`. Every parsed failure count was verified against the report's own summary line before writing this table.

Reading note: for untagged documents, Acrobat fails the entire structure-rule set (tagged content, tab order, alt text, tables, lists, headings) as a cascade regardless of whether the page actually contains tables or lists. Those failures should clear together once a valid tag tree exists, so the after-state comparison should watch the *pattern* of what clears, not just the counts.

## Score Summary

| Filename | Title (inferred) | Document | Page Content | Forms | Alt Text | Tables | Lists | Headings | Total failed |
|---|---|---|---|---|---|---|---|---|---|
| 239266096.pdf | Principles of Bioseparations Engineering | 3 | 2 | 0 | 1 | 0 | 0 | 0 | 6 |
| 239269195.pdf | Obsessive–compulsive disorder | 2 | 3 | 0 | 0 | 0 | 0 | 0 | 5 |
| 239302731.pdf | Lysine pyruvylation couples glycolytic flux to epigenetic regulation | 2 | 4 | 0 | 5 | 4 | 2 | 1 | 18 |
| 239302742.pdf | Pyruvate leaves its mark on chromatin | 2 | 3 | 0 | 5 | 4 | 2 | 1 | 17 |
| Shah Z 120726.pdf | The Integration of Vertical “Compound” Concept and Modern Campus Architectural Design Based on Data Calculation and Analysis — Taking Beijing Jiaotong University Xiong’an Campus An Assessment Center as an Example | 3 | 2 | 0 | 5 | 4 | 2 | 1 | 17 |
| bb1775915b_2.jpg.pdf | Correspondence, Lamont Geological Observatory to Scripps Institution of Oceanography (1966) | 4 | 2 | 0 | 5 | 4 | 2 | 1 | 18 |
| bb77264071_1.pdf | Himnos y Cañones (Madrid, 1942) | 4 | 2 | 0 | 5 | 4 | 2 | 1 | 18 |

Manual-check and skipped items are not counted as failures above:

| Filename | Needs manual check | Skipped | Passed |
|---|---|---|---|
| 239266096.pdf | 2 | 1 | 23 |
| 239269195.pdf | 2 | 1 | 24 |
| 239302731.pdf | 2 | 1 | 11 |
| 239302742.pdf | 3 | 1 | 11 |
| Shah Z 120726.pdf | 2 | 1 | 12 |
| bb1775915b_2.jpg.pdf | 2 | 1 | 11 |
| bb77264071_1.pdf | 2 | 1 | 11 |

## Failure Detail by Document

### 239266096.pdf

**Title (inferred):** Principles of Bioseparations Engineering

*Title source: inferred from cover; metadata title is "HueyLing - Principles of Bioseparations.pmd"*

Failed: **6**. Errors noted by the checker:

- **Tagged PDF** — Document is tagged PDF
- **Primary language** — Text language is specified
- **Title** — Document title is showing in title bar
- **Tagged content** — All page content is tagged
- **Tab order** — Tab order is consistent with structure order
- **Other elements alternate text** — Other elements that require alternate text

Flagged as needs-manual-check (not counted as errors):

- **Logical Reading Order** — Document structure provides a logical reading order
- **Color contrast** — Document has appropriate color contrast

Note: this document is a single-page image-only scan, so "Image-only PDF" and the structure-rule cascade are expected findings, not evidence of real tables or lists on the page. If OCR plus tagging is applied during remediation, "Image-only PDF" should flip to passed; the table and list failures should clear with the tag tree unless actual tables exist in the letter.

### 239269195.pdf

**Title (inferred):** Obsessive–compulsive disorder

*Title source: metadata title, matches document*

Failed: **5**. Errors noted by the checker:

- **Primary language** — Text language is specified
- **Title** — Document title is showing in title bar
- **Tagged content** — All page content is tagged
- **Tab order** — Tab order is consistent with structure order
- **Character encoding** — Reliable character encoding is provided

Flagged as needs-manual-check (not counted as errors):

- **Logical Reading Order** — Document structure provides a logical reading order
- **Color contrast** — Document has appropriate color contrast

### 239302731.pdf

**Title (inferred):** Lysine pyruvylation couples glycolytic flux to epigenetic regulation

*Title source: metadata title, matches document*

Failed: **18**. Errors noted by the checker:

- **Tagged PDF** — Document is tagged PDF
- **Title** — Document title is showing in title bar
- **Tagged content** — All page content is tagged
- **Tagged annotations** — All annotations are tagged
- **Tab order** — Tab order is consistent with structure order
- **Character encoding** — Reliable character encoding is provided
- **Figures alternate text** — Figures require alternate text
- **Nested alternate text** — Alternate text that will never be read
- **Associated with content** — Alternate text must be associated with some content
- **Hides annotation** — Alternate text should not hide annotation
- **Other elements alternate text** — Other elements that require alternate text
- **Rows** — TR must be a child of Table, THead, TBody, or TFoot
- **TH and TD** — TH and TD must be children of TR
- **Headers** — Tables should have headers
- **Regularity** — Tables must contain the same number of columns in each row and rows in each column
- **List items** — LI must be a child of L
- **Lbl and LBody** — Lbl and LBody must be children of LI
- **Appropriate nesting** — Appropriate nesting

Flagged as needs-manual-check (not counted as errors):

- **Logical Reading Order** — Document structure provides a logical reading order
- **Color contrast** — Document has appropriate color contrast

### 239302742.pdf

**Title (inferred):** Pyruvate leaves its mark on chromatin

*Title source: metadata title, matches document*

Failed: **17**. Errors noted by the checker:

- **Tagged PDF** — Document is tagged PDF
- **Title** — Document title is showing in title bar
- **Tagged content** — All page content is tagged
- **Tagged annotations** — All annotations are tagged
- **Tab order** — Tab order is consistent with structure order
- **Figures alternate text** — Figures require alternate text
- **Nested alternate text** — Alternate text that will never be read
- **Associated with content** — Alternate text must be associated with some content
- **Hides annotation** — Alternate text should not hide annotation
- **Other elements alternate text** — Other elements that require alternate text
- **Rows** — TR must be a child of Table, THead, TBody, or TFoot
- **TH and TD** — TH and TD must be children of TR
- **Headers** — Tables should have headers
- **Regularity** — Tables must contain the same number of columns in each row and rows in each column
- **List items** — LI must be a child of L
- **Lbl and LBody** — Lbl and LBody must be children of LI
- **Appropriate nesting** — Appropriate nesting

Flagged as needs-manual-check (not counted as errors):

- **Logical Reading Order** — Document structure provides a logical reading order
- **Color contrast** — Document has appropriate color contrast
- **Navigation links** — Navigation links are not repetitive

### Shah Z 120726.pdf

**Title (inferred):** The Integration of Vertical “Compound” Concept and Modern Campus Architectural Design Based on Data Calculation and Analysis — Taking Beijing Jiaotong University Xiong’an Campus An Assessment Center as an Example

*Title source: inferred from first page; metadata title is "Microsoft Word - W-226"*

Failed: **17**. Errors noted by the checker:

- **Tagged PDF** — Document is tagged PDF
- **Primary language** — Text language is specified
- **Title** — Document title is showing in title bar
- **Tagged content** — All page content is tagged
- **Tab order** — Tab order is consistent with structure order
- **Figures alternate text** — Figures require alternate text
- **Nested alternate text** — Alternate text that will never be read
- **Associated with content** — Alternate text must be associated with some content
- **Hides annotation** — Alternate text should not hide annotation
- **Other elements alternate text** — Other elements that require alternate text
- **Rows** — TR must be a child of Table, THead, TBody, or TFoot
- **TH and TD** — TH and TD must be children of TR
- **Headers** — Tables should have headers
- **Regularity** — Tables must contain the same number of columns in each row and rows in each column
- **List items** — LI must be a child of L
- **Lbl and LBody** — Lbl and LBody must be children of LI
- **Appropriate nesting** — Appropriate nesting

Flagged as needs-manual-check (not counted as errors):

- **Logical Reading Order** — Document structure provides a logical reading order
- **Color contrast** — Document has appropriate color contrast

### bb1775915b_2.jpg.pdf

**Title (inferred):** Correspondence, Lamont Geological Observatory to Scripps Institution of Oceanography (1966)

*Title source: inferred from OCR text; metadata title is the filename*

Failed: **18**. Errors noted by the checker:

- **Image-only PDF** — Document is not image-only PDF
- **Tagged PDF** — Document is tagged PDF
- **Primary language** — Text language is specified
- **Title** — Document title is showing in title bar
- **Tagged content** — All page content is tagged
- **Tab order** — Tab order is consistent with structure order
- **Figures alternate text** — Figures require alternate text
- **Nested alternate text** — Alternate text that will never be read
- **Associated with content** — Alternate text must be associated with some content
- **Hides annotation** — Alternate text should not hide annotation
- **Other elements alternate text** — Other elements that require alternate text
- **Rows** — TR must be a child of Table, THead, TBody, or TFoot
- **TH and TD** — TH and TD must be children of TR
- **Headers** — Tables should have headers
- **Regularity** — Tables must contain the same number of columns in each row and rows in each column
- **List items** — LI must be a child of L
- **Lbl and LBody** — Lbl and LBody must be children of LI
- **Appropriate nesting** — Appropriate nesting

Flagged as needs-manual-check (not counted as errors):

- **Logical Reading Order** — Document structure provides a logical reading order
- **Color contrast** — Document has appropriate color contrast

### bb77264071_1.pdf

**Title (inferred):** Himnos y Cañones (Madrid, 1942)

*Title source: inferred from OCR cover text; no metadata title*

Failed: **18**. Errors noted by the checker:

- **Tagged PDF** — Document is tagged PDF
- **Primary language** — Text language is specified
- **Title** — Document title is showing in title bar
- **Bookmarks** — Bookmarks are present in large documents
- **Tagged content** — All page content is tagged
- **Tab order** — Tab order is consistent with structure order
- **Figures alternate text** — Figures require alternate text
- **Nested alternate text** — Alternate text that will never be read
- **Associated with content** — Alternate text must be associated with some content
- **Hides annotation** — Alternate text should not hide annotation
- **Other elements alternate text** — Other elements that require alternate text
- **Rows** — TR must be a child of Table, THead, TBody, or TFoot
- **TH and TD** — TH and TD must be children of TR
- **Headers** — Tables should have headers
- **Regularity** — Tables must contain the same number of columns in each row and rows in each column
- **List items** — LI must be a child of L
- **Lbl and LBody** — Lbl and LBody must be children of LI
- **Appropriate nesting** — Appropriate nesting

Flagged as needs-manual-check (not counted as errors):

- **Logical Reading Order** — Document structure provides a logical reading order
- **Color contrast** — Document has appropriate color contrast
