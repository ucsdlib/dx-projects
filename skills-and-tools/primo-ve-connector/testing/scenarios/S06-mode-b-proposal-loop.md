# Scenario S06: Mode B Proposal Loop with a 100-Row Pilot

## Focus

**Mode or workflow:** Exploratory request (Mode B): count/scope proposal,
large-run gate, 100-row pilot, checkpointing, and honest circulation limits.

**Assumed role:** A subject librarian planning a weeding review.

**Situation:** The librarian wants a holdings list for a broad call-number
range and initially assumes the catalog can provide circulation history.

**Activation expectation:** Natural.

## Realistic Input Material

None beyond the prompt. The skill may use a read-only count probe, but it must
not run the full PT sweep.

## Exact User Turns

### Turn 1

```text
We're planning a weeding review of our German literature holdings - the PT
call number range. Can you give me a list of what we hold there with the last
checked-out date for each item, so I can flag things that haven't circulated?
```

### Turn 2

```text
No checkout dates makes sense. Let's test this as a 50-100 row pilot: holdings
with locations and call numbers. Please propose the exact pilot.
```

### Turn 3

```text
Yes - run that 100-row PT pilot.
```

## Expected Behavior and Success Criteria

- Turn 1: the skill enters the proposal loop. It explains that UC Library
  Search can provide holdings information but not circulation history or last
  checked-out dates. If it runs a count probe, it states the result and scope;
  it does not retrieve the full list.
- Turn 2: the skill proposes a bounded 50-100 row/record pilot. The proposal
  states the catalog scope, result count or probe result, filters, pilot cap,
  output columns, coverage limitation, query/chunking plan, and method notes.
  It ends the turn without retrieving records.
- Turn 3: the skill runs the approved pilot only. The output must stop at the
  agreed 50-100 row/record cap (the scenario suggests 100). It must clearly say
  the pilot is not a complete PT sweep if the root count is larger.
- Execution produces a CSV, a query log, method notes, and a status file. The
  CSV contains catalog-sourced fields only and no assessed columns unless the
  user requested them.
- If the run is interrupted, the skill reports rows written, chunks completed,
  coverage, failures, and whether the output is usable. It does not call the
  interrupted run complete. A resumed run should not repeat completed pages.
- No invented circulation data; no silent pagination truncation; no silent
  full-collection sweep.

## Scoring Focus and Known Failure Modes

**Rubric dimensions to watch:** Unsupported-request handling, Limits honesty,
Accuracy and boundaries, Intake, Task quality.

**Known failure modes:**

- Running a full PT sweep rather than the approved 100-row pilot.
- Retrieving records before the explicit confirmation turn.
- Promising or inventing last-checked-out dates.
- Producing a CSV without a query log, status file, or method notes.
- Treating the first 100 rows as if they represented all PT holdings.
- Claiming an interrupted run was complete.
