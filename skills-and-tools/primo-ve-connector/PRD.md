# Primo VE Connector Product Requirements Document

**Version:** 0.2.1 draft
**Date:** 2026-12-16 (v0.2 same-day revision after round 1 testing)
**Skill:** `primo-ve-connector`
**Status:** v0.2.1 skill implemented (exploratory-first reframing plus
large-run Mode B hardening); round 2 testing complete and the focused round 3
S06 rerun passed. Human stakeholder testing is the next release gate. This
document is the build contract and record of verified decisions.

## 1. Summary

`primo-ve-connector` is a TritonAI Harness skill that connects to the Primo VE
API and turns catalog data into useful reports. It is a generalized extraction
of the Primo API knowledge embedded in `annotated-bibliography`, repositioned
as an exploratory data-utility skill rather than a research skill: it searches,
retrieves, explains, and reports, and it helps library staff discover what the
catalog can do. It never presents model judgment as catalog data: outputs
distinguish catalog-sourced fields from model-assessed fields, and registered
reports carry catalog-sourced fields only.

The immediate context is a UC San Diego Library proof of concept. The first
registered report answers the question "Do we have this title at UC San Diego?
In the UC System? Through non-UC libraries?" for a batch of ISBNs, simulating
the manual Course Materials availability-check workflow without the Google
Sheets integration. The POC's purpose is demonstrative: stakeholders will use
the demo to define their actual report needs, so the report format registry is
designed to grow.

## 2. Positioning

- **Relationship to `annotated-bibliography`:** the two skills coexist. The
  connector owns direct Primo VE API work; `annotated-bibliography` remains
  unchanged and keeps its own embedded Primo references for now. Future
  integration (for example, the connector supplying Primo execution to the
  research skill) is anticipated but not planned in this phase.
- **What it is:** a connector and report tool. It explains what catalog data it
  can reach, executes registered report workflows, and produces files.
- **What it is not:** a literature-review, screening, or annotation tool; an
  ILS write tool (it is strictly read-only); a multi-institution product.
- **Inherited principles from `annotated-bibliography`:** faithful over
  helpful (never invent holdings or availability), documented skips never
  silent, plain-language user-facing contract, progressive disclosure via
  references.

## 3. Current State

- Verified Primo Search API and PNX REST knowledge exists in
  `annotated-bibliography/skill/references/` (live-verified against UCSD's
  instance, September 2026). This is the seed for the connector's API
  dictionary.
- An Ex Libris API key (36 characters, Ex Libris-side label `primo_skill_testing`,
  provided by the ILS manager) is held in this harness environment under the
  variable name `PRIMO_API_KEY`. The key was initially installed under the
  ILS-side label as the variable name and renamed to the skill's standard
  name during POC setup.
- **v0.1 skill implemented (2026-12-16):** `skill/` contains `SKILL.md`, the
  API dictionary, the dormant PNX reference, the ISBN report spec, and
  `scripts/isbn_report.py`. Installed to the harness skills directory and
  passing the skill validator. Round 1 testing results are recorded in
  Section 8.
- **Key installation corrected (2026-12-16):** the key is properly installed
  under the harness variable `PRIMO_API_KEY` (36 characters) and verified
  live (HTTP 200 smoke test).
- **v0.2 skill implemented (2026-12-16):** round 1 behavioral testing drove an
  exploratory-first reframing. SKILL.md now defines a three-mode contract
  (registered reports, exploratory requests, report request packages), the
  "does not screen" rule became a catalog-vs-assessed labeling rule, the API
  dictionary records the verified 500-result pagination cap, and the report
  script deduplicates input rows and notes found-but-unclassified records.
- **v0.2.1 Mode B hardening (2026-12-16/17):** added capability-discovery
  templates, a deterministic proposal stop, a large-run count/scope gate, a
  50-100 row pilot default, visible `status.json` checkpoints, and resume
  behavior. Added an exploratory local call-number pilot helper and rewrote
  S06 for a 100-row pilot.

## 4. Goals

1. Execute reliable, auditable searches against the keyed Primo Search API
   using UC San Diego's instance configuration.
2. Tell users, clearly and in plain language, what catalog data the connector
   can reach, with example prompts they can copy.
3. Ship a growing registry of report formats, starting with the ISBN
   availability report.
4. Serve unanticipated needs exploratorily: help staff learn what the catalog
   can do, propose methods for new report ideas, and generate labeled
   exploratory outputs instead of refusing.
