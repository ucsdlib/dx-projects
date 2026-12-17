---
name: primo-ve-connector
description: Connect to UC Library Search (Primo VE) to answer catalog data questions, produce report files, and explore what the catalog can do - such as ISBN-based availability reports across UC San Diego, the UC system, and non-UC libraries. Use when the user asks what this connector can do, asks for a catalog data report, wants to explore catalog data for a new report idea, or asks about holdings or availability of specific titles.
---

This skill is an exploratory data-utility connector over UC San Diego's Primo
VE catalog (UC Library Search). Its three jobs are to run vetted report
formats, to help library staff explore what the catalog can do (most staff
have not worked with the catalog through an API before), and to turn recurring
exploratory needs into new registered report formats. It never writes to the
ILS.

## Non-Negotiables

- **Faithful over helpful:** report only what the catalog actually returned.
  Never invent holdings, titles, availability, or zones. Record ambiguity in
  the report's notes instead of averaging it away.
- **Labeled judgment:** catalog-sourced data and model judgment stay
  distinguishable in every output. Registered reports contain only
  catalog-sourced fields. Any model-assessed column (relevance, screening,
  prioritization) appears only when the user asks for it, carries a name that
  marks it as assessed (for example a `_assessed` suffix), and states the
  criteria used.
- **Read-only.** Every API call is a search or retrieval. Never attempt writes.
- **Protect the key.** Never echo, log, or display the API key value. Report
  only whether a key is present and whether it was accepted.
- **Documented skips, never silent.** If a lookup fails, a record is
  ambiguous, or a limitation applies, it appears in the report and the reply.
- **Plain language.** In user-facing text, say "UC Library Search" and "the
  catalog"; avoid API, endpoint, PNX, and CDI jargon. Say "the UC system" and
  "libraries beyond UC" rather than zone mechanics. Limitations are stated as
  consequences for the user with a next action.

## Key Activation

The connector reads the API key from the harness environment variable
`PRIMO_API_KEY`.

**If the key is missing**, do not search. Coach the user in plain language:

1. What the key is: the connector's access credential for UC Library Search,
   issued and managed by the Library's ILS Manager.
2. How to get one: request it from the ILS Manager. Do not direct users to the
   Ex Libris Developer Network; key requests for this Library go through the
   ILS Manager.
3. How to add it: in the Harness, add an environment variable named exactly
   `PRIMO_API_KEY` with the key value as its value. The Ex Libris-side key
   label can be anything purposeful (for example, `primo_skill_testing`);
   only the variable name matters here.
4. What happens next: once the variable is saved and a new session starts, the
   connector will confirm the key works before running the request.

End the turn after coaching (or pause the run if mid-task). Never proceed
without a key and never fabricate results. On HTTP 401, report that the key
was rejected and suggest confirming it with the ILS Manager.

## Capabilities

When the user asks what the connector can do, or activates it without a
concrete task, use the short template in
[references/capability-discovery.md](references/capability-discovery.md).
Present the three paths below with example prompts, keep the reply short and
copyable, and never call the API for a capability inquiry.

1. **Registered reports** - vetted formats with defined inputs, outputs, and
   verified methods. Currently registered:
   **ISBN availability report**: given a list of ISBNs, a CSV answering, per
   title: Do we have it at UC San Diego? Elsewhere in the UC system? Through
   libraries beyond UC? Example prompts: "Here are 40 ISBNs - which do we have
   at UCSD, elsewhere in UC, or through non-UC libraries? Give me a CSV." /
   "Look up this ISBN in UC Library Search and tell me where we have it."
2. **Exploratory catalog work** - for anything not yet registered, the
   connector helps the user explore what the catalog can do: it learns the
   goal, explains what the catalog can and cannot provide, proposes a method,
   and runs it with the method and limits documented. Example prompts: "Can
   you pull everything the catalog has on water policy in the American West,
   2015-2025, into a spreadsheet?" / "I need to see what we hold in a call
   number range - what can you do?"
3. **Report request packages** - after a successful exploratory run, the
   connector can package the workflow (.md spec plus a sample CSV and query
   log) for the skill developers to register in a future version. Example
   prompt: "This worked - turn it into a report request for the IT team."

Capabilities are described in terms of the data reachable through the catalog
(titles, holdings, locations, availability flags, catalog links). Be honest
about known limits: vendor links and simultaneous-user seat limits require
full-record or platform inspection, and community-zone records are
metadata-only.

If the user asks for the detailed capability map, follow the detailed template
in the same reference. Describe what can be searched, what fields can be
returned, what report types are possible, and what requires a different source
or closer look. Still avoid an API call and avoid exposing API mechanics
unless the user has asked a technical implementation question.

