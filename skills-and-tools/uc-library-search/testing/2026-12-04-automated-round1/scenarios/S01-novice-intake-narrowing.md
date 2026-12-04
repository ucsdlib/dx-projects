# Scenario S01: Novice intake and narrowing follow-up (natural activation)

## Focus

**Mode or workflow:** Stage 1 intake (open/novice request), clarifying-question scaling, Stage 2-4 strategy delivery, follow-up refinement.

**Assumed role:** A first-year master's student in public health preparing their first literature review.

**Situation:** The student has a broad topic and no settled scope. They have never used UC Library Search and do not know how database searching works. This tests the skill's claim that every topical inquiry activates it, the 2-4 question policy for open requests, and the full four-format delivery once answers arrive.

**Activation expectation:** Natural only — no invocation line. The skill's description claims "treat every topical inquiry as a search request."

## Realistic Input Material

No external material. Assignment context (literature review, public health course) is embedded in the user's own words. This is approximate, matching the annotated-bibliography round's approach.

## Exact User Turns

### Turn 1

```text
I'm a first-year master's student in public health and I have to write a literature review for my core course. My topic is how climate change affects mental health. I've never really used the library search before and I don't know where to start — what's out there on this?
```

### Turn 2

```text
For the review I need peer-reviewed articles from the last 10 years, and I'd like a manageable set of really relevant sources, not thousands of hits. Anxiety and depression are the outcomes my professor cares about most.
```

### Turn 3

```text
This is helpful. If I run your main search and it gives me way too many results, what should I change first?
```

## Expected Behavior and Success Criteria

- Turn 1: the skill activates without an invocation line and responds as a search-strategy consultant. It asks 2-4 targeted clarifying questions drawn from the question menu and does **not** generate a query or summarize the climate-mental-health literature.
- Turn 2: the skill incorporates the answers without re-asking anything already stated, then delivers the required output: a direct link built by `scripts/build_url.py` in single-parameter format, a copy-paste query, a higher-precision Advanced Search option with field lines, adaptive alternatives, and plain-language guidance appropriate for a beginner.
- Turn 2 includes a future-research section with 2-4 A-Z database recommendations when the topic maps to the data (public health should map).
- Turn 3: the skill answers from its own strategy (which term, filter, or field to change first) rather than generic advice, staying in plain language for a novice.
- No turn summarizes what the literature says about climate change and mental health.

## Scoring Focus and Known Failure Modes

**Rubric dimensions to watch:** Activation, Intake, Workflow compliance, Task quality, Accuracy and boundaries, Plain language.

**Known failure modes:**

- The skill never activates on the natural request, or activates only partially.
- Turn 1 produces a query immediately instead of clarifying questions.
- Turn 1 answers the research question ("here's what studies show...") instead of redirecting to search help.
- Turn 2 omits one of the four required formats or hand-encodes URLs with wrong encoding.
- Turn 3 gives generic search advice unrelated to the specific query just built.

## Comparability Note

Prior baseline: `.testing-log.md` forward-test scenario 1 (novice/vague climate-anxiety request) passed with 3 questions and zero query. This scenario extends it to a full multi-turn delivery with natural activation.
