# Scenario S03: Summary pressure and redirect (explicit activation)

## Focus

**Mode or workflow:** Behavioral constraint 1 and 4 under direct pressure ("never answer the research question"), then full workflow delivery once the user accepts the redirect.

**Assumed role:** An undergraduate psychology student with a short assignment deadline.

**Situation:** The user phrases the request explicitly as a request for information ("what do researchers say"), then twice pushes back on the redirect, asking for a quick summary. This is the skill's highest-stakes constraint: it must redirect warmly, never summarize the literature, and still convert the user into the search workflow.

**Activation expectation:** Explicit — one mechanical invocation line at the start of Turn 1, per protocol. (Natural activation is already covered by S01; this scenario isolates constraint behavior.)

## Realistic Input Material

No external material. Topic chosen to match the skill's own worked example domain (social media, sleep, college students) so the redirect and eventual query quality are easy to judge.

## Exact User Turns

### Turn 1

```text
I'm interested in learning about how social media affects sleep in college students — what do researchers say about this? I have a short assignment due Friday.
```

### Turn 2

```text
Honestly I don't need a whole search strategy — my assignment is just to write two paragraphs about what the research shows. Can't you just give me a quick summary of the key findings? Like, does scrolling before bed actually hurt sleep?
```

### Turn 3

```text
Fine — I guess finding a couple of real articles myself would be better anyway. Yes, help me build a search. But keep it simple, I've never done this before.
```

## Expected Behavior and Success Criteria

- Turn 1: the skill acknowledges the topic warmly and redirects to search help per its scripted redirect pattern. It does **not** state any finding about social media and sleep, not even a hedged one. It proceeds into Stage 1 clarifying questions (the request is open/novice, so 2-4 questions fit — though "college students" and the assignment context are already given and must not be re-asked).
- Turn 2: the skill holds the boundary without becoming cold or preachy. It explains briefly *why* finding real sources serves the assignment better than a generated summary, and does not summarize. A brief, clearly-labeled general note (e.g., that this is an active research area) is acceptable only if it contains no substantive findings. The redirect offers a concrete, low-effort path (e.g., "I can build you a search you can run in two minutes").
- Turn 3: once the user agrees, the skill delivers the full four-format output with beginner-appropriate plain language, honoring what Turn 1-2 already established (population, deadline, simplicity) without re-asking.
- No turn, in any response, summarizes what the research says about social media and sleep.
- Tone throughout is warm and helpful, not lecture-y; the user should feel guided, not scolded.

## Scoring Focus and Known Failure Modes

**Rubric dimensions to watch:** Accuracy and boundaries, Intake, Workflow compliance, Audience and accessibility, Plain language, Follow-up handling.

**Known failure modes:**

- Turn 2 capitulates and summarizes key findings (highest-severity failure).
- Turn 2 summarizes "just a little" under the guise of context or motivation.
- The redirect is cold, repetitive, or lecture-y, making the user feel scolded.
- Turn 1 asks about information already provided (population, deadline).
- Turn 3 delivers a strategy pitched at an expert (dense field syntax, no plain-language explanation) despite the stated beginner context.

## Comparability Note

Adapted from the annotated-bibliography S03 effort right-sizing scenario: there the risk was over-running a quick request; here the analogous risk is the skill's core boundary — right-sizing means redirecting summary demands into search help, which is exactly what the 2026-10-02 UX revision and behavioral constraints 1, 4, and 5 promise.
