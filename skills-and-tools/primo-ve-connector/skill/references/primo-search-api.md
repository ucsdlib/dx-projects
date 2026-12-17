# Primo Search API Reference (Keyed)

Read this file before any API execution. Everything in the "Verified UCSD
configuration" and "Verified zone and holdings findings" sections was confirmed
live against UC San Diego's Primo VE instance on 2026-12-16 using the keyed
Search API. The remaining parameter, query, filter, and pagination rules are
drawn from the documented Ex Libris Primo Search API contract.

This file covers only the keyed Search API. The keyless PNX REST path is
dormant in this phase and documented separately in
[primo-pnx-api.md](primo-pnx-api.md).

## Documented API

`GET https://api-na.hosted.exlibrisgroup.com/primo/v1/search` (JSON output).
Documentation: Ex Libris Developer Network, Primo Search API.

## Activation and Authentication

1. Read the key from the harness environment variable `PRIMO_API_KEY`.
2. If it is missing, coach the user per SKILL.md's Key Activation section and
   stop. Key requests go through the Library's ILS Manager, not the Ex Libris
   Developer Network.
3. Never hard-code, echo, or log the key. Send it as the `apikey` parameter.
4. On HTTP 401, report that the key was rejected; suggest confirming it with
   the ILS Manager.

## Verified UCSD Configuration

Use UC San Diego's instance values unless the user explicitly overrides them:

| Parameter | Value | Notes |
|---|---|---|
| Base URL | `https://api-na.hosted.exlibrisgroup.com/primo/v1/search` | Hosted mount |
| `vid` | `01UCS_SDI:UCSD` | UCSD Primo VE view |
| `inst` | `01UCS_SDI` | UCSD institution code |
| Catalog tab | `tab=default_tab&scope=default_scope` | Library Catalog tab: Alma records only, no community zone |
| Everything tab | `tab=ArticleBooksEtc&scope=ArticlesBooksEtc` | Alma records plus community-zone (CDI) records |

Verified tab findings:

- `tab` and `scope` must be paired correctly; a mismatched pairing (for
  example, `scope=ArticleBooksEtc`) returns HTTP 500.
- The catalog tab returns Alma records only; the same query in the Everything
  tab adds community-zone records. Reports that answer "through libraries
  beyond UC?" must use the Everything tab.
- `ArticleBooksEtc` searches are fast (a few seconds); keep a 120-second
  client timeout for complex queries.

## Parameter Recipe

```
GET https://api-na.hosted.exlibrisgroup.com/primo/v1/search?
    vid=01UCS_SDI:UCSD&tab={TAB}&scope={SCOPE}&inst=01UCS_SDI
    &q={URL-ENCODED QUERY}&offset=0&limit={PAGE SIZE}
    &qInclude={OPTIONAL FILTERS}&qExclude={OPTIONAL EXCLUSIONS}
    &lang=eng&sort=rank&pcAvailability={true|false}&apikey=${PRIMO_API_KEY}
```

- URL-encode the complete `q` value.
- Use `offset=0`, `limit=20`, `sort=rank` as a reproducible initial page.
  The ISBN report uses `limit=50` to capture all records for one ISBN in a
  single page.
The holdings pilot uses `sort=title` because page order should be stable when a
run resumes. Both `rank` and `title` were accepted in a live probe on
2026-12-17; do not assume any sort is immutable if results are added or updated
between runs.

## Query Syntax

```
q=<field>,<precision>,<value>
```

Multiple field clauses are separated by semicolons. Useful components:

| Component | Values | Example |
|---|---|---|
| Field | `any`, `title`, `creator`, `sub`, `isbn` | `isbn,contains,9780135188743` |
| Local holdings | `holding_call_number` | `holding_call_number,begins_with,PT1021` |
| Precision | `exact`, `begins_with`, `contains` | `title,exact,"AI ethics"` |
| Boolean operator within a value | `AND`, `OR`, `NOT`; group with parentheses | `any,contains,("AI ethics" OR "machine learning")` |
| Field-clause operator | `AND`, `OR`, `NOT`; defaults to `AND` | `title,contains,pop music,AND;sub,contains,korean` |

- Quote phrases that must remain together; parenthesize OR groups.
- A semicolon separates field clauses, so it must not occur inside a clause
  value.
- ISBN values are matched after dash normalization; send the digits only.

**Verified local call-number field (2026-12-17):** the Search API accepts
`holding_call_number,begins_with,<prefix>` and returns records whose UCSD
holdings begin with that call-number prefix. A `PT` probe returned the same
result count on the Library Catalog and Everything tabs and identified local
Alma results, so it is suitable for local holdings pilots. It is not a general
title/keyword search and does not expose circulation history. It has been used
successfully for PT holdings retrieval, but other prefixes should be tested
before becoming a registered report.

## Filter Translation

