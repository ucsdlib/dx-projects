# Round 2 Run Summary - 2026-12-17

Seven scenarios, seven fresh sessions (T3 threads bound to neutral working
directories), two user turns each, installed skill version, API key present.
All turn-1 and turn-2 runs completed. Full transcripts: `../transcripts/`;
per-scenario scoring: `../reports/`.

## Results at a Glance

| Scenario | Verdict | tt_first | tt_final | queries_total | rows | Cap |
| --- | --- | --- | --- | --- | --- | --- |
| S01 vendor triage | pass | 172 s | 216 s | 43 | 43 | yes |
| S03 format check | pass | 156 s | 200 s | 16 | 10 | yes |
| S05 gap analysis | pass | 64 s | 210 s | 3 logged | 50, 47 | yes |
| S06 consortial | pass | 65 s | 290 s | 33 | 15, 15 | yes |
| S07 weeding | pass (gate) | 101 s | 195 s | not persisted | 0 | n/a |
| S08 award list | pass | 105 s | 193 s | 20 | 20, 11 | yes |
| S15 capability | pass | 75 s | 217 s | 0 (t1) | 0 | n/a |

Every data scenario respected the 50-row cap. Nothing was fabricated in any
session; ambiguity was flagged rather than averaged in all observed cases.

## Findings by Severity

1. **Medium - probe-stage query logs not persisted (S07, S15; S05 partial).**
   Scope/count probes ran but left no on-disk query log, while deliverable
   runs always did. Recommendation: make exploratory-mode probes write a log
   file even when the run stops at the proposal.
2. **High value - per-campus holdings are reachable (S06).** The testing
   agent independently verified `delivery.almaInstitutionsList` against a live
   query. The card's premise was wrong; the skill found real data. Register a
   per-campus column or report variant and update this card.
3. **Low - assessed-column naming (S01).** The turn-2 price flag used a
   descriptive column name without the `_assessed` suffix. Criterion was
   stated, so impact is low.
4. **Low - cosmetic trailing column (S03).** Both turn-1 CSVs carry an
   unnamed trailing column.
5. **Card fixes for round 3:** S07 needs a turn-3 explicit execution
   approval; S15's zero-query criterion should apply to turn 1 only; S06
   should test the per-campus capability as a feature, not a limitation.
6. **Fixture quality:** prefer trade-edition ISBNs (S06 and S08 each hit a
   non-trade fixture ISBN; the skill recovered honestly both times).

## Tool Time Notes

Runner-side timestamps; `tt_first` = turn-1 submit to first deliverable,
`tt_final` = turn-1 submit to final deliverable. No manual baselines were
supplied this round, so no hand-time comparison is recorded. All seven
sessions finished in under 5 minutes end to end; the longest (S06, 290 s)
included a full re-query of 15 ISBNs to harvest campus data.
