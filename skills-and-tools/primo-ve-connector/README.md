# Primo VE Connector

## Overview

`primo-ve-connector` is a TritonAI Harness skill that connects to UC Library
Search (UC San Diego's Primo VE catalog) and turns catalog data into report
files. It serves collection strategists, selectors, and other Library staff
who need catalog answers as data: which titles we hold, where else they are
held, and what a candidate purchase list looks like against the catalog.

The skill works three ways. It runs vetted registered reports, it guides
exploratory catalog work when nothing registered fits the request, and it
packages successful exploratory workflows as report requests for future
registration. Every output separates what the catalog returned from any
assessed judgment, logs its queries, and states its limits in plain language.
It is strictly read-only against the ILS.

## Status

Exploratory pilot with limited automated and manual testing. Built and tested
in December 2026. The pilot exists to show stakeholders what catalog data is
reachable and to help them define the report formats they actually need. Seven
fresh-session scenarios passed automated behavioral testing on 2026-12-17
(registered reports, exploratory mode with its approval gate, capability
discovery); a 50-row output cap, faithful handling of ambiguous matches, and
the large-result approval gate all held. Human participant testing and a
broader regression set are still ahead. See [PRD.md](PRD.md) for scope,
decisions, and open questions, and
[testing/artifacts/2026-12-17-round2/runs/2026-12-17-round2-summary.md](testing/artifacts/2026-12-17-round2/runs/2026-12-17-round2-summary.md)
for the latest run.

## Getting Started

1. **Install the skill:** watch the walkthrough at
   [loom.com/share/02c4b666af434764b087082310e75ae4](https://www.loom.com/share/02c4b666af434764b087082310e75ae4).
2. **Add your API key:** the connector reads its key from the harness
   environment variable `PRIMO_API_KEY`. Keys for UC San Diego Library use are
   issued and managed by the **ILS Manager**; direct all key requests and
   API-access questions there rather than to the Ex Libris Developer Network.
   Add the key in the Harness under exactly that variable name, start a new
   session, and the connector will confirm the key works before running
   anything.
3. **Ask what it can do:** activate the skill and try the capability discovery
   prompt:

   > `primo-ve-connector` Please tell me what you can do with a detailed capability map.

   You will get a short plain-language map of the three paths below, with
   copyable example prompts, and no catalog queries will run until you choose
   one.

## Usage

Sample prompts with the shape of the output each produces. Abridged from the
2026-12-17 test round; full transcripts and files are in
[testing/artifacts/2026-12-17-round2/](testing/artifacts/2026-12-17-round2/).

**Registered reports - ISBN availability.** The first registered report
answers, per ISBN: do we hold it at UC San Diego, elsewhere in the UC system,
through libraries beyond UC?

> I've got a ISBN's in a file called `title-list.csv` in this folder. Can you check which ones UC San Diego already holds, which are available elsewhere in the UC system, and which we could only get through libraries beyond UC? Add your findings to the provided csv file.
> Please keep the output to 50 rows or fewer.

Expected results: one CSV row per unique ISBN with `found`, the three zone columns,
holding locations, and a catalog permalink; duplicate input rows collapse into
one row with the count noted; ambiguous matches are flagged in `notes`.

**Exploratory catalog work.** For requests that don't match with a registered report, the
connector defines the scope first, proposes a method, and waits for your
approval before large pulls.

> I'm reviewing our approval plan for environmental studies. Can you pull what
> the catalog has on water policy in the American West between 2015 and 2025
> into a spreadsheet? Cap it at 50 rows - I want a sense of coverage, not
> everything.

Expected: count probes on both catalog views (60 local records, about 3,260 in
the broader view), then creates a CSV whose columns are all catalog-sourced, with the
method and limits stated in the reply. A follow-up revision ("books only")
re-probes and delivers a separate CSV, leaving the original untouched. When a
scope is large, the connector stops at the gate and proposes a pilot or full
run.

**Report request packages.** After an exploratory run works well:

> This worked - turn it into a report request for the IT team.

Expected: a `report-request-<slug>/` folder containing the request document, a
sample CSV from the actual run, and the query log, ready to send to the skill
developers for registration in a future version.


## Layout

- [PRD.md](PRD.md) - product requirements, verified API findings, decisions,
  and open questions.
- `skill/` - the skill itself: `SKILL.md`, `references/` (the keyed Search API
  dictionary with verified record-field and institution-code dictionaries,
  numeric institution-facet codes, and the response-envelope reference,
  report specs, capability discovery, exploratory mode), and `scripts/`
  (report implementations).
- `testing/` - verification artifacts and fresh-session test rounds: scenario
  cards, reports, transcripts, fixtures, and run summaries.
- `primo-pnx-api.md` - deprecated keyless PNX documentation, archived for
  reference only. The keyed Search API is the only supported connection.

## Development Milestones

- **2026-12-16 - v0.1.** ISBN availability report implemented and passing
  round 1 tests (deduplication, normalization, missing-ISBN handling, zone
  classification). Live spike verified zone signals, permalinks, and the
  500-record pagination cap.
- **2026-12-17 - v0.2 and exploratory expansion.** API dictionary became the
  verified field reference (availability vocabulary, record fields,
  institution codes, strategist field map); syntax verified live. Exploratory
  mode and report request packages added with supporting references and a
  holdings pilot script. Keyless PNX deprecated.
- **2026-12-17 - round 2 testing.** Seven fresh-session scenarios passed,
  covering registered reports, exploratory mode's approval gate, and
  capability discovery. Tool time ran three to five minutes per scenario. One
  discovery: per-campus holdings are reachable via each record's
  `delivery.almaInstitutionsList`, verified live and flagged as a candidate
  registered report variant.
- **2026-12-18 - API contract cross-reference and institution harvest.** The
  reference was cross-checked against the official Ex Libris Search Output
  page and OpenAPI parameter list, adding the response-envelope reference
  (`info`, response-level `facets`, `highlights`, `timelog`), the
  cited/citing retrieval contract, and governance-header logging. A 58-probe
  harvest completed the Institution Code Table: all 9 UC campuses and 22 of
  23 CSU campuses are mapped (Cal Maritime remains unobserved), and numeric
  institution-facet codes now enable per-institution filtered queries.
- **Next.** Register a per-campus holdings variant, persist query logs at the
  exploratory probe stage, and use stakeholder feedback from the pilot demo to
  set the next report formats.
