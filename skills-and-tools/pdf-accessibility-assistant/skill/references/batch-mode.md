# Governed Batch Mode

Use this reference for a folder, list, or manifest. A prompt about one PDF always uses the interactive workflow. "Improve", "process", "remediate", "batch", "bulk", or "overnight" starts a governed batch improve. "Analyze", "check", "review", or "rehearse" makes no changes. Use the named workflow default when one applies: best-effort for time-sensitive document-delivery queues, balanced for curated collection batches, and conservative for other workflows. Ask only when the action or workflow is ambiguous; never silently invent a policy.

## Non-Negotiables

- One batch policy is selected before processing. Manifest rows may hold or downgrade an item; they may never upgrade it.
- A policy is not person review. Batch outputs remain "assistant-improved and pending review."
- No new write class. Batch reuses Class A/B. Structural surgery remains an Acrobat or source-document handoff.
- No mid-run dependency installation. Missing tools produce a setup report or item hold.
- No invented semantic values. Every proposal needs grounding in the current PDF.
- Never send files or email. Batch produces artifacts for staff delivery.

## Policies

| Policy | Meaning |
|---|---|
| `analysis-only` | Read-only intake, profiles, findings, and proposals. Use for analysis and rehearsal. |
| `conservative` | Unambiguous Tier 1 plus only caption-sufficient visual alternatives and directly grounded link values. Holds supplemented alt text, reading order, table headers, and unresolved groups. |
| `balanced` | Adds selected high-confidence supplemented visual alternatives and verified headings to conservative. Still holds unresolved groups, ambiguous identities, table semantics, and conflicting reading order. |
| `best-effort` | Time-sensitive document-delivery policy when expert review is unavailable before delivery. Produces the best safe candidate available and performs verified Class B string writes. When the two automatic reading-order variants disagree, it uses the disclosed provisional `off` candidate and routes the item to intensive review; other policies continue to hold it. If a visual description cannot be confidently completed, it falls back to the printed caption or an honest unavailable statement. Always creates an accessibility status note for a potentially deliverable PDF. |
| `custom` | A stored JSON allowlist. It may narrow eligibility; it cannot widen Class B. |

Best-effort is one policy, not three submodes. Grounded work, caption fallback, and disclosure are parts of the same policy.

## Standard Commands

Create the batch:

```sh
python3 skill/scripts/batch_intake.py /path/to/pdfs \
  --mode improve --policy best-effort \
  --workflow document-delivery --library-contact "Library document delivery" \
  --output-dir batch-runs/delivery-2026-12-15
```

Rehearsal (`--mode rehearsal --policy analysis-only`) is useful for a new workflow, a new corpus, changed dependencies, or a deliberate no-change check; it is not a required step for every batch. Use `--max-documents` and `--time-budget-minutes` when a run must stop cleanly. Use a CSV or JSON manifest when items need request IDs, priorities, expected titles, expected languages, publisher contacts, or source-document paths.

Process one suitable item at a time:

```sh
python3 skill/scripts/batch_process.py batch-runs/delivery-2026-12-15/batch-manifest.json \
  --item-id ITEM --proposals /path/to/proposals.json \
  --tagged-candidate /path/to/tagged-candidate.pdf
```

For an already-tagged source, omit `--tagged-candidate`. For an untagged source, `batch_process.py` runs `batch_tagging.py`, compares reading-order variants, and uses a selected candidate when the evidence is clear. In best-effort mode, an ambiguous comparison becomes a disclosed provisional `off` candidate; in conservative, balanced, and custom modes, ambiguous layouts are held. An explicitly supplied candidate overrides automatic selection. A changed source checksum invalidates the prior result. Rerunning the same item with the same checksum skips it unless `--force` is used.

Build the final summary and status notes:

```sh
python3 skill/scripts/batch_report.py batch-runs/delivery-2026-12-15/batch-manifest.json
```

## Per-Item Workflow

1. Read the item profile and confirm it is classified `suitable`.
2. Inspect the source. If it has no usable text layer, stop and mark it for OCR or source-document review; do not OCR in an unattended first release. If only some pages lack usable text, process the usable pages and hold OCR-dependent proposals.
3. If the source is untagged, run `scripts/batch_tagging.py`. It compares reading-order variants, selects one when evidence is clear, and returns a hold when evidence is ambiguous unless best-effort mode permits a provisional candidate. An explicitly supplied candidate overrides automatic selection.
4. Build the figure inventory and group nodes into visual units before drafting.
5. Inspect rendered pages or crops. Fill a proposals file only for values grounded in captions, visible labels, surrounding text, or direct visual inspection.
6. Run `batch_process.py` with the selected candidate and proposals.
7. If processing is verified, add the item to the report. If not, leave it quarantined and preserve the logs.
8. Aggregate reports with `batch_report.py`.

## Proposal File

Use this schema for explicitly drafted proposals:

```json
{
  "proposals": [
    {
      "id": "figure-p004-001",
      "kind": "figure_alt",
      "node_id": "p004-fig-001",
      "page": 4,
      "new_alt": "Survival curves show a larger decline in group A than group B after week 6.",
      "proposal_class": "grounded_supplement",
      "confidence": 0.9,
      "grounding": "caption and visible axis labels on page 4"
    }
  ]
}
```

`kind` may be `figure_alt`, `figure_actual_text`, or `annotation_content`. `proposal_class` must be one of `caption_sufficient`, `grounded_supplement`, `link_direct`, or `caption_fallback`. The writer rejects confidence below `0.8`, missing grounding, unknown nodes, figures with no reachable marked content, and categories outside the policy.

For a page with no usable text layer, a proposal is processed only when it has `"ocr_independent": true`, confidence of at least `0.9`, and grounding from direct visual inspection or visible non-text evidence. Other OCR-dependent work is held.

Caption fallback is not a generic placeholder. Use the actual printed caption, or exactly an honest statement such as "Visual description unavailable." Record the fallback reason in the per-document manifest.

## Readiness Tiers

Batch outputs are a review work package, not a pass/fail gate. Each row receives one of these tiers:

| Tier | Meaning |
|---|---|
| `Light-check` | Verified automated writes with no caption fallback, held proposals, provisional reading order, or OCR-dependent pages. |
| `Moderate` | Mostly strong, but has caption fallback, held proposals, or OCR-dependent pages. |
| `Intensive review` | Needs focused human review before use: partial processing, provisional reading order, or a quarantined item for which a verified improved copy was retained. |
| `Blocked` | No usable improved PDF. |

These tiers prioritize review effort. They do not change policy eligibility or certify any document.

## Reports

- Per-document `result.json` records status, policy, source/candidate checksums, reading-order selection status and reason, provisional reading order, Tier 1 changes, Class B changes, rejected proposals, verification, and artifact paths.
- `review-queue.csv` gives one prioritized row per item.
- `batch-summary.md` gives staff the morning view, grouped by readiness tier. The review queue carries the same tier.
- In best-effort mode, every completed, partially completed, or quarantined item with a retained improved PDF receives `accessibility-status-note.txt` for staff review. It says the PDF received automated improvements, is not fully remediated or certified, lists improvements, remaining uncertainty and any pages that still need OCR, discloses a provisional reading-order choice when present, explains how to request an alternative format, and gives library and publisher contact routes when known.

Never describe a batch result as accessible, compliant, approved, or UCSD-approved automated remediation.
