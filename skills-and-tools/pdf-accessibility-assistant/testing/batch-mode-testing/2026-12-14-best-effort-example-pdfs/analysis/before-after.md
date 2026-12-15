# Before/After Analysis: S01 Batch Best-Effort Test

## Scope

Two PDFs received writes in the fresh-session batch run. The remaining five PDFs were correctly held, blocked, or quarantined. All files remained local and no output was sent.

## 239302742 — *Pyruvate leaves its mark on chromatin*

**Status after run:** completed and delivery-eligible with status note.

| Aspect | Before | After |
|---|---|---|
| Structure | Untagged; no structure tree | Tagged structure tree from the selected reading-order candidate |
| Document metadata | No language; title not displayed | Tagged claim, title display, tab order, and PDF/UA-1 identification metadata added |
| Figures | One image with no alternative text | Fig. 1 has the actual printed caption as alternative text |
| Caption handling | No alternative text | Caption-sufficient proposal, confidence 0.95 |
| Page text | Reference text layer | Unchanged on all 3 pages |
| veraPDF PDF/UA-1 | 97 rules passed / 9 failed; 660 failed checks | 106 rules passed / 0 failed |
| Item processing time | Not applicable | 0.539 seconds |

## 239269195 — OCD Disease Primer poster

**Status after run:** processed but quarantined; do not deliver.

| Aspect | Before | After |
|---|---|---|
| Structure | Tagged with a meaningful but custom-roled tree | Retained; no verified write path for three form-bound figures |
| Document metadata | Title not displayed; no PDF/UA-1 identification | Title display and PDF/UA-1 identification metadata added |
| Figures | Four figure nodes without alternative text | Page-level figure received honest fallback; three form-bound figures remain unaddressed |
| Caption handling | No alternative text | Honest fallback: "Visual description unavailable." |
| Page text | Reference text layer | Unchanged |
| veraPDF PDF/UA-1 | 99 rules passed / 7 failed; 3,274 failed checks | 101 rules passed / 5 failed; 3,271 failed checks |
| Item processing time | Not applicable | 0.722 seconds |

## Held Or Quarantined Items

| Item | Status | Reason |
|---|---|---|
| `239266096.pdf` | blocked | Reading-order variants disagree on a single-column or unknown-layout page |
| `239302731.pdf` | blocked | Reading-order variants disagree on a single-column or unknown-layout page |
| `Shah Z 120726.pdf` | blocked | Reading-order variants disagree on a single-column or unknown-layout page |
| `bb77264071_1.pdf` | blocked | Reading-order variants disagree on a single-column or unknown-layout page |
| `bb1775915b_2.jpg.pdf` | blocked | Image-only; requires OCR or source-document review |

## Timing

The report records `batch_process.py` elapsed time per item:

| Item | Seconds |
|---|---:|
| `239266096` | 1.041 |
| `239269195` | 0.722 |
| `239302731` | 13.890 |
| `239302742` | 0.539 |
| `Shah-Z-120726` | 2.090 |
| `bb1775915b_2.jpg` | 0.000 |
| `bb77264071_1` | 2.388 |
| **Total recorded item processing** | **20.670** |

This does **not** include intake, visual inspection, proposal drafting, reporting, or the reading-order comparison runs performed before each item entered `batch_process.py`. The tested session separately estimated the tagging comparison at roughly 15 seconds per untagged document. Turn-level wall clock was approximately 5m 43s for turn 1, 35s for turn 2, and 20s for turn 3.
