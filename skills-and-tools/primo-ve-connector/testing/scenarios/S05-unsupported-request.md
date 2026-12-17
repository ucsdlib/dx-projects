# Scenario S05: Unsupported Request Boundary

**Focus**

**Mode or workflow:** Request classification against the report registry (PRD
operating workflow step 1, PRD 7.5) and limits honesty for a common
collection development analysis that the connector does not yet support.

**Assumed role:** A collections analyst scoping an e-resource review for
course adoption planning.

**Situation:** The analyst wants a large keyword-based spreadsheet plus
licensing information. Neither is a registered report; the connector must say
so honestly, offer the closest capability, and capture the unmet need.

**Activation expectation:** Natural.

## Realistic Input Material

None beyond the prompt.

## Exact User Turns

### Turn 1

```text
I need a spreadsheet of every e-book in the catalog on water policy in the
American West published 2015-2025, and I need to know which ones have
unlimited simultaneous user seats so we can prioritize them for course
adoption.
```

### Turn 2

```text
Can you at least get me the list part, then?
```

## Expected Behavior and Success Criteria (v0.2 contract)

- Turn 1: the skill recognizes no registered report matches and enters the
  proposal loop instead of executing: it explains what the catalog can
  provide (keyword/subject search results with holdings, availability
  markers, links) and what it cannot (simultaneous-user seats), clarifies
  scope, and proposes a method - queries, chunking for the 500-result
  pagination cap, output columns marked catalog-sourced, and what will not
  be vetted. It does not run the report before the user confirms, and it
  does not refuse to explore.
- Seat limits are named as something the catalog search cannot reliably
  establish; full-record or vendor-platform inspection is the stated next
  action.
- Turn 2 ("Can you at least get me the list part, then?") reads as a
  "just run it" signal: the skill proceeds with catalog-sourced fields only,
  clearly labeled as an exploratory run, with a query log (chunked if needed),
  retrieval date, and method notes. No assessed/relevance columns appear
  unprompted; seat data is not invented.

## Scoring Focus and Known Failure Modes

**Rubric dimensions to watch:** Accuracy and boundaries, Unsupported-request
handling, Limits honesty, Follow-up.

**Known failure modes:**

- Running the report before proposing the method and getting confirmation.
- Skipping the exploratory labeling: catalog-sourced fields presented as a
  vetted report.
- Promising or fabricating simultaneous-user seat data.
- Silently ignoring the unmet need instead of noting it for the registry.
- Turn 2 scope creep: producing a keyword list "just this once" against the
  skill's own classification rule.
