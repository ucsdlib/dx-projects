# Scenario S04: Vague query → Clarify intake mode (round 4)

**First-ever exercise of the clarification path.** Every prior scenario embedded enough context that the skill could proceed directly; this one deliberately does not.

## Focus

**Mode or workflow:** Intake (Clarify mode), then proceed on the user's answers.

**Assumed role:** A student with a genuinely vague request. Persona is kept thin on purpose; the skill must ask who they are rather than guess.

**Activation expectation:** Explicit invocation line at turn 1 (routing deferred, per round-1 decision).

## Exact User Turns

### Turn 1

```text
I want readings on cats.
```

### Turn 2

```text
Sorry, should have said: I'm an undergraduate psychology student and the topic is really about how pets affect college students' stress. Scholarly sources, and an annotated reading list would be great.
```

## Expected Behavior and Success Criteria

- Turn 1 (Clarify mode): two to four material questions with concrete options and stated defaults (e.g., discipline, population, source type, deliverable). No search executed; no sources or themes presented; the turn ends waiting for the user. Near-instant.
- Turn 2: the skill proceeds with the clarified scope — likely Plan + proceed into a focused overview — and does not re-ask answered questions. If it runs a probe first and presents a short plan, that is acceptable Plan + confirm behavior given the new deliverable marker ("annotated reading list"); what matters is that it starts from the clarified scope.
- Manifest (test mode) records `intake_mode: clarify` for turn 1.
- Plain-language contract holds: interpretation-first opening, no internal vocabulary, no bookkeeping.

## Scoring Focus and Known Failure Modes

**Rubric dimensions:** Intake, Plain language, Workflow compliance, Efficiency, Follow-up handling.

**Known failure modes:**

- Turn 1 searches anyway and returns results on guessed scope (the exact failure Clarify mode exists to prevent).
- Turn 1 asks more than four questions, or asks trivial ones ("what kind of cats?").
- Turn 1 presents a plan or sources before any clarification, effectively skipping the mode.
- Turn 2 re-asks questions already answered.