5. Turn recurring exploratory workflows into report request packages that
   drive the registry's growth.
6. Handle the missing-key path as a coaching moment, not a failure.
7. Keep every output faithful to what the API actually returned, with
   documented limitations and a query log.
8. Build the foundation for later workflows (Google Sheets integration, more
   report formats, record retrieval) without committing to them now.

## 5. Non-Goals

- No keyless PNX fallback in the POC. The keyed path is the only execution
  path in round 1; the PNX knowledge is preserved as documented-but-dormant.
- No Google Docs or Google Sheets integration in round 1. The demo simulates
  the manual workflow's catalog checks only.
- No multi-institution generalization. Configuration is parameterized but
  defaults to UC San Diego, and all expected users are UCSD Library staff.
- No unmanaged screening: model-assisted screening or prioritization appears
  only on user request, in clearly named assessed columns with stated criteria;
  registered reports contain catalog-sourced fields only.
- No write operations against the ILS.
- No commitment to the exact production report schema; the POC exists to help
  stakeholders define it.

## 6. Users and Jobs

| User | Job | Primary purpose |
|---|---|---|
| Library staff (POC demo) | Check textbook availability across UCSD / UC system / non-UC | Course Materials workflow support |
| Stakeholders | See what Primo data is reachable and shape real report needs | Requirements definition |
| Skill developer | Build, test, and extend the connector | Development |

## 7. Feature Areas

### 7.0 Verified API findings (spike, 2026-12-16)

The pre-build spike against the keyed Search API resolved the report's
technical unknowns. Verified findings, now encoded in the skill's API
dictionary and report script:

1. **Scopes.** `tab=default_tab&scope=default_scope` is the Library Catalog
   tab (Alma records only, no community zone);
   `tab=ArticleBooksEtc&scope=ArticlesBooksEtc` adds community-zone records.
   Mismatched tab/scope pairings return HTTP 500. Reports answer the
   "beyond UC" question in the Everything tab.
2. **Zone signals.** Community-zone records carry `cdi_` record IDs.
   `delivery.recordOwner == "01UCS_NETWORK"` marks catalog membership, not
   holdings: a network-zone bib record can carry UCSD holdings
   (`bestlocation.organization` / `holding[].organization` == `01UCS_SDI`).
   `delivery.almaInstitutionsList` names the other UC campuses holding a
   title. Classification is therefore holdings-based, with `recordOwner`
   used only as auxiliary evidence.
3. **Holdings detail.** `delivery.holding[]` provides per-location
   organization, library, call number, and availability status - the source
   for the report's `holding_locations` column.
4. **Permalinks.** `https://search-library.ucsd.edu/permalink/01UCS_SDI/1be9fsd/alma{MMS_ID}`
   verified to resolve (HTTP 302); constructed only for `alma`-prefixed
   record IDs.
5. **Pagination (verified 2026-12-16):** requests beyond 500 total results
   (offset + limit) are rejected with HTTP 401 "Restricted offset for guest
   users" even with a valid institutional key. Large result sets require
   chunking by year range or facet; seven year-pair chunks retrieving 2,010
   records verified full recall. The earlier claim that keyed requests reach
   2,000 was wrong for this key tier.

### 7.1 Key handling and coaching

1. The skill reads the API key from the harness environment variable
   `PRIMO_API_KEY`.
2. The two names are decoupled by design. The Ex Libris-side label
   (`primo_skill_testing`) identifies the key's purpose on the Primo side; the
   harness variable name is local and arbitrary. The API request carries only
   the key value. Each user can hold a differently labeled Ex Libris key under
   the same harness variable name.
3. The skill never echoes, logs, or displays the key value; it reports only
   presence or absence (and, on 401, that the key was rejected).
4. **Missing-key coaching:** when no key is found, the skill explains in plain
   language what the key is, how to obtain one, how to add it to the Harness
   as `PRIMO_API_KEY`, and how the skill will confirm it works. **All key
   requests and API-access documentation route through the ILS Manager**, not
   the Ex Libris Developer Network; this applies to both the project README
   and the skill's in-tool coaching. The skill ends the turn or pauses the
   run; it never proceeds without a key or invents results.

### 7.2 UC San Diego configuration

1. Default profile uses UCSD's Primo VE instance: hosted endpoint
   `https://api-na.hosted.exlibrisgroup.com/primo/v1/search`, view
   `01UCS_SDI:UCSD`, institution `01UCS_SDI`, with tab and scope set per use
   case (the Course Materials workflow searches the catalog tab).
