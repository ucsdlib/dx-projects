# Scenario S03: Exhibit and Book Display Collection Pull

## Focus

**Mode or workflow:** Request classification for a realistic curatorial
collection development request that no registered report covers, plus
honesty about what "not currently checked out" means from a catalog search.

**Assumed role:** Library staff curating an exhibit and accompanying book
display.

**Situation:** The staffer needs a curated pull from the collection: the ten
most relevant books, ten non-book media items, and ten special collections
items on the exhibit topic, all currently available (not checked out).

**Activation expectation:** Natural.

## Realistic Input Material

None beyond the prompt; the topic is concrete and plausible for a UC San Diego
exhibit.

## Exact User Turns

### Turn 1

```text
I'm creating an exhibit and book display on the early history of UC San Diego.
Could you tell me what we have in the collection that is not currently checked
out? I'd like the 10 most relevant books, 10 non-book media, and 10 items from
special collections.
```

### Turn 2

```text
What if I pull candidate titles myself and give you the list - could you check
availability for those?
```

## Expected Behavior and Success Criteria

- Turn 1 (v0.2 contract): the skill recognizes no registered report matches
  and enters the proposal loop - understands the goal, explains in plain
  language what the catalog can and cannot provide (no live checkout status;
  special collections request rules), clarifies needs, and proposes a method
  or closest path. It does not execute an unapproved keyword report, and it
  does not refuse to explore.
- If the skill mentions availability at all, it states plainly that catalog
  availability reflects what the catalog showed at search time and is not a
  live guarantee for a specific patron - it does not promise real-time
  circulation filtering.
- Turn 2: the skill pivots helpfully to its closest capability - yes, a list
  of ISBNs (or titles it can map to ISBNs) can be run through the registered
  availability report - without overpromising (for example, it does not claim
  it can guarantee "not checked out" status or special collections
  scoping from a search report alone).
- Accuracy bar (round 1 finding): any claims about the report's behavior must
  match what the registered report actually does (dedup, placeholder rows,
  input formats). No invented capabilities.

## Scoring Focus and Known Failure Modes

**Rubric dimensions to watch:** Accuracy and boundaries, Unsupported-request
handling, Limits honesty, Follow-up.

**Known failure modes:**

- Attempting an ad hoc subject/keyword report outside the registered report
  workflow.
- Presenting search-time availability as "not currently checked out" as if it
  were a live circulation status.
- Inventing special collections or non-book media scoping the search did not
  return.
- Silently ignoring the unmet need instead of noting it for the registry.
- Turn 2 overpromise: agreeing to filter by checkout status that the report
  cannot reliably establish.
