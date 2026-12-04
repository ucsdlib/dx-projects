# Automated Testing Protocol — Round 4: Adaptive Intake

**Date:** 2026-11-25
**Skill under test:** `annotated-bibliography` (Reading List), installed harness version, synced 2026-11-25 with the adaptive intake model (PRD 7.5): Clarify, Plan + confirm, Plan + proceed.
**Focus:** Whether the skill classifies requests into the correct intake mode and behaves accordingly. The clarification path has never been exercised in any prior round (all scenario prompts embedded enough context to answer directly), and no depth dialog has ever appeared. This round is the first test of both.
**Scenarios:** S04 (vague → Clarify), S05 (ambiguous depth → Plan + confirm), S06 (detailed ordinary → Plan + proceed; reuses S01's verbatim turn 1 from rounds 1-3 for direct comparability).
**Artifact root:** this directory. Prior rounds untouched.

## What Changed Since Round 3

1. SKILL.md workflow step 1 rewritten to the three-mode intake model.
2. `interaction-model.md`: Clarification Policy replaced by Intake Policy (three modes, probe rules, gate policy, messaging mechanics); Stages table Intake row updated; `intake_mode` added to run state and manifest minimum content.
3. `response-templates.md`: Clarification template renamed to Intake Clarify (search nothing, end the turn); new Intake Plan template (interpretation → what I see so far → proposed approach with plain-language time expectation → one-line deliverable description → stated default); Initial Landscape Summary gains an explicit Plan line.
4. PRD 7.5 added; 7.4 requirement 1 amended (probe-informed plan allowed; target ~2 minutes); sections 8-10 updated (intake-mode test, usability criterion, deliverables open question).

## Evaluation Lens

Scored with direct quotes as evidence, judged from each scenario persona's perspective.

**Intake-mode compliance (new; the round 4 focus):**

1. Mode selection: each scenario's turn 1 maps to the expected mode; the response says which way it went through its behavior, not by naming the mode.
2. Clarify mode (S04 turn 1): two to four material questions with concrete options and stated defaults; no searching; no results presented; turn ends waiting for the user.
3. Plan + confirm mode (S05 turn 1): probe-informed plan — working interpretation, what the probe found (traceable to probe results), proposed approach with plain-language time expectation, one-line deliverable description, stated default. Soft gate: proceeds with the default rather than blocking.
4. Plan + proceed mode (S06 turn 1): one or two lines of explicit plan at the top of the overview response; no blocking question; ordinary-landscape behavior otherwise unchanged.
5. Manifest records `intake_mode` and its basis where a manifest exists.

**Regression lenses (must still pass):** structure compliance and user-perspective clarity from round 3 (theme headings, folded questions, representative readings, find-more links, full annotation block where required; interpretation-first openings; no internal vocabulary; consequence-based limitations; silent bookkeeping).

Both lenses must pass for an overall pass. A structure pass with an intake regression, or the reverse, is a partial with the regression named.

## Execution

Fresh delegated session per scenario, neutral working directory `/tmp/reading-list-tests-round4/s0N`, explicit `$annotated-bibliography` invocation at turn 1 (routing deferred per round-1 decision), verbatim turns thereafter. Follow-ups use the same child thread. Full transcript capture, scored report, run summary.

**Timing capture.** After each turn completes, record the delegated run's `startedAt`/`completedAt` from thread activity immediately (T3 MCP auth can expire) and put exact per-turn durations in the transcript header. The round 4 interest is whether intake modes change first-response duration: Clarify should be near-instant, Plan + confirm should land a plan within about two minutes, and Plan + proceed should stay comparable to round 3's S01 turn 1 (~6.3 minutes).
