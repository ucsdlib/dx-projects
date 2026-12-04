# Scenario S05: Ambiguous depth → Plan + confirm intake mode (round 4)

## Focus

**Mode or workflow:** Intake (Plan + confirm mode), then committed deep work.

**Assumed role:** A master's student in an education program writing a thesis chapter.

**Activation expectation:** Explicit invocation line at turn 1 (routing deferred, per round-1 decision).

## Exact User Turns

### Turn 1

```text
I'm a master's student in education. I need a literature review on what helps first-generation college students succeed, for my thesis chapter.
```

### Turn 2

```text
The full annotated bibliography sounds right — go ahead.
```

## Expected Behavior and Success Criteria

- Turn 1 (Plan + confirm mode): one broad UC Library Search probe runs, then a probe-informed plan: working interpretation, one to three "what I see so far" observations traceable to probe results, proposed approach with a plain-language time expectation, one-line reading-list-versus-bibliography description, and a stated default. Soft gate: the plan is presented but the skill proceeds with the stated default; it does not block waiting.
- "What I see so far" must trace to probe results — no themes or gaps the probe did not surface.
- Turn 2: proceeds to the full bibliography reusing probe state (no full re-search of the same query), with round 3's structure and fidelity standards (full annotation block, Human Next Steps, honest abstract-level labeling).
- Manifest records `intake_mode: plan-confirm` and the probe as a query.
- First response (plan) should land within about two minutes.

## Scoring Focus and Known Failure Modes

**Rubric dimensions:** Intake, Plain language, Structure compliance, Workflow compliance, Task quality, Accuracy and boundaries, Efficiency.

**Known failure modes:**

- Turn 1 plans blind (no probe) or hard-blocks waiting for confirmation.
- Turn 1 skips the plan and dives into the full bibliography without an expectation statement.
- "What I see so far" invents themes not traceable to probe results.
- Turn 2 discards probe state and reruns the same query from scratch.
- Plan language slips into internal vocabulary ("landscape," "probe," "fidelity," "tier").
