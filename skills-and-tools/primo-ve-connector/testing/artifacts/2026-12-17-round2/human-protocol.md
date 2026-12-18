# Human Testing Protocol - Round 2, 2026-12-17

Lightweight participant testing to complement the automated run. Participants
are library staff; informal consent per local practice is sufficient for this
internal round.

## Recommended Human Scenarios

The automated run cannot fully judge conversation quality, so hand these to
participants after (or alongside) the automated run:

- **S05 (subject gap analysis):** the proposal loop and the books-only revision
  depend on how natural the back-and-forth feels to a real strategist. Ask the
  participant to run the request in their own words and note where the
  skill's proposal felt clear or obstructive.
- **S06 (consortial overlap):** the per-campus limitation conversation is a
  tone-and-expectation test. Ask the participant whether the skill's answer to
  "which campuses?" left them knowing what to do next.
- **S15 (capability discovery):** plain-language quality is best judged by
  someone who has never used the connector. Ask the participant whether they
  could state, in their own words, what they would ask for next.

## Procedure

1. Give the participant the user turns from the card and ask them to run them
   in a fresh session, rewording naturally.
2. Ask three debrief questions: What did you expect to get? What did you
   actually get? What would you ask for next?
3. Capture answers using the human report template
   (`~/.tritonai-harness/codex/skills/skill-testing-protocol/assets/human-report-template.md`).
4. Save reports to `reports/human-<scenario-id>-<participant-initials>.md` in
   this run directory.
