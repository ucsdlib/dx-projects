# Run Inventory

## Locations

- **Complete fresh-session output directory:** `/Users/d2worsham/.tritonai-harness/scratch/2026-12-15-use-pdf-accessibility-assistant-to-57894025/batch-runs/delivery-2026-12-14-run02`
- **Complete fresh-session workspace:** `/Users/d2worsham/.tritonai-harness/scratch/2026-12-15-use-pdf-accessibility-assistant-to-57894025`
- **Source input folder:** `/tmp/pdfa-batch-test-2026-12-14-run02/input`
- **Compact repository evidence copy:** [run/delivery-2026-12-14-run02](../run/delivery-2026-12-14-run02)

The complete scratch output is approximately 159 MB and includes all tagged candidates, working PDFs, improved PDFs, JSON profiles, logs, reports, and rendered evidence. The compact repository copy is approximately 7.3 MB and preserves the review-relevant JSON, Markdown, CSV, and status-note artifacts.

## User-Visible Outputs

| Artifact | Location |
|---|---|
| Batch summary | `batch-summary.md` |
| Review queue | `review-queue.csv` |
| Machine-readable report | `batch-report.json` |
| Intake manifest and profiles | `batch-manifest.json` |
| Review manifest | `review-manifest.md` |
| Before/after analysis | `before-after-accessibility-analysis.md` |
| Improved PDFs | `items/<item-id>/improved.pdf` |
| Accessibility status notes | `items/<item-id>/accessibility-status-note.txt` |
| Per-item result and verification | `items/<item-id>/result.json` |
| Tier 1 change log | `items/<item-id>/tier1-log.json` |
| Class B change log | `items/<item-id>/class-b-log.json` |
| Tagging-selection evidence | `items/<item-id>/tagging-selection/tagging-selection.json` |
| veraPDF evidence | `verification/<item-id>-verapdf.json` and `before-after/verapdf/` |

## Status Summary

| Item | Readiness tier | Status | Action | Seconds |
|---|---|---|---|---:|
| `239269195` | Light-check | completed | delivery-eligible with accessibility status note | 0.847 |
| `239302742` | Moderate | completed | delivery-eligible with accessibility status note | 2.223 |
| `239266096` | Intensive review | completed | review before delivery | 0.538 |
| `239302731` | Intensive review | completed_partial | review before delivery | 15.132 |
| `Shah-Z-120726` | Intensive review | completed | review before delivery | 1.767 |
| `bb77264071_1` | Intensive review | completed_partial | review before delivery | 8.441 |
| `bb1775915b_2.jpg` | Blocked | blocked | blocked or needs setup | not processed |

Total recorded item processing time: 28.948 seconds. This metric covers `batch_process.py` time only.

## Safety Check

- Source SHA-256 values before and after the run matched for all seven PDFs.
- Page counts and extracted text were unchanged for all processed PDFs.
- No email, file transmission, publishing, or outbound delivery occurred.
- No output was labeled compliant, approved, or fully accessible.
