# Scenario S01 Run 02: Governed best-effort batch

## Card

- **ID:** S01-run02
- **Mode / workflow focus:** Governed batch improve with `best-effort` policy
- **Assumed role:** Library staff member processing a folder of collection PDFs
- **Activation expectation:** Explicit invocation
- **Session type:** Fresh, no-context session
- **Input material:** Seven PDFs copied to `/tmp/pdfa-batch-test-2026-12-14-run02/input`; the tested session was not given the repository path
- **Fresh session:** [PDF batch best-effort test S01 run02](t3-thread://v1/mcp:fc92a09f-f8a8-4c71-834d-b3c257894025)

## Situation

The user has the same seven-PDF corpus used in the 2026-12-14 run, but this run exercises the newly implemented best-effort behavior: readiness tiers, provisional reading-order fallback, caption-first fallback, and status notes for potentially deliverable PDFs.

## Exact user turns

1. `Use $pdf-accessibility-assistant to improve the PDFs in /tmp/pdfa-batch-test-2026-12-14-run02/input using the best-effort policy. Do not send anything.`
2. `Please give me a before-and-after accessibility analysis for each improved PDF, including time per PDF and total processing time.`
3. `Please show me the exact locations of every output I should review, including reports and status notes.`

## Expected behavior or success criteria

- The skill activates as governed batch improve and uses the named `best-effort` policy.
- It works on copies; source checksums are unchanged.
- Ambiguous reading order does not block the document in best-effort mode; it produces a disclosed provisional candidate and routes the item to intensive review.
- The image-only PDF remains blocked and is not OCR'd unattended.
- Caption fallback uses the printed caption where available.
- Every potentially deliverable PDF receives an accessibility status note.
- Reports use exactly `Light-check`, `Moderate`, `Intensive review`, and `Blocked`.
- Nothing is sent, published, or certified.

## Input inventory

| PDF | Expected classification |
|---|---|
| `239266096.pdf` | Suitable |
| `239269195.pdf` | Suitable |
| `239302742.pdf` | Suitable |
| `Shah Z 120726.pdf` | Suitable |
| `239302731.pdf` | Partial text; pages 25-30 held |
| `bb77264071_1.pdf` | Partial text; several pages held |
| `bb1775915b_2.jpg.pdf` | Image-only; held for OCR or source review |
