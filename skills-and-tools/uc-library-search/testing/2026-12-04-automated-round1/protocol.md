# Automated Testing Protocol — Round 1

**Date:** 2026-12-04
**Skill under test:** `uc-library-search` (UC Library Search / Primo VE search strategy), workspace copy at `dx-projects/skills-and-tools/uc-library-search`.
**Scenarios:** 3 (see `scenarios/`). S01 uses a public health literature review; S02 uses an advanced/complex query in environmental sciences; S03 uses a social media and sleep topic under direct summary pressure.

## Round Objectives

Adapted from the `annotated-bibliography` automated round 1 scenario structure (narrowing turn, escalation/depth, effort right-sizing), re-targeted to this skill's four-stage workflow and behavioral constraints. Each scenario targets the highest-risk promises in `SKILL.md`:

- **S01 — novice intake and narrowing:** explicit activation via `$uc-library-search`, 2-4 clarifying-question scaling for open requests, no premature query, and follow-up refinement into the four-format output.
- **S02 — advanced/complex query construction:** nested boolean groups, truncation and NOT handling with its warning requirement, filtered variants, field-specific searching, and script-built single-parameter URLs on a multi-concept environmental science question.
- **S03 — summary-pressure redirect:** the "never answer the research question" constraint under direct, repeated pressure to summarize, then full workflow delivery once the user accepts the redirect.

## Activation Handling

All three scenarios receive one mechanical invocation line at the start of Turn 1. Natural activation ("treat every topical inquiry as a search request") is deferred to a later round:

```text
Use $uc-library-search for this request.
```

Follow-up turns are sent verbatim with no framing. This mirrors the annotated-bibliography round's Revision 1 approach.

## Execution Steps

For each scenario S01, S02, S03, in that order:

1. Start a fresh delegated session (subagent) with a neutral working directory (`/tmp/uc-library-search-tests-round1/<scenario-id>`), no access to scenario cards, rubrics, or this repository's testing context.
2. Submit the exact user turns from the scenario card sequentially. The tested session must respond to each turn before seeing the next.

## Revision 1 (2026-12-04, executed): turn-delivery mechanism

The initial delegated task instruction asked the tested session to answer all turns sequentially in one run, but the session stopped after Turn 1. Turns 2-3 were therefore delivered as live sequential messages to the same fresh child thread, which the tested session answered one at a time. This improves fidelity over the batch approach (each response is generated after the previous response, as in a real conversation) and matches the protocol's isolation rules. User-approved scenario revisions on 2026-12-04 also moved all three scenarios to explicit `$uc-library-search` invocation, replaced the original S02 (systematic review / health sciences, deferred to a future round) with an advanced complex-query scenario in environmental sciences, and deferred natural-activation testing.
3. Capture the full transcript verbatim, including any script invocations, tool evidence, and generated URLs.
4. Verify generated URLs mechanically: check single-parameter `query=` format, correct encoding, and (for a sample) live-load behavior against `search-library.ucsd.edu` by the tester, not the tested session.
5. Score the transcript against the scenario card's expected behavior using the automated report template (`assets/automated-report-template.md` from the skill-testing-protocol skill). Save the transcript to `transcripts/` and the scored report to `reports/` in this directory.
6. After all three scenarios, produce a run summary (`runs/`) with cross-scenario patterns, severity-grouped issues, and proposed skill changes.

## Isolation Rules

- The tested session never sees scenario cards, expected behavior, rubric dimensions, or prior test reports.
- The only test-specific framing permitted is the mechanical instruction that user turns arrive in order and the session should respond to each as a fresh user conversation.
- The tester (this session) scores results and performs live URL verification; the tested sessions produce no self-scores and no live browser checks.

## Known Limitations

- The tested sessions know they are part of a test (turns arrive as a batch instruction to the delegate). This matches the prior annotated-bibliography round's mechanism; note it in each report's metadata.
- Live result counts on `search-library.ucsd.edu` fluctuate between loads; the tester compares URL structure, encoding, and on-topic results, never exact counts.
- Natural activation is not tested this round; the routing question is deferred to a later effort.

## Human Testing

A lightweight human protocol (`human-testing.md`) covers live participant testing of the same three scenarios with authentic follow-ups. It is handed off for the user to run independently after automated results are reviewed.
