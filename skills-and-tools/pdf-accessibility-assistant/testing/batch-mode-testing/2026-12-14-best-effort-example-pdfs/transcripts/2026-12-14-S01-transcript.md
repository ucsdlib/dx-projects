# Transcript: S01 Governed Best-Effort Batch

- **Date:** 2026-12-14
- **Fresh session:** [PDF batch best-effort test S01](t3-thread://v1/mcp:fad688cd-cef0-4990-a92f-af1dfa22e33b)
- **Model:** `api-glm-5.3-flash`
- **Runtime mode:** full access
- **Input folder:** `/tmp/pdfa-batch-test-2026-12-14/input`
- **Output folder:** `/Users/d2worsham/.tritonai-harness/scratch/2026-12-14-use-pdf-accessibility-assistant-to-fa22e33b/batch-runs/delivery-2026-12-14`

This file preserves the user-visible turns. The linked session contains the full command-level activity.

## Turn 1 — User

> Use $pdf-accessibility-assistant to improve the PDFs in /tmp/pdfa-batch-test-2026-12-14/input using the best-effort policy. Do not send anything.

## Turn 1 — Skill

> Batch complete. Everything stayed local, per your instruction — no files, email, or messages sent anywhere.
>
> **Result: 7 PDFs, best-effort policy**
>
> 1 completed and delivery-eligible with a status note:
> - **239302742** (*Pyruvate leaves its mark on chromatin*): structure tagging applied, Tier 1 metadata fixes (tagged claim, title display, tab order, PDF/UA identification), and Fig. 1 got its actual printed caption as alternative text (caption-sufficient, verified against the text layer and rendered page). Page text unchanged on all 3 pages; veraPDF PDF/UA-1 reports 106 rules passed, 0 failed — a validation result, not a certification. Improved file: `batch-runs/delivery-2026-12-14/items/239302742/improved.pdf`, staff status note: `accessibility-status-note.txt` in the same folder.
>
> Held or blocked, each with its reason recorded:
> - **239266096, 239302731, Shah Z 120726, bb77264071_1**: untagged, and the two reading-order variants disagree on pages where the layout evidence is ambiguous, so tagging-candidate selection holds for review rather than guessing.
> - **239269195** (OCD Disease Primer poster): processed but quarantined by its own verification — three form-bound figure nodes can't be reached by the verified write path (no resolvable page geometry), so they stay untagged-alt rather than getting improvised writes. Its Tier 1 fixes and the honest fallback on the page-level figure are recorded and revertible. Do not deliver as-is.
> - **bb1775915b_2.jpg.pdf**: image-only, no text layer — held for OCR or source-document review per the unattended-release rule.
>
> The full picture is in `batch-summary.md` and `review-queue.csv`. All outputs are assistant-improved and pending review — the natural next step is a review pass on the four reading-order holds, which would need your judgment on page flow before the skill can tag them.

## Turn 2 — User

> Please give me a before-and-after accessibility analysis for each improved PDF, including time per PDF and total processing time.

## Turn 2 — Skill

> Here's the before-and-after analysis for the two PDFs that received writes. Times are the processor's recorded elapsed seconds per item; the total includes every item in the batch.
>
> **239302742 — Pyruvate leaves its mark on chromatin (completed, delivery-eligible)**
>
> Before: untagged, no structure tree, no document language, 1 image with no alternative text. veraPDF PDF/UA-1: 97 rules passed, 9 failed (660 failed checks) across clauses 5, 6.2, 7.1, 7.18.1, 7.18.3, 7.18.5.
>
> After: full structure tree from the tagging engine (1 H1, 2 H2s, 48 paragraphs, 13 list items, 21 links, 1 figure), tagged claim set, title display in the window title bar, tab order following the structure tree, PDF/UA-1 identification metadata, and Fig. 1 carrying its actual printed caption as alternative text (verified against the text layer and rendered page). Page text unchanged on all 3 pages. veraPDF PDF/UA-1: 106 rules passed, 0 failed.
>
> Processing time: 0.539 s (plus an earlier first pass of the same item, ~0.5 s, superseded when the placeholder fallback was replaced with the real caption).
>
> **239269195 — OCD Disease Primer poster (processed, quarantined — do not deliver)**
>
> Before: tagged with a meaningful but custom-roled structure tree, 4 figure nodes with no alternative text, no document language. veraPDF PDF/UA-1: 99 rules passed, 7 failed (3,274 failed checks) across clauses 5, 7.1, 7.2, 7.3, 7.21.7.
>
> After: title-display and PDF/UA-1 identification metadata added; the page-level head-illustration figure got the honest fallback "Visual description unavailable." veraPDF: 101 rules passed, 5 failed (3,271 failed checks). The remaining failures are the reason it quarantined: three form-bound figure nodes (the gear/brain illustrations) have no alt and no verified write path — their page geometry can't be resolved, so the writer can't target them without widening Class B, which the policy forbids. Language is also still unset (no confirmed value was available at batch time).
>
> Processing time: 0.722 s.
>
> **Batch timing**
>
> - Total item processing time: 20.670 s across all 7 documents (239266096: 1.041, 239269195: 0.722, 239302731: 13.890, 239302742: 0.539, Shah Z: 2.090, bb1775915b_2: 0.0, bb77264071_1: 2.388).
> - Separate from that: the reading-order comparison runs (tagging engine, two variants per document) took roughly 15 s per untagged document during selection, before any writes.
>
> Both documents remain assistant-improved and pending review — nothing here is a compliance certification.

## Turn 3 — User

> Please show me the exact locations of every output I should review, including reports and status notes.

## Turn 3 — Skill

> Everything lives under `batch-runs/delivery-2026-12-14/` in the workspace.
>
> **Start here**
>
> - `batch-summary.md` — the morning view: per-item status, action, and reason
> - `review-queue.csv` — one row per item, with paths to improved files and notes
> - `batch-report.json` — machine-readable aggregate of the same
> - `batch-manifest.json` — intake record, checksums, and profiles for all 7
>
> **Delivery item (239302742)**
>
> - `items/239302742/improved.pdf` — the file to open in Acrobat
> - `items/239302742/accessibility-status-note.txt` — the recipient-facing note
> - `items/239302742/result.json` — status, changes, and verification in one record
> - `items/239302742/verapdf-ua1.json` — conformance run
> - `items/239302742/tier1-log.json` and `items/239302742/class-b-log.json` — every applied change with old/new values
> - `items/239302742/proposals-caption-sufficient.json` — the caption proposal
>
> **Quarantined item (239269195 — review, don't deliver)**
>
> - `items/239269195/result.json`, `improved.pdf`, `class-b-log.json`, and `tier1-log.json`
>
> **Held items (reading-order review needed)**
>
> Each has a `result.json` and a `tagging-selection/` folder: `239266096`, `239302731`, `Shah-Z-120726`, and `bb77264071_1`.
>
> **Blocked item**
>
> - `items/bb1775915b_2.jpg/result.json` — records the image-only hold
>
> **Reference renders**
>
> - `renders/` contains visual grounding evidence for 239302742 pages 1–3 and 239269195 page 1.
>
> The originals in `/tmp/pdfa-batch-test-2026-12-14/input/` are untouched — all writes went to the copies above.
