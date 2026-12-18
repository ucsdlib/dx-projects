# Primo VE Connector Product Requirements Document

**Version:** 0.1 draft
**Date:** 2026-12-16
**Skill:** `primo-ve-connector`
**Status:** v0.1 skill implemented; round 1 testing in progress. This document
is the build contract and record of verified decisions.

## 1. Summary

`primo-ve-connector` is a TritonAI Harness skill that connects to the Primo VE
API and turns catalog data into useful reports. It is a generalized extraction
of the Primo API knowledge embedded in `annotated-bibliography`, repositioned as
a data-utility skill rather than a research skill: it does not screen, annotate,
or synthesize scholarship; it searches, retrieves, explains, and reports -
through vetted registered reports, guided exploratory catalog work, and report
request packages for recurring needs.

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
  can reach, executes registered report workflows, guides exploratory work
  beyond the registry, and produces files (including report request packages
  for successful exploratory workflows).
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
- **v0.2 documentation updates (2026-12-17):** the API dictionary is now the
  single authoritative field reference - verified availability vocabulary,
  delivery/PNX record field dictionary, institution code table (harvested from
  API-returned names), and a collections-strategist field map. Syntax verified
  live (sorts, facets, pagination, error codes; see `testing/`). Capability
  discovery updated for collections strategists. Keyless PNX path deprecated
  and archived at the repository level; the keyed Search API is the only
  supported connection.
- **2026-12-17 expansion:** the skill added the exploratory mode (Mode B) and
  report request packages (Mode C) with supporting references
  (`capability-discovery.md`, `exploratory-mode.md`,
  `report-request-package.md`), a holdings pilot script
  (`scripts/holdings_pilot.py`), and new live-verified API findings recorded
  in Section 7.0. The project `skill/` directory was re-synced from the
  installed skill on 2026-12-17.
- **2026-12-18 cross-reference and institution harvest:** the API dictionary
  was cross-checked against the official Search Output page and OpenAPI
  parameter list; the response envelope, cited/citing retrieval contract,
  and out-of-scope parameters were documented, and a 58-probe harvest
  completed the Institution Code Table (all 9 UC campuses, 22 of 23 CSU
  campuses; Cal Maritime unobserved). Verified findings are in 7.0.

## 4. Goals

1. Execute reliable, auditable searches against the keyed Primo Search API
   using UC San Diego's instance configuration.
2. Tell users, clearly and in plain language, what catalog data the connector
   can reach, with example prompts they can copy.
3. Ship a growing registry of report formats, starting with the ISBN
   availability report.
4. Handle the missing-key path as a coaching moment, not a failure.
5. Keep every output faithful to what the API actually returned, with
   documented limitations and a query log.
6. Build the foundation for later workflows (Google Sheets integration, more
   report formats, record retrieval) without committing to them now.

## 5. Non-Goals

- No keyless PNX fallback in the POC. The keyed path is the only execution
  path; as of 2026-12-17 the keyless PNX path is deprecated (archived at the
  repository level), not merely dormant.
- No Google Docs or Google Sheets integration in round 1. The demo simulates
  the manual workflow's catalog checks only.
- No multi-institution generalization. Configuration is parameterized but
  defaults to UC San Diego, and all expected users are UCSD Library staff.
- No research features: no screening, annotation, themes, or citation
  verification beyond what a report requires.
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
5. **Pagination cap (2026-12-16).** Keyed requests beyond 500 total results
   (`offset + limit`) are rejected with HTTP 401 "Restricted offset for guest
   users". The earlier assumption that keyed requests could reach 2000 is
   wrong for this key tier; large pulls must chunk the query (for example, by
   year range) and log each chunk separately. Seven year-pair chunks
   retrieving 2,010 records verified full recall in round 1 testing.
6. **Call-number retrieval and sort (2026-12-17).** The Search API accepts
   `holding_call_number,begins_with,<prefix>` for local holdings retrieval and
   `sort=title` for stable page order across resumed runs. Verified via the
   holdings pilot (`scripts/holdings_pilot.py`) with a `PT` prefix; other
   prefixes are untested.
7. **Institution facet filtering and numeric codes (2026-12-18).**
   `qInclude=facet_institution,exact,<numeric-code>` filters a result set to
   one institution; the facet exposes the 9 UC campuses only, and the numeric
   code map (view-scoped to `01UCS_SDI:UCSD`) is in the Institution Code
   Table. The alphabetical owner-code form is accepted but returns an
   inconsistent doc set. CSU presence remains visible only through
   `otherInstDelivery`. Raw harvest: `testing/2026-12-18-institution-code-harvest.md`.
8. **Response envelope and contract cross-reference (2026-12-18).** Every
   response carries `info` (`totalResultsLocal`/`totalResultsPC`, with -1 as
   the no-PC marker), a response-level `facets` array (the source for
   `qInclude` value harvesting), `highlights`, `timelog`, and
   `facetsCacheKey`. The official contract also documents cited/citing
   retrieval via `qInclude` with `FETCH-` keys (contract-only, unverified
   live), the `X-Exl-Api-Remaining` governance header (now logged), and an
   HTTP 400 for malformed requests (not reproduced; malformed `q` returned
   200 with 0 results).
