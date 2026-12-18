# Automated Testing Protocol - Round 2, 2026-12-17

## Skill Under Test

primo-ve-connector, installed version at
`~/.tritonai-harness/codex/skills/primo-ve-connector/`. Editable repo copy at
`/Users/d2worsham/Code/dx-projects/skills-and-tools/primo-ve-connector/`.
Findings are framed as a handoff report to the skill developer.

## Scenarios

S01, S03, S05, S06, S07, S08, S15 (see `scenarios/`). S07 uses the
strategist-supplied weeding rule: (superseded editions OR held in both print
and electronic) AND published before 2000.

Every data scenario caps output at 50 records/rows; this cap is part of each
user turn and is itself under test.

## Fresh-Session Execution

For each scenario:

1. Start a fresh session (new T3 thread) with a neutral working directory
   (e.g. `/tmp/primo-round2/s01`). The tested session never sees the skill
   repository, scenario cards, or rubrics.
Before turn 1, copy the card's fixture file (if any) into the session's
working directory under the filename used in the turn (e.g.
`vendor-offer.csv` for S01).

2. Submit only the exact user turns from the card, in order, waiting for each
   response to complete.
3. Stop after an activation failure unless activation is the focus (S15 is the
   activation-and-restraint focus).
4. Capture the full transcript verbatim, including file-loading and tool
   evidence and any unavailable signals.
5. Score against the card's criteria; record severity, confidence, verdict,
   and evidence in the scenario report.
6. Save transcript to `transcripts/` and report to `reports/` in this run
   directory.

The connector requires `PRIMO_API_KEY` in the tested session's environment.
Confirm presence (never the value) before starting each data scenario. If the
key is missing or rejected, record the key-coaching behavior as part of the
result rather than a test failure.

## Tool Time on Task

Instrumentation is runner-side plus the skill's own mandatory query log.

Metrics per scenario:

| Metric | Definition | Source |
| --- | --- | --- |
| `tt_first` | Wall-clock from turn-1 submission to first substantive response | runner timestamps |
| `tt_final` | Wall-clock from turn-1 submission to final deliverable (file + summary) | runner timestamps |
| `tt_total` | Wall-clock across all turns | runner timestamps |
| `queries_total` | Catalog queries issued by the tested session | skill's own query log |
| `queries_to_first` | Queries issued before the first substantive response | query log timestamps |
| `rows_delivered` | Data rows in the delivered file | output file |
| `cap_respected` | rows_delivered <= 50 | output file |

Procedure:

1. Record a timestamp when each user turn is submitted and when the response
   (including any file delivery) completes.
2. After each data scenario, read the query log the skill produced and count
   queries with their timestamps.
3. For S15, record that `queries_total` is expected to be 0; any query is a
   restraint failure as well as a tool-time anomaly.
4. Include the metric table in each scenario report and in the run summary.
5. Optional context: manual baseline estimates supplied by the user (e.g.
   "checking a 45-ISBN list by hand takes about N minutes") recorded next to
   `tt_final` for the same scenario. Estimates are labeled as estimates.

## Reporting

- Per scenario: `reports/2026-12-17-<scenario-id>-report.md` using the
  automated report template, plus the tool-time table above.
- Run summary: `runs/2026-12-17-round2-summary.md` using the run summary
  template, with a combined tool-time table across scenarios.
- Transcripts: `transcripts/2026-12-17-<scenario-id>.md`.
