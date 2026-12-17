# Primo VE Connector

Data-utility skill for the TritonAI Harness that connects to UC Library Search
(UC San Diego's Primo VE catalog) and turns catalog data into report files. It
runs vetted registered reports, helps staff explore what the catalog can do
when nothing registered fits, and packages successful exploratory workflows as
report requests for future registration. The first registered report answers,
per ISBN: **Do we have this title at UC San Diego? Elsewhere in the UC system?
Through libraries beyond UC?**

## Status

Experimental proof of concept, developed December 2026. The POC exists to show
stakeholders what catalog data is reachable and to help them define the report
formats they actually need. See [PRD.md](PRD.md) for scope, decisions, and the
open-questions list.

## Getting an API Key

The connector reads its key from the harness environment variable
`PRIMO_API_KEY`. Keys for UC San Diego Library use are issued and managed by
the **ILS Manager** - please direct all key requests and API-access questions
there rather than to the Ex Libris Developer Network. Once you have a key,
add it in the Harness as an environment variable named exactly
`PRIMO_API_KEY` (the key's label on the Ex Libris side can stay
purpose-specific, for example `primo_skill_testing`; only the local variable
name matters). Start a new session after saving, and the connector will
confirm the key works before running anything.

## Layout

- [PRD.md](PRD.md) - product requirements and decisions.
- `skill/` - the skill itself: `SKILL.md`, `references/` (the keyed Search API
  dictionary including the verified record-field and institution-code
  dictionaries, report specs, capability discovery, exploratory mode), and
  `scripts/` (report implementation).
- `primo-pnx-api.md` - deprecated keyless PNX REST documentation, archived at
  this level for reference only. The keyed Search API is the only supported
  connection (2026-12-17).

## Usage

Invoke `$primo-ve-connector` with an ISBN list, or run the report script
directly:

```bash
python skill/scripts/isbn_report.py isbns.txt -o report.csv --log run.jsonl
```

The script writes one CSV row per ISBN with title, found status, the three
zone columns, UCSD holding locations, a catalog permalink, and notes.
Duplicate input ISBNs collapse into one row with the collapsed count noted.
Zone classification and the permalink pattern were verified live against
UCSD's instance on 2026-12-16.