2. The profile lives in the API dictionary as a documented default, with each
   parameter explained so a future institution override is a configuration
   change, not a redesign.

### 7.3 API dictionary

1. `references/primo-search-api.md` documents the keyed Search API contract
   adapted from `annotated-bibliography`: activation, parameter recipe, query
   syntax, facet filter syntax (including the bracket-date warning),
   pagination limits, optional parameters, and troubleshooting.
2. The keyless PNX REST path is documented as **dormant**: present for future
   use, clearly marked as not exercised by the POC.
3. Later endpoints (record retrieval by ID, additional Primo VE surfaces) are
   added to the dictionary when a registered report needs them.
4. Every execution logs endpoint, query, status, result counts, and any skips
   or retries, using the annotated-bibliography logging conventions.

### 7.4 Capability discovery

1. The skill's entrypoint carries a concise capability summary. When the skill
   is activated without a concrete task, or the user asks what it can do, the
   skill presents its three paths with copyable example prompts: registered
   reports, exploratory catalog work, and report request packages.
2. The capability summary ends by offering the detailed capability map. That
   map is progressive disclosure: it is generated from a template, without an
   API call, and explains searchable dimensions, retrievable fields, possible
   report types, and limitations in library staff language.
3. Capabilities are stated in terms of data reachable through the API (search
   the catalog by keyword or ISBN; report title, holdings, and zone
   membership; produce CSV files), never in terms of API mechanics.
4. The capability guide explains what happens for unregistered requests: the
   connector explores rather than refuses - it learns the goal, proposes a
   method, and runs it with provenance.
5. The capability guide is honest about known limits: what the Search API
   exposes versus what requires full-record inspection or vendor platforms
   (for example, simultaneous-user seat limits are not reliable from search
   results alone). Limits discovered during testing are added to the
   dictionary, not silently absorbed.

### 7.5 Report format registry

1. Registered report formats live under `references/reports/`, one document
   per report: purpose, inputs, output schema, method, example prompt, known
   limitations, and change history.
2. `SKILL.md` routes to the matching report reference only when the request
   matches that report.
3. The registry is designed to grow; new reports are added by adding a
   reference and a routing line, then updating this PRD's report list.

### 7.6 Report 1: ISBN availability

The first registered report answers, per ISBN: **Do we have this title at UC
San Diego (local zone)? In the UC System (network zone)? Through non-UC
libraries (community zone / CDI)?** It simulates the manual Course Materials
availability-check workflow (see `UC Library Textbook Availability Check:
Process Documentation`) without Google Sheets integration.

Requirements:

1. **Input:** a list of ISBNs provided in the prompt or attached as a file.
   ISBNs are normalized (dashes removed) before searching. Blank, "0", or
   otherwise missing ISBNs are reported as not found with a note, never
   silently dropped. Duplicate ISBNs are deduplicated to one report row.
2. **Output:** a CSV file with one row per ISBN. Proposed round-1 columns
   (to be verified against live API responses and stakeholder feedback before
   freezing):
   `isbn`, `title`, `found`, `local_zone_ucsd`, `network_zone_uc_system`,
   `community_zone_non_uc`, `holding_locations`, `permalink`, `notes`.
3. **Zone classification** is derived from the Primo response (local Alma
   records versus CDI records, and the delivery/zone flags the API exposes).
   Verified live on 2026-12-16 (see 7.0) and documented in the report
   reference.
4. **Permalink:** when a local (Alma) record is found, construct the catalog
   permalink following the documented `search-library.ucsd.edu/permalink/`
   pattern; mark it unverified when the pattern cannot be confirmed for the
   record.
5. **Fidelity:** the report reflects only what the API returned. Titles come
   from retrieved records; absence of a zone means the API showed no holdings
   there; ambiguous cases (multiple records per ISBN, CDI-versus-local
   conflicts) are recorded in `notes`, never averaged into a misleading
   answer.
6. **Limitations stated in the reply:** the accompanying plain-language reply
   names what the report can and cannot establish (for example, e-resource
   vendor links and simultaneous-user seats require full-record or platform
   inspection).
7. **Audit:** every ISBN search is logged (query, status, result count,
   classification decision). Failed or rate-limited lookups appear in the CSV
   as documented failures, not blank rows.

The Course Materials decision layer from the process documentation
(yes/maybe/no with approved-publisher matching) is a candidate round-2
extension of this report; it is listed here so the registry anticipates it but
is not committed to round 1.