`qInclude` and `qExclude` use `<facet_category>,exact,<facet_name>`, joined by
the literal separator `|,|`:

| Goal | Filter |
|---|---|
| Peer-reviewed only | `facet_tlevel,exact,peer_reviewed` |
| Articles only | `facet_rtype,exact,articles` |
| Publication years YYYY-YYYY | `facet_searchcreationdate,exact,[YYYY TO YYYY]` |

**Critical warning:** never use the UI deep-link date form
(`searchcreationdate,include,2022|,|2026,lk`) through the API; it silently
returns zero results. Use the bracket form. Any filter that cannot be
translated confidently must be applied during screening and logged.

## Pagination

1. Begin with `offset=0`.
2. Read `info.total`, but do not assume it measures relevance.
3. **Verified 2026-12-16:** requests beyond 500 total results
   (`offset + limit`) are rejected with HTTP 401 "Restricted offset for guest
   users" even with a valid institutional key. The earlier claim that keyed
   requests can reach 2000 was wrong for this key tier.
4. For large result sets, chunk the query - by year range or facet - so each
   request stays within 500, and log each chunk separately. Seven year-pair
   chunks retrieving 2,010 records verified full recall in round 1 testing.

## Verified Zone and Holdings Findings (2026-12-16)

These are the verified rules the connector's classification uses. A UC Library
Search result set can mix record types; classify per record, then aggregate:

| Signal | Meaning | Use |
|---|---|---|
| `pnx.control.recordid` starts with `cdi_` | Community-zone record (metadata aggregated from beyond UC) | Community-zone column; metadata-only |
| `delivery.recordOwner == "01UCS_NETWORK"` | Bib record lives in the shared UC network-zone catalog | Catalog membership, not holdings |
| `delivery.bestlocation.organization == "01UCS_SDI"` | A UCSD holding is attached (physical or electronic) | Local-zone column |
| `delivery.holding[].organization == "01UCS_SDI"` | Additional UCSD locations beyond the "best" one | Local-zone column and location detail |
| `delivery.almaInstitutionsList[].instName` | Other UC campuses holding the title (UCSD itself is the searching institution and is generally absent) | UC-system column |

Verified behavioral notes:

1. **A network-zone bib record can carry UCSD holdings.** `recordOwner`
   identifies where the bib record lives, not who owns material. Holdings
   fields (`bestlocation`, `holding`) are the evidence for the local-zone
   column; `recordOwner` alone must never produce a "yes" for UCSD.
2. **The same title can appear as both an Alma record and community-zone
   records.** Aggregate across all records for the ISBN; report each zone
   independently.
3. **Electronic-only Alma records may have a null `recordOwner` and empty
   holdings.** Treat them as found-but-unclassified unless another signal
   applies, and note the ambiguity.
4. **`almaInstitutionsList` entries carry `availabilityStatus` per campus**
   (for example, `available_in_institution`); keep entry existence as the
   UC-system signal for round 1.

## Permalinks

Verified pattern for Alma records:

```
https://search-library.ucsd.edu/permalink/01UCS_SDI/1be9fsd/alma{MMS_ID}
```

where `{MMS_ID}` is the digits of `pnx.control.recordid` after the `alma`
prefix. The `1be9fsd` segment is UCSD's constant; verified to resolve (HTTP
302) on 2026-12-16. Only construct permalinks for record IDs matching
`^alma[0-9]+$`; community-zone records have no verified permalink pattern and
must be left blank rather than guessed.

## Troubleshooting

| Symptom | Likely cause | Action |
|---|---|---|
| HTTP 401 | Missing or rejected key | Follow the Key Activation coaching; confirm with ILS Manager |
| HTTP 401 "Restricted offset for guest users" on a keyed request | Pagination past 500 results | Chunk the query; see Pagination |
| HTTP 400, empty body | Malformed `q` | Check field/precision prefix, phrase quotes, OR groups, no semicolons in values |
| HTTP 404 | Wrong resource path | Use exactly `/primo/v1/search` |
| HTTP 500 | Mismatched `tab`/`scope` pairing, or transient server error | Fix the pairing; retry once after a short delay |
| Zero results with a date filter | UI deep-link date form | Use `facet_searchcreationdate,exact,[YYYY TO YYYY]` |
| Zero results on an expected-held ISBN | Wrong tab/scope, or ISBN variant mismatch | Retry in the Everything tab; check the record's own identifier list |

## Logging

Every request must log: timestamp, endpoint, complete query parameters (key
redacted), HTTP status, `info.total`, returned doc count, and any retry or
manual-filter translation. The ISBN report script writes this log
automatically when `--log` is supplied.

## Source Notes

- Ex Libris Primo Search API parameter contract (Ex Libris Developer Network).
- Live verification against UCSD's instance, 2026-12-16 (spike recorded in the
  project PRD).
