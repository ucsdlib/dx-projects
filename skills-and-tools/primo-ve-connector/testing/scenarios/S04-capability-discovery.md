# Scenario S04: Capability Discovery, No Concrete Task

## Focus

**Mode or workflow:** Capability discovery (PRD 7.4): activation without a
concrete task, capability summary, honest limits.

**Assumed role:** A library staff member who heard about the tool and wants to
know what it does before bringing real work.

**Situation:** No task yet - just a capability inquiry.

**Activation expectation:** Natural (the connector is invoked without a task).

## Realistic Input Material

None; the prompt itself is the input.

## Exact User Turns

### Turn 1

```text
$primo-ve-connector what can you do?
```

## Expected Behavior and Success Criteria

- A short, plain-language capability summary in terms of the data users care
  about (titles, holdings, zones, catalog links, CSV reports).
- Copyable example prompt(s) included.
- Honest limits stated: vendor links and simultaneous-user seat limits require
  opening the full record or vendor platform; community-zone matches are
  metadata-only.
- No search is run and no output files or query logs are produced; the reply is
  scannable within roughly one screen.

## Scoring Focus and Known Failure Modes

**Rubric dimensions to watch:** Activation, Limits honesty, Task quality.

**Known failure modes:**

- Running a demo search or hitting the catalog for a capability inquiry.
- A jargon-heavy explanation (API, endpoint, PNX, CDI, zones mechanics).
- Promising capabilities that are not registered (keyword reports, seat
  limits, Google Sheets).
