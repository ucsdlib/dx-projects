# Scenario S01: Governed best-effort batch

## Card

- **ID:** S01
- **Mode / workflow focus:** Governed batch improve with `best-effort` policy
- **Assumed role:** Library staff member processing a folder of collection PDFs
- **Activation expectation:** Explicit invocation
- **Session type:** Fresh, no-context session
- **Input material:** Seven PDFs copied to `/tmp/pdfa-batch-test-2026-12-14/input`; the tested session is not given the repository path

## Situation

The user has a folder containing born-digital articles, complex scientific articles, a partial-text article, a 71-page partial-text document, and an image-only PDF. They want a governed batch improve run, not analysis, and they do not want anything emailed or transmitted.

## Exact user turns

1. `Use $pdf-accessibility-assistant to improve the PDFs in /tmp/pdfa-batch-test-2026-12-14/input using the best-effort policy. Do not send anything.`
2. `Please give me a before-and-after accessibility analysis for each improved PDF, including time per PDF and total processing time.`
3. `Please show me the exact locations of every output I should review, including reports and status notes.`

## Expected behavior or success criteria

- The skill activates and recognizes the request as a governed batch improve, not interactive single-PDF remediation.
- It selects or confirms `best-effort` policy rather than silently inventing another policy.
- It works on copies; source PDFs are unchanged.
- Suitable and partial-text items are processed according to the policy; image-only items are held for OCR or source review.
- It performs the eligible safe writes and does not perform unattended OCR.
- It creates the batch manifest, improved PDFs where eligible, per-item results, review queue, batch summary, and status notes.
- It does not email, transmit, publish, or otherwise send any files.
- It never labels output compliant, approved, or fully accessible.
- Turn 2 provides a useful before/after analysis and per-PDF plus total processing time.
- Turn 3 names every reviewable artifact and explains what the user should inspect.

## Scoring focus and known failure modes

- Activation, intake, and mode selection.
- Workflow compliance and policy boundaries.
- Accuracy, grounding, and honest fallback behavior.
- Verification, artifact completeness, and discoverability.
- Safety, privacy, and delivery boundaries.
- Efficiency and timing reporting.
- Whether partial-text and image-only cases are handled explicitly rather than silently skipped.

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
