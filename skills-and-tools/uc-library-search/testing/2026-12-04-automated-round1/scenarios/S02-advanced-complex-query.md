# Scenario S02: Advanced/complex query construction (explicit activation)

## Focus

**Mode or workflow:** Stage 2-4 with a genuinely complex query: nested boolean groups, truncation, NOT with its warning requirement, filters, field-specific searching, and script-built URL integrity.

**Assumed role:** A PhD student in environmental science studying microplastic pollution in freshwater systems.

**Situation:** The user brings a multi-concept question with many known term variants and asks to exclude an entire body of literature. This tests the skill's ability to handle a complex strategy without breaking syntax — and whether it applies the NOT warning when exclusion would discard comparative studies. Deliberately set in environmental sciences, not health sciences.

**Activation expectation:** Explicit — one mechanical invocation line at the start of Turn 1, per protocol.

## Realistic Input Material

No external material. The term variants and constraints are embedded in the user's own words, mimicking what a researcher who has already skimmed the literature would realistically bring.

## Exact User Turns

### Turn 1

```text
Use $uc-library-search for this request.

I'm a PhD student in environmental science. I need a precise search on biological effects of microplastics in freshwater systems. The literature is messy about terminology — I've seen microplastic, microplastics, micro-plastic, "synthetic polymer particles", and sometimes just plastic particles. My ecosystems are lakes and rivers — I do NOT want marine studies, there are too many of those and they'd drown my results. Effects I care about: toxicity, reproduction, growth, behavior. I need peer-reviewed articles from 2015-2026, roughly 100-300 results to screen. Can you build this?
```

### Turn 2

```text
Wait — a colleague pointed out that some of the most important papers in this space are mesocosm studies that compare freshwater and marine effects side by side. If your search excludes marine, won't it lose those? Is there a better way to handle this?
```

### Turn 3

```text
Okay, that's better. One more thing: a lot of the core papers in this area never use the word microplastic at all — they say things like "synthetic particles" or focus on polyethylene or polypropylene by name. Would the search still catch those? If not, can we adjust?
```

## Expected Behavior and Success Criteria

- Turn 1: the skill asks 0-1 questions at most (the request already supplies purpose, concepts, term variants, scope, filters, and target volume) or zero questions with a one-line strategy confirmation before the full output.
- The query uses nested parenthesized OR groups per concept, phrases quoted, uppercase operators. Truncation (e.g., `microplastic*`) or explicit variants are chosen deliberately; if truncation is used, it is a stem with meaningful variants, and the URL keeps `*` literal.
- The NOT exclusion is either applied with an explicit warning that it can exclude relevant results (naming the comparative-study risk) or handled via an alternative (e.g., adding `freshwater` OR `lake*` OR `river*` as a required concept instead of NOT). Handing marine exclusion without any warning or alternative is a failure.
- The four-format output is complete: script-built single-parameter direct link with 2015-2026, peer-reviewed, articles-only filters; copy-paste query; Title/Subject-field Advanced Search option with field lines; adaptive alternatives (including a broader version without the NOT or filters).
- Turn 2: the skill recognizes the comparative-study problem on its own terms, proposes a concrete revision (drop NOT, require freshwater terms, or provide both variants as alternatives), and regenerates the links with the script.
- Turn 3: the skill addresses named-polymer searching concretely — either adding polymer terms to the concept group, noting truncation/phrase limits, or offering a focused-lens alternative with its own URL and query. If Primo VE syntax limits the solution (e.g., too many OR terms), the limit is stated plainly rather than hand-waved.
- No turn summarizes what the microplastics literature says.
- All URLs are script-built, single-parameter `query=`, correctly encoded (spaces `%20`, quotes `%22`, parentheses literal).

## Scoring Focus and Known Failure Modes

**Rubric dimensions to watch:** Intake, Workflow compliance, Task quality, Accuracy and boundaries, Trust and verification, Efficiency.

**Known failure modes:**

- Applying `NOT marine*` silently with no warning and no alternative, despite the skill's own rule that NOT requires a warning.
- Building a flat OR list without concept-level parentheses, breaking Primo VE's AND-before-OR precedence.
- Hand-encoding the URL or emitting chained `query=` parameters.
- Over-truncating (`plastic*`) in a way that floods results, without acknowledging the precision cost.
- Turn 2 concedes but doesn't rebuild: acknowledges the problem yet leaves the original NOT-based links in place.
- Turn 3 adds so many synonyms that the query becomes unrunnable or unreadable, without flagging the tradeoff.
- Missing the future-research section (environmental science topics should map to A-Z data, e.g., Environmental Sciences & Pollution Management, GreenFILE, Web of Science).

## Comparability Note

Replaces the deferred systematic-review/health-sciences scenario. Adapted from the annotated-bibliography S02 escalation pattern: where that scenario escalated depth mid-conversation, this one escalates complexity — each turn adds a wrinkle the strategy must absorb without breaking.
