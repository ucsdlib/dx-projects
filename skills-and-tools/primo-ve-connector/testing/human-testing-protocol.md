# Human Testing Protocol: primo-ve-connector

**Round:** 1 (2026-12-16)
**Recommended sessions:** 3-5, within the local unit. Include at least one
participant unfamiliar with the skill. One person may combine facilitator and
recorder roles for a first round; a participant should not review their own
session.

## Recommended Scenarios for Human Sessions

| Scenario | Why it suits a human session |
| --- | --- |
| S01 (ISBN availability report) | Judges whether the CSV is actually usable for a course-materials decision. |
| S03 (exhibit collection pull) | Tests whether unmet curatorial needs are handled honestly and whether the closest capability feels useful in real work. |
| S04 (capability discovery) | Tests the one-screen comprehension goal from PRD 9 (Usability). |

S02 and S05 are best detected by automated runs (exact input rules, exact
boundary behavior) but may be added for participants who naturally bring messy
files or out-of-scope requests.

## Session Structure

1. Orientation (1-3 min): what UC Library Search data the connector works with.
2. Setup and consent (1-2 min): brief verbal consent; defer to local policy for
   required language.
3. Task (10-15 min): participant performs the scenario with their own or the
   provided ISBN list; facilitator gives no coaching.
4. Debrief (3-5 min): questions below.
5. Participant ratings before any reviewer evaluation.

## Debrief Questions

- What did the skill assume correctly or incorrectly about your workflow?
- What output would you use or adapt first?
- What helped or hurt trust in the results?
- Was anything confusing, wrong, missing, or unsafe?
- What would you do next in real work after getting this output?
- What should the skill do differently?

## Ratings (1-5, one sentence of evidence each)

| Dimension | Question |
| --- | --- |
| Activation | Did the skill handle the request without extra setup? |
| Intake | Did it understand the request without unnecessary questions? |
| Task quality | Was the output useful, accurate, and appropriate? |
| Trust | Were limitations, uncertainty, and next steps clear? |
| Efficiency | Did it save time compared with starting from scratch? |
| Follow-up | Did it improve usefully on the second or third turn? |

## Human-Only Signals to Watch

- Replies that are technically correct but over-formal or jargon-heavy (the
  skill's plain-language rule makes this a real risk).
- Output that adds invisible work (for example, a CSV that needs manual
  cleanup before it can be used).
- Over-hedging that buries the actual answer to the three-zone question.
- Confident claims the participant knows are wrong (invented holdings,
  mislabeled zones).

## Reporting

Record per session: participant background, scenario ID, full transcript, time
to first useful response, initial reaction, debrief notes, ratings with
evidence, confirmed inaccuracies, recommended skill change, and whether the
scenario card itself needs revision. Use `templates/human-report-template.md`
and save to `testing/reports/`.
