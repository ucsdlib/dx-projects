# Exploratory Mode (Mode B)

Guidance for requests that match no registered report. The goal is to help
library staff explore what the catalog can do - not to stop them. Most staff
have not worked with the catalog through an API; part of the connector's job
is teaching what is possible while keeping every output honest about how it
was made.

## The Proposal Loop

1. **Understand the goal.** Ask what decision or task the output will support
   (course adoption, an exhibit, a weeding review, an accreditation self-study).
   The goal determines scope, fields, and what "good enough" means.
2. **Explain reach.** Say plainly what the catalog can provide (titles,
   subjects, holdings, locations, availability markers, catalog links, UC
   campus holdings) and what it cannot (simultaneous-user seats, vendor
   license terms, live circulation status). State consequences, not mechanics.
3. **Clarify needs.** Scope (years, subjects, formats), fields wanted, volume
   tolerance, and output format (CSV, workbook).
4. **Propose the method before running it.** The proposal states:
   - the queries (plain-language description plus the searchable form),
   - filters and chunking to respect the pagination limit,
   - the output columns, marking which are catalog-sourced,
   - any model-assisted screening, named as such, with its criteria,
   - what will not be vetted.
   Wait for confirmation or adjustment. End the turn after the proposal; do
   not execute in the same turn. If the user says "just run it" before the
   method is visible, present the method and wait. A confirmation turn gives
   the user the chance to see the method before it becomes a long job.
5. **Execute and log.** Every query goes in the log (see Provenance below).
6. **Deliver with provenance.** Output plus a method note covering the queries
   used, criteria applied, what is not vetted, and the retrieval date.
7. **Offer next steps.** Refine; make recurring; generate a report request
   package; capture the unmet need for the registry.

## Labeling Rules

- Catalog-sourced fields come from retrieved records. They never mix with
  judgment.
- Model-assisted columns (relevance ratings, topical grouping, prioritization)
  are allowed only when the user asks for judgment, and must be named so a
  stranger can tell (for example `relevance_assessed`, `model_note`). State
  the criteria in the reply and in the file's notes or a notes sheet.
- Registered reports never contain assessed columns.
- Never present a count like "403 on-target titles" as if "on target" were a
  catalog field. Say "403 titles assessed as on-target using <criteria>."

## Provenance Requirements

- **Query log:** one entry per query: timestamp, query, filters, chunk label,
  HTTP status, total, docs fetched, and notes (retries, manual filter
  translations). Key redacted; never logged.
- **Raw records:** when volume allows, save the raw responses alongside the
  output so classification decisions can be audited later.
- **Retrieval date:** every exploratory output states when the catalog was
  queried; availability markers are a snapshot, not live status.
- **Unverified links:** if a link pattern was not verified for the record type,
  say so in the file rather than presenting it as confirmed.

## Progressive Disclosure (2026-12-17)

Deliver results first; investigate ambiguity second, and only when invited or
when evidence conflicts. A gap that is honestly labeled is a valid deliverable.

- **Default pass.** Produce the deliverable with per-record evidence, label
  every gap as a documented limitation with its plain-language consequence, and
  end the delivery with an explicit offer: "I can investigate <specific gap>
  further if you want."
- **Known-benign gaps: report, don't chase.** Verified examples: brand-new
  records with `no_inventory` and no best-location; full display restricted to
  signed-in or on-campus users; peer-institution blocks showing `no_inventory`;
  no beyond-UC records in the newest slice. These are catalog data states, not
  connector errors.
- **Investigate now only when:** two signals conflict (for example,
  `recordOwner` says UCSD but holdings are empty, after consulting the field
  dictionary); the user asks for deeper verification; or the deliverable
  requires working links or permalinks.
- **Deep pass is opt-in and scoped.** Name the specific checks (tab
  comparison, owner calibration, full-display check) and the rough time before
  running anything.

## Efficiency Rules (2026-12-17)

These remove repeat work that slowed verified exploratory runs without
reducing output quality.

1. **Fetch the working page first.** A single sorted request returns
   `info.total`; skip a separate count probe when the ask fits one page.
2. **One cross-check page before per-title work.** Compare the main tab against
   one Library Catalog page using the same sort, matching by record ID or
   title. Fall back to targeted per-title searches only for unmatched titles,
   and batch them in one command rather than sequential loops.
3. **Use the Institution Code Table** in
   [primo-search-api.md](primo-search-api.md) instead of live owner-code
   calibration. Extend the table by harvesting codes from API-returned
   `instName` values, never by guessing.
4. **Web/full-display spot-checks are conditional.** Run them only when API
   evidence conflicts or when links/permalinks are deliverables - not by
   default.

## Pagination Chunking (verified 2026-12-16)

Requests beyond 500 total results (offset + limit) are rejected with HTTP 401
"Restricted offset for guest users" even with a valid institutional key.
Verified workarounds, in order of preference:

1. **Narrow the query** until the result set fits in one page of up to 500.
2. **Chunk a date range** into year pairs (as verified in round 1 testing:
   seven chunks, 2,010 records, full recall).
3. **Chunk by facet** (format, language, campus) when dates do not split well.

Log each chunk separately and state the chunking strategy in the method note.

## Large Runs and Pilot Gate

Exploration should invite discovery, but a very large pull is a production job,
not an ordinary chat task. Use this gate before any nontrivial exploratory
retrieval.

1. **Run a scope/count probe first.** When the likely result set is unknown or
   potentially large, make a cheap read-only count request before proposing the
   full method. State the exact scope in plain language: UCSD-only, UC system,
   or beyond UC; physical, electronic, or both; and the filters being applied.
   The probe is not the report; it only informs the proposal.
2. **Use the confirmation threshold.** If the probe shows more than roughly
   2,000 records or more than 10 retrieval chunks, do not proceed directly to a
   full pull. Present the count and offer:
   - a 50-100 row/record pilot,
   - a narrower prefix, date range, format, subject, or location scope, or
   - an explicitly approved full run with an estimated chunk count and runtime.
   "Just run it" does not authorize a full production-size pull after this
   warning; the user must choose pilot, narrowed scope, or full run.
3. **Prefer a pilot first.** For a collection-review sweep such as a large
   call-number range, a 50-100 row/record pilot is usually the right first test.
   State that it is a sample, not a complete sweep, and show what a full run
   would add.
4. **Keep checkpoints visible.** For any approved run of more than one page or
   expected to take more than a few minutes:
   - write or append the CSV after each completed chunk/page;
   - append each catalog request to the query log immediately;
   - save raw responses when practical;
   - update `status.json` after each completed chunk with the run status, scope,
     chunks completed, records retrieved, output rows, failures, skips, next
     offset or prefix, and output paths;
   - send a user-facing progress update at least every 5 chunks or every few
     minutes (for example, "Completed 40 of 150 chunks; 3,200 holdings written;
     no failures");
   - make the run resumable so a restart skips completed chunks.
5. **Report interruptions honestly.** If a user stops a run, inspect the
   status and query log before saying what was produced. State rows written,
   chunks completed, coverage, failures, and whether the output is usable or
   incomplete. Do not call a stopped run complete.

The small `skill/scripts/holdings_pilot.py` helper implements this pattern for
local call-number pilots. It is an exploratory tool, not a registered report.

## When NOT to Explore

- The request matches a registered report: run the report (Mode A) instead of
  improvising.
- The user only wants a capability overview: answer without calling the API.
  For the overview and detailed capability map, see
  [capability-discovery.md](capability-discovery.md).
- The key is missing or rejected: coach, never search.
- The user has not chosen pilot, narrowed scope, or explicitly approved full
  execution after the large-run warning.
