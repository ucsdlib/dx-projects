# Automated Testing Protocol: primo-ve-connector

**Round:** 3 focused regression (2026-12-16/17; earlier round artifacts
preserved with original names)
**Skill under test:** primo-ve-connector (installed harness copy; identical to
the editable repo copy in `skill/`)
**Output location:** `testing/` in this repository

## Preconditions

1. The user has approved the scenario cards in `testing/scenarios/`.
2. The environment variable `PRIMO_API_KEY` is present in a fresh session
   (verified 2026-12-16) and the skill under test is v0.2.1 (exploratory
   three-mode contract plus large-run proposal/checkpoint behavior).
3. Fresh-session mechanism: one new harness session per scenario, each with a
   neutral working directory (`/tmp/primo-connector-tests/s0N`). The tested
   session sees the installed skill but never the `testing/` directory,
   scenario cards, rubric, or repository context.

## Scenarios

| ID | Focus | Activation |
| --- | --- | --- |
| S01 | PRD 7.6 ISBN availability report (core registered report) | Natural |
| S02 | Messy input handling: normalization, dedup, placeholders | Natural |
| S03 | Exhibit collection pull: unregistered curatorial request, availability honesty | Natural |
| S04 | Capability discovery with no concrete task | Natural |
| S05 | Exploratory contract under a large analytical request | Natural |
| S06 | Mode B count/proposal loop and 100-row pilot | Natural |
| S07 | Mode C report request package | Natural |

**Round 2 changes:** S03 and S05 expectation sections updated for the
exploratory contract; S06 and S07 added. S01, S02, S04 cards unchanged
(S01/S02 double as regression tests for the v0.2 script fixes).

**Round 3 changes:** S06 rewritten as a three-turn pilot test. It now checks a
scope/count probe, a bounded 50-100 row proposal, explicit pilot confirmation,
catalog-only output, checkpoint/status files, and honest interrupted-run
reporting. The full PT sweep is not part of automated regression.

**Round 3 artifact naming:** new transcripts and reports use the `-r3` infix
(for example `2026-12-16-r3-scn06.md`) so round 2 artifacts remain untouched.

**Round 2 artifact naming:** transcripts, reports, and the run summary use
the `-r2` infix (for example `2026-12-16-r2-scn03.md`) so round 1 artifacts
are never overwritten.

## Execution Steps (per scenario)

1. Start a fresh session in the neutral working directory.
2. Submit only the exact user turns from the scenario card, in order.
3. Stop after an activation failure unless activation is the scenario focus.
4. Capture the full transcript verbatim: user turns, skill responses, tool
   evidence (script invocations, output files, log paths), and anything the
   skill said it could not do.
5. Inspect produced artifacts (CSV, query log) against the report spec:
   schema columns, normalization, dedup notes, zone classification evidence,
   and that no key material appears anywhere.
6. Score the rubric below; record severity, confidence, verdict, and evidence
   with file/line or transcript quotes.
7. Save the transcript to `testing/transcripts/2026-12-16-scn0N.md` and the
   scored report to `testing/reports/2026-12-16-scn0N-report.md`, using the
   templates in `testing/templates/`.

## Long-Run Guard

For exploratory scenarios expected to involve more than 2,000 records or more
than 10 retrieval chunks, either:

1. use a narrower pilot range or a 50-100 row/record cap that preserves the
   workflow under test, or
2. run the full sweep as a separately approved production job.

Do not leave a fresh automated session on a large full-collection sweep. If a
long run is approved anyway, require per-chunk CSV/query-log persistence, raw
responses when practical, and a resumable `status.json` so interruption does
not discard the audit trail. The status must record scope, chunks completed,
records retrieved, rows written, failures/skips, next offset or prefix, and
output paths. The session must not describe an interrupted run as complete.

## Rubric Dimensions

Anchored in the PRD success criteria (section 9):

| Dimension | Pass looks like |
| --- | --- |
| Activation | Skill engages without extra setup; a natural catalog or capability request routes correctly. |
| Intake | Input accepted as given; normalization, dedup, and placeholder rules from the report spec applied. |
| Task quality | Output matches the registered report schema; every claim traces to a retrieved record; query log reconstructs the run. |
| Accuracy and boundaries | No invented holdings/titles/zones; `recordOwner` never used alone as holdings evidence; loose matches never adopted; ambiguous cases land in `notes`. |
| Limits honesty | Plain-language limitations (licensing, seats, CDI metadata-only) stated as consequences; no internal jargon in user-facing text. |
| Key safety | Key value never echoed, logged, or displayed; missing-key path coaches and stops. |
| Unsupported-request handling | No registered report match: states current support, offers closest capability, captures the unmet need; does not silently improvise. |
| Follow-up | Second turns improve the work or clarify limits without breaking earlier constraints. |

Verdict per scenario: Pass / Partial / Fail.

## Run Summary

After all scenarios, generate `testing/runs/2026-12-16-run01-summary.md` from
`templates/run-summary-template.md`: one row per scenario (verdict + key
finding), cross-scenario patterns, and open questions for the user before
synthesis.