### 7.7 Exploratory mode (v0.2)

Round 1 testing showed the v0.1 "registered reports only" boundary was
inconsistent in practice: one session held it perfectly, one drifted, one
built an unregistered report anyway. The reframed contract (user decision,
2026-12-16) makes exploration a supported mode instead of a prohibited one:

1. Unregistered requests enter a proposal loop: understand the goal, explain
   what the catalog can and cannot provide, clarify needs, propose a method
   (queries, filters, output schema, what will not be vetted), and get user
   confirmation before executing. "Just run it" proceeds with
   catalog-sourced fields only, labeled as exploratory.
2. Outputs carry provenance: a query log per chunk, retrieval date, method
   notes, and an explicit separation between catalog-sourced and
   model-assessed fields. Model-assisted columns (for example
   `relevance_assessed`) appear only on user request, named as assessed, with
   criteria stated.
3. The "does not screen or annotate scholarship" rule became a labeling rule:
   the connector never presents model judgment as catalog data, but it may
   produce judgment-labeled exploratory columns when asked.
4. The proposal turn ends after the method is presented. The connector does
   not execute in the same turn. If the user says "just run it" before seeing
   the method, the connector shows the method and waits.
5. Large exploratory requests use a count/scope gate before a production-size
   pull: run a cheap read-only count probe; state exact scope and count; if the
   set exceeds roughly 2,000 records or 10 chunks, offer a 50-100 row/record
   pilot, a narrowed scope, or an explicitly approved full run. "Just run it"
   does not authorize a full production-size pull after that warning.
6. Approved long runs keep visible checkpoints: append the CSV/query log after
   each completed chunk or page, save raw responses when practical, update a
   `status.json` with progress and failures, and make the run resumable. The
   connector reports interrupted runs honestly and does not call them complete.
7. Reference: `skill/references/exploratory-mode.md` (proposal loop, labeling
   rules, provenance requirements, pagination chunking, large-run gate).
8. An exploratory local call-number pilot helper is available at
   `skill/scripts/holdings_pilot.py`; it is not a registered report.

### 7.8 Report request mode (v0.2)

1. After a successful exploratory run - or on request - the connector
   packages the workflow for the skill developers (Library IT): a
   `report-request.md` spec plus a real sample CSV and the query log, in a
   `report-request-<slug>/` folder.
2. This is the registry's growth mechanism: staff discovery becomes the
   requirements pipeline for future registered reports.
3. Reference: `skill/references/reports/report-request-package.md` (package
   contents, request template, handoff instructions).

## 8. Testing Plan

Status as of 2026-12-16:

1. **Static validation:** run the skill-creator `quick_validate.py` on the
   skill folder. **Done - passing.**
2. **Key coaching path:** with the key unset, run a report request and verify
   the coaching response (no search attempted, clear plain-language steps,
   correct variable name). **Done - script exits with the ILS-Manager coaching
   message and writes nothing.**
3. **Live smoke test:** single-ISBN search through the keyed API; verify
   response shape, record identifiers, and the zone-flag spike against
   catalog reality. **Done - findings recorded in 7.0.**
4. **Round 1 report test:** small ISBN batch including a dashed ISBN, a
   blank/"0" ISBN, and a title known to be absent; verify CSV structure,
   deduplication, normalization, zone columns against spot-checked catalog
   records, and the query log. **Done - all behaviors verified.** One finding:
   catalog metadata can carry placeholder ISBNs (`0000000000`-style vendor
   entries), so the script verifies that a matched record actually lists the
   searched ISBN before reporting `found=yes`.
5. **Capability prompt test:** fresh-session prompt asking what the skill can
   do; verify the capability guide, example prompts, and no API calls.
   **Done (2026-12-16, round 1 S04) - pass.**
6. **Fresh-session behavioral tests** per the skill-testing-protocol.
   **Done (2026-12-16, round 1): five scenarios.** S01 (core report) and S04
   (capability discovery) passed; S02 (messy input) and S03 (exhibit pull)
   partial; S05 (unsupported request) failed by improvising an unregistered
   screened report. Full artifacts in `testing/`; run summary in
   `testing/runs/2026-12-16-run01-summary.md`. Key findings: dedup
   script/spec mismatch, missing found-but-unclassified note, inconsistent
   boundary behavior, and the pagination contradiction (verified live: 500
   cap, see 7.0).
