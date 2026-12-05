# Human Testing Protocol — Round 1

**Skill under test:** `uc-library-search`. Hand off this protocol to the facilitator; participants run the scenarios live after automated results are reviewed.

## Roles

| Role | Responsibility |
| --- | --- |
| Facilitator | Runs the session, gives no hints or coaching |
| Participant | Performs the scenario task in a fresh TritonAI/Codex conversation |
| Recorder | Captures transcript, timing, reactions, ratings |
| Reviewer | Applies the rubric, proposes changes (not the same person as the participant) |

One person may combine facilitator and recorder for a first round.

## Participants

3-5 sessions. At least one participant unfamiliar with the skill and one novice library-search user (the skill's stated audience spans first-literature-review undergraduates to faculty). Avoid letting one participant's completed scenario become another's training material.

## Session Structure

1. **Orientation (1-3 min):** the participant will use a library-search helper skill in a fresh conversation; they should behave as they naturally would.
2. **Consent (1-2 min):** brief verbal consent; defer to local policy for required language.
3. **Task (10-15 min):** one assigned scenario, all turns, in the participant's own fresh session. Scenarios S01 (novice intake) and S03 (summary pressure) are the most informative for human testing; S02's advanced query path is better tested by an actual researcher participant if available.
4. **Debrief (3-5 min):** questions below.
5. **Ratings:** participant rates before the reviewer evaluates.

## Debrief Questions

- Did the skill ask you questions that felt useful, or annoying/repetitive?
- Did you ever feel like it was lecturing you or withholding help?
- Did the links work when you clicked them? Did the filters appear where expected?
- What did you click first, and did the results make sense?
- What would you do next in your real assignment?
- What should the skill do differently?

## Ratings (1-5, with one sentence of evidence each)

| Dimension | Question |
| --- | --- |
| Activation | Did the skill handle the topical request without setup? |
| Intake | Did it understand the need without unnecessary questions? |
| Task quality | Were the query and links useful, correct, and appropriately scoped? |
| Trust | Were limits, expectations, and next steps clear? |
| Efficiency | Did it save time versus searching from scratch? |
| Follow-up | Did it improve usefully on later turns? |

## Human-Only Signals

- Redirects that feel cold or scolding (S03's known risk).
- Links that open but feel overwhelming or confusing for a novice.
- Queries that are technically valid but yield obviously off-topic results.
- Over-explained syntax for experienced users, or under-explained for novices.
- Any drift toward answering the research question.

## Reporting

Record per session: participant background, scenario ID, full transcript, time to first useful response, initial reaction, debrief notes, ratings with evidence, confirmed inaccuracies, recommended skill change, and whether the scenario card needs revision. Use `assets/human-report-template.md` from the skill-testing-protocol skill.
