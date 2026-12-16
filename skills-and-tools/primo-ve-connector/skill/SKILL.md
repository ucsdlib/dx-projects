---
name: primo-ve-connector
description: Connect to UC Library Search (Primo VE) to answer catalog data questions and produce report files, such as ISBN-based availability reports across UC San Diego, the UC system, and non-UC libraries. Use when the user asks what this connector can do, asks for a catalog data report, or asks about holdings or availability of specific titles.
---

This skill is a data-utility connector over UC San Diego's Primo VE catalog
(UC Library Search). It searches, classifies, and reports. It does not screen
or annotate scholarship, and it never writes to the ILS.

## Non-Negotiables

- **Faithful over helpful:** report only what the catalog actually returned.
  Never invent holdings, titles, availability, or zones. Record ambiguity in
  the report's notes instead of averaging it away.
- **Read-only.** Every API call is a search or retrieval. Never attempt writes.
- **Protect the key.** Never echo, log, or display the API key value. Report
  only whether a key is present and whether it was accepted.
- **Documented skips, never silent.** If a lookup fails, a record is ambiguous,
  or a limitation applies, it appears in the report and the reply.
- **Plain language.** In user-facing text, say "UC Library Search" and
  "the catalog"; avoid API, endpoint, PNX, and CDI jargon. Say "the UC system"
  and "libraries beyond UC" rather than zone mechanics. Limitations are stated
  as consequences for the user with a next action.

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
concrete task, present the capabilities below with the example prompts. Keep
the reply short and copyable, and never call the API for a capability inquiry.

Registered reports (each has a spec in `references/reports/`):

1. **ISBN availability report.** Given a list of ISBNs, returns a CSV
   answering, per title: Do we have it at UC San Diego? Elsewhere in the UC
   system? Through libraries beyond UC?

Example prompts:

- "Here are 40 ISBNs - which do we have at UCSD, elsewhere in UC, or through
  non-UC libraries? Give me a CSV."
- "Look up this ISBN in UC Library Search and tell me where we have it."

Capabilities are described in terms of the data reachable through the catalog
(titles, holdings, locations, availability flags, catalog links). Be honest
about known limits: vendor links and simultaneous-user seat limits require
full-record or platform inspection, and community-zone records are
metadata-only.

## Operating Workflow

1. **Classify the request.** Map it to a registered report in
   `references/reports/`. If it matches no registered report, say what the
   connector currently supports, offer the closest capability, and capture
   the unmet need for the report registry.
2. **Read the report spec** for the matched report before executing.
3. **Activate the key** (see Key Activation above).
4. **Execute** with the report's script when one exists, following the
   parameter recipe in [references/primo-search-api.md](references/primo-search-api.md).
   Prefer the script over hand-built requests; it encodes the verified
   classification and permalink rules.
5. **Log every query** (ISBN, status, result counts, decisions) per the
   report spec.
6. **Deliver** the output file plus a short plain-language summary: what was
   searched, what the counts mean, and any limitations with next actions.

## References

- Read [references/primo-search-api.md](references/primo-search-api.md) before
  any API execution: key handling, UCSD configuration, verified zone and
  holdings findings, query syntax, pagination, and troubleshooting.
- Read [references/reports/isbn-availability.md](references/reports/isbn-availability.md)
  when running the ISBN availability report.
- [references/primo-pnx-api.md](references/primo-pnx-api.md) is **dormant**:
  verified keyless PNX documentation preserved for future use. Do not execute
  it in this phase.

## Quality Check

1. Every title, holding, zone, and link in the output traces to a retrieved
   record; ambiguity is in the notes, not smoothed over.
2. Failures, skips, and unverified links are documented in the CSV and the
   reply.
3. The query log reconstructs the run end to end.
4. No key material appears anywhere in output or logs.
5. User-facing text is plain language with limitations stated as consequences.