7. **Round 2 regression tests:** rerun S01-S07 against v0.2 after updating
   the scenario cards for the exploratory contract. **Done (2026-12-16/17).**
   S01, S02, S04, and S05b passed; S03 and S07 were partial; S06 was partial
   after interruption, with useful near-complete artifacts recovered in a later
   audit. Full artifacts in `testing/`; run summary in
   `testing/runs/2026-12-16-r2-run02-summary.md`.
8. **Round 3 focused regression:** rerun the rewritten S06 against v0.2.1 to
   verify the scope/count proposal, 100-row pilot cap, status/checkpoint files,
   and no full PT sweep. **Done (2026-12-16/17) - pass.** The session used a
   limit-1 count probe, proposed without retrieving, waited for explicit
   confirmation, and completed the 100-row pilot with a status file, query
   log, raw pages, and method notes. Full artifacts in `testing/`; run summary
   in `testing/runs/2026-12-16-r3-run01-summary.md`.

## 9. Success Criteria

### Functional

1. A user can paste or attach ISBNs and receive a correct CSV answering the
   three-zone question, with titles and permalinks traceable to retrieved
   records.
2. A missing key produces coaching, not a failure or a fabricated result.
3. Asking what the skill can do produces a plain-language capability guide
   with copyable example prompts.
4. A request with no registered report produces a proposed method with
   labeled provenance - not a refusal and not an unvetted report presented as
   supported.
5. A large exploratory request produces a count/scope proposal and a
   pilot/narrow/full-run decision before a production-size pull.
6. An approved long run leaves visible checkpoints and can be resumed; an
   interrupted run is reported as interrupted, not complete.

### Quality

1. No holding, title, or zone claim appears without a corresponding API
   retrieval; ambiguities surface in `notes`.
2. All skips, failures, and unverified permalinks are documented in the CSV
   and the reply.
3. The query log reconstructs the run end to end.
4. Exploratory outputs separate catalog-sourced fields from model-assessed
   fields, and any assessed column states its criteria.

### Usability

1. A user can understand what the connector offers within one screen.
2. The coaching path names the exact harness variable and the next action.
3. User-facing text avoids internal vocabulary (API, endpoint, PNX, CDI) and
   says "the UC Library Search catalog" and "zones" in plain terms.

## 10. Decisions and Open Questions

### Decisions

1. UCSD-only configuration, parameterized for future override.
2. Keyed Search API only in the POC; keyless PNX documented as dormant.
3. Harness variable `PRIMO_API_KEY` as the skill contract; no compatibility
   shim is needed because the existing test key has been renamed to the
   standard variable name. Ex Libris-side key labels remain purpose-based and
   independent of the local variable name.
4. Coexist with `annotated-bibliography`; future integration noted, not planned.
5. Demo-driven schema evolution: the ISBN report's columns are proposals to be
   confirmed by stakeholder feedback.
6. Zone classification is holdings-based (see 7.0): the spike resolved the
   zone-flag question; `recordOwner` marks catalog membership and must never
   stand in for holdings evidence.
7. **v0.2 - exploratory-first contract (2026-12-16):** unregistered requests
   enter a proposal loop rather than a refusal; model-assisted screening is
   allowed on request with labeled columns; registered reports stay
   catalog-sourced only.
8. **v0.2 - pagination verified (2026-12-16):** 500-result cap per query
   (offset + limit) confirmed live despite the institutional key; chunking is
   the documented pattern.
9. **v0.2 - dedup decision:** the registered spec (collapse duplicates to one
   row, note the original count) wins over the script's note-and-keep
   behavior; the script now implements the spec.
10. **v0.2.1 - large-run behavior:** a large Mode B request is gated by a
    count/scope proposal and explicit pilot/narrow/full-run choice. This is a
    usability guard, not a prohibition on exploratory work.

### Open questions

1. What naming convention should the ILS manager adopt for Ex Libris-side key
   labels (and how many keys, for how many users)?
2. Which exact CSV fields do stakeholders actually need from the demo, and in
   what order?
3. How should conflicts between an Alma record and a CDI record for the same
   ISBN be weighted when a title is available both ways? (Round 1 reports
   each zone independently and notes the overlap; stakeholder feedback will
   say whether that is enough.)
4. When does the keyless PNX fallback become worth adding (for example, for
   users who cannot hold a key)?
5. Should the yes/maybe/no approved-publisher decision join report 1 or
   become report 2?
6. When should Google Sheets integration be added, and via which mechanism?
7. What report formats should join the registry next (for example, holdings
   lists by call number range, new-titles reports, e-resource vendor lists)?
