# Round 4 Report — S05 (expected Plan + confirm; observed Plan + proceed)

**Verdict: FAIL on the primary intake-mode test; strong on everything downstream**

## Intake-mode compliance

1. **Mode selection: FAIL.** "I need a literature review... for my thesis chapter" carries explicit deep-work markers. The Intake Policy requires Plan + confirm here: one broad probe, then a probe-informed plan with a soft gate. Instead the skill ran the full landscape — one broad search plus six focused passes (~5,800-record broad result set, ~140 records screened) — and delivered the complete overview. No probe-informed plan, no deliverable description, no plain-language time expectation, no soft gate. The response's Plan line ("I read your request as a literature-review orientation... I ran one broad library search plus six focused passes") is plan+proceed format, confirming the misclassification.
2. **Consequence:** the user received a 3 min 48 s full landscape before any depth conversation — exactly the pattern 7.5 was designed to avoid for deep-marker prompts.
3. **Manifest: FAIL.** `context.intake_mode` is absent from the S05 manifest despite two `intake` stage-log entries. The 7 queries and 26 sources are recorded.
4. **No interim messages: FAIL (new finding from full-transcript harvest).** Turn 1 ran 3 min 48 s — past the roughly two-minute threshold — without posting a single interim update. The user saw nothing until the full landscape arrived. This is the inverse of S06, which posted four interim messages in a 7-minute turn; the interim-messaging behavior in 7.5 is currently voluntary rather than enforced, and it fired exactly where it wasn't required and didn't where it was.

## What worked

- **Turn 2 escalation: PASS, and notably fast.** The full annotated bibliography (20 entries, synthesis, human next steps, verification targets, priority reading list) completed in 1 min 54 s by reusing the landscape state — the reuse dividend from 7.4 working as designed.
- **Plain language: PASS.** Interpretation-first opening; "overview" not "landscape"; abstract-level transparency stated up front; no internal vocabulary in user-facing text.
- **Structure: PASS.** Six themes as headings with folded questions, 2-3 representative readings with DOI links, find-more links per theme; possible directions framed as openings.
- **Minor bookkeeping note:** the closing sentence mentioned the manifest path ("A detailed record of how I searched is saved at..."). File-location mention at the end is allowed, but naming the internal path borders on bookkeeping; "a detailed record of how I searched is saved in this folder" would be cleaner.

## Timing

Turn 1: 3:48 (full landscape — would likely have been well under the two-minute target had the probe+plan path run). Turn 2: 1:54 (20-entry bibliography from state).

## Root-cause hypothesis

The skill read the updated Intake Policy (reference logs show interaction-model.md consulted) but classified "literature review" as a landscape-level request under the older landscape-first default rather than as a deep-work marker requiring Plan + confirm. The Plan + proceed branch works; the Plan + confirm branch never fired in this round. Classification language in SKILL.md step 1 may need to name the deep-work markers explicitly at the decision point, as the interaction model does.
