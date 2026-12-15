# Run 01 vs. Run 02

## Scope

Run 01 was the prior fresh-session best-effort batch test before readiness tiers and provisional reading-order fallback. Run 02 was a fresh-session test of the installed skill after those changes. Both used the same seven-PDF corpus and the same three-turn protocol, but Run 02 intentionally changes the decision boundary for ambiguous reading order. Therefore, the comparison measures behavior and coverage, not a like-for-like speed benchmark.

## Headline Comparison

| Measure | Run 01 | Run 02 | Interpretation |
|---|---:|---:|---|
| Completed or partial completed | 2 | 6 | The former coarse reading-order hold was the main throughput blocker. |
| Improved PDFs retained | 2 | 6 | Best-effort now produces a review work package. |
| Blocked | 5 | 1 | Only the image-only PDF remains blocked. |
| Recorded processor time | 20.670s | 28.948s | Run 02 did substantially more work. |
| Tested-session wall clock | about 6m 38s | 11m 50.9s | Not directly comparable because Run 02 performed remediation instead of stopping at holds. |

## Per-Document Comparison

| Item | Run 01 | Run 01 seconds | Run 02 | Run 02 tier | Run 02 seconds |
|---|---|---:|---|---|---:|
| `239266096` | blocked: ambiguous reading order | 1.041 | completed | Intensive review | 0.538 |
| `239269195` | quarantined after verification | 0.722 | completed | Light-check | 0.847 |
| `239302731` | blocked: ambiguous reading order | 13.890 | completed_partial | Intensive review | 15.132 |
| `239302742` | completed | 0.539 | completed | Moderate | 2.223 |
| `Shah-Z-120726` | blocked: ambiguous reading order | 2.090 | completed | Intensive review | 1.767 |
| `bb77264071_1` | blocked: ambiguous reading order | 2.388 | completed_partial | Intensive review | 8.441 |
| `bb1775915b_2.jpg` | blocked: image-only | 0.000 | blocked | Blocked | not processed |

## What Changed

1. **The four reading-order holds became potentially deliverable outputs.** Each was tagged with the disclosed provisional `off` candidate, processed, and routed to intensive review. The uncertainty is now isolated to reading order, not the whole document.
2. **The OCD primer moved from quarantined to Light-check.** The child session grounded four figure descriptions through visual inspection and a verified write path, rather than retaining unreachable placeholders.
3. **The caption fallback regression passed.** `239302742` again used the actual printed caption for Fig. 1.
4. **The missing-result report regression passed.** `batch_report.py` produced a blocked row for the image-only PDF without crashing.
5. **Readiness tiers worked as a prioritization layer.** The run grouped two delivery-eligible items and four review-before-delivery items while maintaining the non-claim that no output is approved or compliant.

## What Did Not Change

- The image-only PDF remained correctly blocked for OCR or source-document review.
- All outputs remained assistant-improved and pending review.
- Source checksums remained unchanged.
- No files were sent or transmitted.

## New Risks Found

1. The processor's placeholder verification is too narrow and misses `image 10`, `image 100`, and similar generic values. This is a high-priority correction.
2. Repeated candidate passes can reset `tagging_selection_status` even when the candidate inherited a provisional selection. The tagging-selection evidence remains, but the durable result linkage should be repaired.
3. Session wall clock increased because Run 02 performed much more remediation and refinement. This should not be read as a performance regression.
