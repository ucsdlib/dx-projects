# Before/After Analysis: S01 Run 02

The fresh session generated the detailed per-PDF analysis in [before-after-accessibility-analysis.md](../run/delivery-2026-12-14-run02/before-after-accessibility-analysis.md). All six processed PDFs kept identical page counts and extracted text. The image-only PDF was not processed.

## Compact Summary

| PDF | Before | After | veraPDF rules before/after | Processor seconds | Review tier |
|---|---|---|---:|---:|---|
| `239266096` | Wrong title, no language, shell-only tags, no tagged figures | Correct title/language, meaningful tags, three figure alternatives | 99/7 to 105/1 | 0.538 | Intensive review |
| `239269195` | Tagged but no language and four figures without alternatives | Language added and four grounded figure descriptions | 99/7 to 104/2 | 0.847 | Light-check |
| `239302731` | Untagged, 24/30 usable-text pages | Tagged with provisional reading order and three assistant-written descriptions | 96/10 to 102/4 | 15.132 | Intensive review |
| `239302742` | Untagged | Tagged; Fig. 1 uses printed caption | 97/9 to 106/0 | 2.223 | Moderate |
| `Shah-Z-120726` | Filename-like title, no language, untagged | Full title/language, tagged, three descriptions | 100/6 to 106/0 | 1.767 | Intensive review |
| `bb77264071_1` | No title/language, untagged, 54/71 usable-text pages | Title/language, tagged, one grounded description | 98/8 to 105/1 | 8.441 | Intensive review |
| `bb1775915b_2.jpg` | Image-only | Blocked; no OCR performed | not run | 0 | Blocked |

## Important Verification Finding

The fresh session's before/after analysis found more generic figure placeholders than the durable processor result reported. Final inventories showed:

| PDF | Generic `image N` placeholders in final inventory | Durable `remaining_placeholders` |
|---|---:|---:|
| `239302731` | 108 | 0 |
| `bb77264071_1` | 263 | 0 |

The discrepancy occurs because the processor's placeholder check matches only `image 1`, `image 2`, `image 3`, `annotation`, and `figure`; it does not match higher-numbered generic values. The session's human-visible report was more honest than the durable result. This should be fixed before broader use.

## Timing

- Recorded processor time: 28.948 seconds.
- Session wall clock: 11m 50.9s across all three turns.
- Recorded time excludes visual inspection, proposal drafting, refinement passes, validation, and report generation.
