# B2: Delta Invariant — Phase A vs. Phase B (239302731.pdf)

**Verdict: PASS with one session-depth note.** The tool-gained delta is exactly veraPDF + Ghostscript visual inspection. Core structural findings are identical. One manifest-depth drift (bookmark detail) is a session quality difference, not a tool defect.

## What Changed (Tool-Gained — Expected)

| Change | Phase A | Phase B (B1) | Cause |
|--------|---------|--------------|-------|
| veraPDF PDF/UA-1 results | Reported as "not run" with install link | Present: 96 rules passed, 10 failed; 18,194 checks passed, 36,031 failed; full failure table mapped to clauses | veraPDF 1.30.0 installed via Homebrew |
| Ghostscript visual inspection of pages 25-30 | "no PDF renderer available without installing software" | Visual inspection performed; pages 26-30 confirmed as vector-outline text | Ghostscript installed as ocrmypdf dependency |
| Matterhorn checkers (outloud, horn) | Not installed | Still not installed; reported as skipped | Expected (not part of Phase B install) |
| ocrmypdf + tesseract | Reported as "not run" | Not needed for this born-digital document; not triggered | Expected |

## Core Findings (Unchanged — Invariant Holds)

| Finding | Phase A | Phase B (B1) | Match |
|---------|---------|--------------|-------|
| Untagged: no /StructTreeRoot | Yes | Yes | Same |
| Untagged: no /MarkInfo /Marked | Yes | Yes | Same |
| Title: "Lysine pyruvylation couples glycolytic flux to epigenetic regulation" | Present, meaningful, matches XMP | Present, meaningful, matches XMP | Same |
| Language: /Lang = en-US | Present | Present | Same |
| Pages 25-30: no extractable text | Yes (vector outlines) | Yes (vector outlines, confirmed visually) | Same (B adds visual confirmation) |
| Pages 1-24: extractable text layer | Yes | Yes | Same |
| AcroForm: present, zero fields | Yes | Yes | Same |
| Encryption: none | Yes | Yes | Same |

## Session-Depth Note (Not a Tool Drift)

Phase A A1 reported the outline as "present but minimal (2 entries)." Phase B B1 reported "substantive (article title, Methods with 29 child entries, Acknowledgements, and 11 figure bookmarks)." Investigation: pypdf 7.3.1 (same version as B1) confirms 2 top-level outline entries but 43 total leaf entries when nested children are traversed. The A1 session did not dig into nested bookmark children. This is a session thoroughness difference, not a pypdf version issue. B1's report is more accurate. Flagged for awareness; no defect action needed, but the analysis checklist could remind sessions to traverse nested outline children.

## veraPDF Failure Summary (B1, for reference)

10 failed rules: 35,696 untagged content items (7.1.3); no StructTreeRoot (7.1.11); no MarkInfo/Marked (6.2.1); no DisplayDocTitle (7.1.10); no PDF/UA identification (5.1); 102 link annotations without Contents/alt (7.18.1.2, 7.18.5.2, 7.18.5.1); 24 annotation pages missing /Tabs S (7.18.3.1); one unmapped glyph on page 7 (7.21.7.1, font Harding-Regular3).

All failures are consistent with the structural finding: the document is completely untagged, so everything downstream of tagging fails.
