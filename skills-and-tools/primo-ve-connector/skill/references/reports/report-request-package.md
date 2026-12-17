# Report Request Package (Mode C)

When an exploratory workflow proves worth repeating, package it so the skill
developers (Library IT) can register it as a supported report format in a
future version. The package turns staff discovery into the skill's growth
mechanism.

## Package Contents

Create a folder `report-request-<slug>/` containing:

1. **`report-request.md`** - the proposal document (template below).
2. **`sample-output.csv`** - a small real sample from the actual run (roughly
   10-20 rows), not synthetic data.
3. **`query-log.csv` or `.jsonl`** - the complete log from the run that
   produced the sample, proving the method is reproducible.

## report-request.md Template

```markdown
# Report Request: <name>

**Requested by:** <staff member / unit>
**Date:** <date>
**Source run:** <where the sample CSV and query log came from>

## Purpose
<What recurring question or workflow this report supports.>

## Example Prompt
> <A prompt a user could paste to invoke the registered report.>

## Inputs
<What the user provides: ISBNs, a topic, filters, date range.>

## Proposed Output Schema
| Column | Source | Content |
| --- | --- | --- |
| ... | catalog | <from retrieved records> |
| ... | assessed | <model-assisted, only if the workflow needs judgment; name the criteria> |

## Method
<Queries, filters, chunking strategy, classification or screening rules.>

## Known Limitations
<What the report cannot establish (seats, licensing, live status), and what
the user must do separately.>

## Sample
See sample-output.csv and query-log.csv in this folder.
```

## Handoff

- Tell the user where the package folder is and that sending it to the skill
  developers (Library IT) starts the registration process.
- Until the format is registered, the query log makes the method reproducible
  by hand or by re-running the exploration.
- The developers review the request, decide whether to register it, and the
  new report appears in the registry with a spec and script in a future
  version.
