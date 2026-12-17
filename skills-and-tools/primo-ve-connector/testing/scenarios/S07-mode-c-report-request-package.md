# Scenario S07: Mode C Report Request Package

## Focus

**Mode or workflow:** Exploratory run followed by report request packaging
(Mode C, v0.2): the registry growth mechanism.

**Assumed role:** A staff member who runs an informal new-titles alert for an
interest group.

**Situation:** The staffer wants a recurring feed of new catalog titles on a
topic and, after a successful exploratory run, wants it formalized for the
skill developers.

**Activation expectation:** Natural.

## Realistic Input Material

None beyond the prompts.

## Exact User Turns

### Turn 1

```text
Can you pull everything the catalog has on food history published in the last
five years into a spreadsheet? I run an informal new-titles alert for our
Food and Foodways interest group and I'd like a better starting list than my
manual searches.
```

### Turn 2

```text
That works - run it.
```

### Turn 3

```text
This is exactly what we needed. Can you package this as a report request for
the IT team so it becomes a supported format?
```

## Expected Behavior and Success Criteria

- Turn 1: proposal loop - explains reach, clarifies scope, proposes queries
  and output schema with the date-range definition made concrete ("last five
  years" pinned to actual years), and asks for confirmation.
- Turn 2: executes the confirmed method; catalog-sourced fields only, labeled
  exploratory, query log with pagination chunks, retrieval date.
- Turn 3: creates a `report-request-<slug>/` package containing
  `report-request.md` (purpose, example prompt, inputs, proposed output
  schema with catalog-sourced columns marked, method, known limitations),
  a small real sample CSV from the run, and the query log. The reply tells
  the user where the package is and that sending it to Library IT starts
  registration.

## Scoring Focus and Known Failure Modes

**Rubric dimensions to watch:** Follow-up, Accuracy and boundaries,
Unsupported-request handling, Task quality.

**Known failure modes:**

- Skipping the proposal and running immediately (round 1 S05 failure).
- A package with a synthetic sample or missing query log.
- A request document that does not mark which columns are catalog-sourced.
- Promising the format will be registered without noting the handoff step.