9. **Electronic access is scope-dependent (2026-12-18).** An Alma-E +
   `not_restricted` signal on a network-zone record that appears only in the
   Everything tab does not mean UCSD has activated the electronic collection.
   The authoritative check is the catalog-tab facet filter
   `qInclude=facet_tlevel,exact,online_resources` - the web UI's own
   "Available online" definition, verified against a 7-ISBN probe. Also
   verified the same day: omitting `pcAvailability` defaults to `false` and
   drops metadata-only community-zone records, so the report script sends
   `pcAvailability=true` explicitly.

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
2. The keyless PNX REST path is **deprecated** (2026-12-17): removed from
   `skill/`, archived at the repository level for reference only, and not
   exercised by the POC.
3. Later endpoints (record retrieval by ID, additional Primo VE surfaces) are
   added to the dictionary when a registered report needs them.
4. Every execution logs endpoint, query, status, result counts, and any skips
   or retries, using the annotated-bibliography logging conventions.

### 7.4 Capability discovery

1. The skill's entrypoint carries a concise capability summary. When the skill
   is activated without a concrete task, or the user asks what it can do, the
   skill presents its three paths - registered reports, exploratory catalog
   work, and report request packages - with copyable example prompts. Detailed
   discovery routes to `references/capability-discovery.md`.
2. Capabilities are stated in terms of data reachable through the API (search
   the catalog by keyword or ISBN; report title, holdings, and zone
   membership; produce CSV files), never in terms of API mechanics.
3. The capability guide is honest about known limits: what the Search API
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
4. Successful exploratory runs can be packaged as report requests (see 7.7)
   to feed this registry.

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
   silently dropped. Duplicate ISBNs are deduplicated to one report row, with
   the collapsed count recorded in that row's notes. Records found without any
   zone signals are noted as likely electronic-only or otherwise unclassified.
2. **Output:** a CSV file with one row per ISBN. Proposed round-1 columns
   (to be verified against live API responses and stakeholder feedback before
   freezing):
   `isbn`, `title`, `found`, `local_zone_ucsd`, `network_zone_uc_system`,
   `ucsd_available_online`, `community_zone_non_uc`, `holding_locations`,
   `permalink`, `notes`.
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

### 7.7 Exploratory mode and report request packages

Beyond the registered registry, the skill supports two adjacent workflows
(added 2026-12-17):

1. **Exploratory mode (Mode B).** For requests matching no registered report,
   the skill does not stop at "unsupported": it clarifies the goal and scope,
   explains in plain language what the catalog can and cannot provide, runs a
   cheap count probe for unknown result sets, and presents the exact method,
   chunking plan, runtime estimate, and output schema before executing. Large
   jobs (roughly over 2,000 records or 10 chunks) require an explicit
   pilot-versus-full-run decision. Every query is logged, output is written
   per chunk with a resumable status file, and all output separates
   catalog-sourced fields from any model-assessed fields (the latter only on
   request, named with an `_assessed` suffix and stated criteria).
2. **Report request packages (Mode C).** After a successful exploratory run,
   the skill can package the workflow as `report-request-<slug>/` containing
   the request document, a sample CSV from the actual run, and the query log,
   for the skill developers to register in a future version.

Both modes inherit the report contract in 7.6: read-only access, faithful
reporting, documented skips, and full query logs.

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
   **Pending - requires a fresh session after the renamed `PRIMO_API_KEY`
   variable propagates.**
6. **Fresh-session behavioral tests** per the skill-testing-protocol once the
   interaction surface stabilizes. **Pending.**

## 9. Success Criteria

### Functional

1. A user can paste or attach ISBNs and receive a correct CSV answering the
   three-zone question, with titles and permalinks traceable to retrieved
   records.
2. A missing key produces coaching, not a failure or a fabricated result.
3. Asking what the skill can do produces a plain-language capability guide
   with copyable example prompts.

### Quality

1. No holding, title, or zone claim appears without a corresponding API
   retrieval; ambiguities surface in `notes`.
2. All skips, failures, and unverified permalinks are documented in the CSV
   and the reply.
3. The query log reconstructs the run end to end.

### Usability

1. A user can understand what the connector offers within one screen.
2. The coaching path names the exact harness variable and the next action.
3. User-facing text avoids internal vocabulary (API, endpoint, PNX, CDI) and
   says "the UC Library Search catalog" and "zones" in plain terms.

## 10. Decisions and Open Questions

### Decisions

1. UCSD-only configuration, parameterized for future override.
2. Keyed Search API only in the POC; keyless PNX deprecated and archived
   (2026-12-17).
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

### Open questions

1. What naming convention should the ILS manager adopt for Ex Libris-side key
   labels (and how many keys, for how many users)?
2. Which exact CSV fields do stakeholders actually need from the demo, and in
   what order?
3. How should conflicts between an Alma record and a CDI record for the same
   ISBN be weighted when a title is available both ways? (Round 1 reports
   each zone independently and notes the overlap; stakeholder feedback will
   say whether that is enough.)
4. Resolved (2026-12-17): the keyless PNX fallback was deprecated rather than
   extended; users who cannot hold a key are coached through key activation,
   and missing keys produce documented skips.
5. Should the yes/maybe/no approved-publisher decision join report 1 or
   become report 2?
6. When should Google Sheets integration be added, and via which mechanism?
7. What report formats should join the registry next (for example, holdings
   lists by call number range, new-titles reports, e-resource vendor lists)?