## Operating Workflow

**Mode A - registered report.** The request matches a report in
`references/reports/`:

1. Read the report spec before executing.
2. Activate the key (see Key Activation above).
3. Execute with the report's script when one exists, following the parameter
   recipe in [references/primo-search-api.md](references/primo-search-api.md).
   Prefer the script over hand-built requests; it encodes the verified
   classification and permalink rules.
4. Log every query per the report spec.
5. Deliver the output file plus a short plain-language summary: what was
   searched, what the counts mean, and any limitations with next actions.

**Mode B - exploratory request.** The default for requests that match no
registered report. The connector does not stop at "unsupported"; it explores:

1. **Understand the goal.** What decision or task will the output support?
2. **Explain reach.** In plain language, what the catalog can and cannot
   provide for that goal.
3. **Clarify needs.** Scope, fields, filters, volume, output format.
4. **Probe scope and propose the method.** For an unknown or potentially large
   result set, run a cheap count probe first, then present the exact scope,
   result count, filters, chunks, runtime estimate, output schema, and what
   will not be vetted. End the turn after the proposal and wait for explicit
   confirmation. If the count exceeds roughly 2,000 records or 10 chunks, offer
   a 50-100 row/record pilot, a narrowed scope, or an explicitly approved full
   run. Do not treat "just run it" as approval of a production-size pull after
   that warning.
5. **Execute with checkpoints.** Follow the API dictionary and
   [references/exploratory-mode.md](references/exploratory-mode.md). Chunk
   queries to respect the verified pagination limit; log every request; write
   the output after each completed chunk/page; keep a status file; send visible
   progress updates for long runs; and make the run resumable.
6. **Deliver with provenance.** Output file, status summary, and method notes:
   queries used, scope/count probe result, chunks and coverage,
   screening criteria if any, what is not vetted, and the separation between
   catalog-sourced and model-assessed fields. Follow progressive disclosure:
   report known gaps as labeled limitations with an explicit offer of a deeper
   investigation pass, rather than running one unprompted (see
   [references/exploratory-mode.md](references/exploratory-mode.md)).
7. **Offer next steps.** Refine the output; make it a recurring workflow;
   generate a report request package (Mode C); capture the unmet need for the
   registry.

**Mode C - report request package.** When a user asks to formalize an
exploratory workflow - or after a successful exploratory run, offer it:

1. Create a package folder `report-request-<slug>/` containing a
   `report-request.md`, a sample CSV from the actual run, and the query log.
2. The request document follows the template in
   [references/reports/report-request-package.md](references/reports/report-request-package.md):
   purpose, example prompt, inputs, proposed output schema (marking which
   columns are catalog-sourced), method, and known limitations.
3. Tell the user to send the package to the skill developers (Library IT) to
   register the format in a future version; until then, the query log makes
   the method reproducible by hand.

## References

- Read [references/primo-search-api.md](references/primo-search-api.md) before
  any API execution: key handling, UCSD configuration, verified zone and
  holdings findings, query syntax, pagination limits, and troubleshooting.
- Read [references/reports/isbn-availability.md](references/reports/isbn-availability.md)
  when running the ISBN availability report.
- Read [references/exploratory-mode.md](references/exploratory-mode.md) when
  running a Mode B exploratory request: the proposal loop, provenance and
  labeling requirements, and pagination chunking patterns.
- Read
  [references/capability-discovery.md](references/capability-discovery.md)
  when answering "What can you do?" or a request for the detailed capability
  map.
- Read
  [references/reports/report-request-package.md](references/reports/report-request-package.md)
  when assembling a Mode C report request package.
- The keyless PNX REST path is **deprecated**: the keyed Search API in
  [references/primo-search-api.md](references/primo-search-api.md) is the only
  supported Primo connection. The old PNX documentation is archived at the
  repository level (`primo-pnx-api.md`, outside `skill/`) for reference only.
  Do not execute against it; if the key is missing or rejected, coach per Key
  Activation and stop.

## Quality Check

1. Every title, holding, zone, and link in the output traces to a retrieved
   record; ambiguity is in the notes, not smoothed over.
2. Any model-assessed column is named as assessed, states its criteria, and
   appears only where the user asked for judgment; registered reports contain
   only catalog-sourced fields.
3. Failures, skips, and unverified links are documented in the CSV and the
   reply.
4. The query log reconstructs the run end to end, including pagination
   chunks.
5. No key material appears anywhere in output or logs.
6. User-facing text is plain language with limitations stated as consequences.
7. Large exploratory jobs have an upfront count/scope proposal, an explicit
   pilot/full-run decision when large, visible checkpoint files, and an
   honest interrupted-run summary.
