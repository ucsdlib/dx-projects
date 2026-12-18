# Primo Search API Reference

All parameters, query syntax, filters, and pagination limits below are drawn from
the documented Ex Libris Primo Search API. This file pertains only to Primo
Search and not to any other Primo REST surface.

## Documented API

The Primo Search API is documented on the Ex Libris Developer Network:
`https://developers.exlibrisgroup.com/primo/apis/docs/primoSearch/R0VUIC9wcmltby92MS9zZWFyY2g=/`
(`GET /primo/v1/search`, JSON output).

## Activation and Authentication

Use this Primo Search pathway only when the skill directory contains `.env` and
that file defines `PRIMO_KEY`. If `.env` is absent or `PRIMO_KEY` is missing or
empty, skip this pathway and record the documented skip in the search log.

Load `PRIMO_KEY` from `skills-and-tools/annotated-bibliography/.env` at runtime
and send it as the hosted API key. Do not hard-code, echo, or log the key.

## Parameter Recipe

```
GET https://api-na.hosted.exlibrisgroup.com/primo/v1/search?
    vid={VIEW ID}&tab={TAB}&scope={SCOPE}&inst={INSTITUTION}
    &q={URL-ENCODED QUERY}&offset={PAGE OFFSET}&limit={PAGE SIZE}
    &qInclude={OPTIONAL FILTERS}&qExclude={OPTIONAL EXCLUSIONS}
    &lang=eng&sort=rank&pcAvailability=false&apikey=${PRIMO_KEY}
```

- Replace `{VIEW ID}`, `{TAB}`, `{SCOPE}`, and `{INSTITUTION}` with values
  configured for the target institution.
- URL-encode the complete `q` value.
- Use `offset=0`, `limit=20`, `sort=rank`, and `pcAvailability=false` as a
  reproducible initial page.
- Set a 120-second client timeout. Complex boolean queries can be slow.

## Query Syntax

The basic query format is:

```
q=<field>,<precision>,<value>
```

Multiple field clauses are separated by semicolons:

```
q=<field_1>,<precision_1>,<value_1>[,<operator_1>;<field_n>,<precision_n>,<value_n>...]
```

| Component | Values | Example |
|---|---|---|
| Field | `any`, `title`, `creator`, `sub`, `usertag` | `title,contains,home` |
| Precision | `exact`, `begins_with`, `contains` | `title,exact,"AI ethics"` |
| Boolean operator within a value | `AND`, `OR`, `NOT`; group with parentheses | `any,contains,("AI ethics" OR "machine learning")` |
| Field-clause operator | `AND`, `OR`, `NOT`; defaults to `AND` | `title,contains,pop music,AND;sub,contains,korean` |

- Quote phrases that must remain together.
- Parenthesize OR groups.
- A semicolon separates field clauses, so it must not occur inside a clause value.
- Prefer one fully formed `q` expression unless the strategy specifically requires
  separate fielded clauses.

## Filter Translation

`qInclude` and `qExclude` use:

```
<facet_category>,exact,<facet_name>
```

Join multiple facets with the literal separator `|,|`. The logical AND is applied
between facets. Useful categories include:

| Category | Meaning |
|---|---|
| `facet_rtype` | Resource type |
| `facet_topic` | Subject |
| `facet_creator` | Author |
| `facet_tlevel` | Availability |
| `facet_domain` | Collection |
| `facet_library` | Library name |
| `facet_lang` | Language |
| `facet_lcc` | Library of Congress classification |
| `facet_searchcreationdate` | Creation date |

| Goal | Filter |
|---|---|
| Peer-reviewed only | `facet_tlevel,exact,peer_reviewed` |
| Articles only | `facet_rtype,exact,articles` |
| Peer-reviewed articles | `facet_rtype,exact,articles\|,\|facet_tlevel,exact,peer_reviewed` |
| Publication years YYYY–YYYY | `facet_searchcreationdate,exact,[YYYY TO YYYY]` |

**Verified 2026-12-17:** every documented facet category with values present in
a result set worked (`facet_topic`, `facet_creator`, `facet_domain`,
`facet_library`, `facet_lang`; `facet_lcc` was not present in the probe set).
Three caveats from the same run:

- The creation-date facet is include-only via `qInclude`. Sending it through
  `qExclude` or `multiFacets` does not error or get ignored; it returns
  unintended result sets (103 and 1,918 respectively). Never filter dates
  through those two parameters.
- Excluding a facet is not an exact complement: `qExclude` and
  `multiFacets exclude` both left 14 more records than baseline-minus-included.
  Verify totals empirically rather than deriving them.
- An unknown facet category is silently ignored (near-baseline total, not zero
  or an error). Always compare filtered totals against a baseline probe.

**Critical warning:** do not use the UI deep-link date form
`searchcreationdate,include,2022|,|2026,lk` through the API. Use the bracket form
above. If a UI filter cannot be translated confidently, apply it during screening
and record that decision in the search log.

**Cited/citing retrieval (documented contract, not yet live-verified):** the
contract allows `qInclude=[facet_citing or facet_citedby],exact,cdi_[citation
key]` to retrieve the cited or citing references for a community-zone record.
The citation key is a `FETCH-...` value taken from `citedby`, `cites`, or
`citing` fields in a prior search response. None of the 2026-12-17 study
batches contained those fields, so this remains contract-only until a live
probe confirms the field names and key format. Attempt it only for explicit
citation-chain requests in a literature review, and report it as unverified if
the first probe finds no citation keys.

## Optional Parameters

| Parameter | Type / default | Behavior |
|---|---|---|
| `offset` | integer, `0` | Starting result offset. The documented ceiling is 2,000, but the verified ceiling for this skill's key is 500 total results; see Pagination. |
| `limit` | integer, `10` | Results per response. Recommended maximum is 50. |
| `sort` | string, `rank` | `rank`, `title`, `author`, `date`, `date_d` (newest), or `date_a` (oldest). Verified 2026-12-17: `date_d` and `date_a` visibly change ordering; bare `date` was accepted but returned ordering identical to `rank`, so use `date_d`/`date_a` for date ordering. |
| `pcAvailability` | boolean | `true` displays records without full text; `false` limits the response to full-text records. Primo VE commonly uses `false`. Verified 2026-12-17: `false` returned a smaller total than `true` on the same query. |
| `lang` | string, `eng` | Language. Use the format appropriate to the Primo version. |
| `fromDate` | string | Database-update cutoff in `YYYYMMDDHHMMSS` format. Verified 2026-12-17: `fromDate=20261201000000` returned 4,704 of 11,961 baseline records. |
| `multiFacets` | string | Include/exclude facets with OR logic between values and AND logic between categories. Verified 2026-12-17: `multiFacets=facet_rtype,include,books` matched the equivalent `qInclude` total, and books-OR-journals exactly equaled the sum of the single-value includes. The legacy spellings `mfacets` and `facet=` are accepted but ignored. |
| `newspapersSearch` | boolean | Enables newspaper search; pair with `pcAvailability=true`. |
| `newspapersActive` | boolean, `true` | Indicates whether newspaper search is active. |
| `skipDelivery` | boolean, `true` | Primo VE option to omit delivery data and improve speed. |
| `disableSplitFacets` | boolean, `true` | Primo VE option to omit facets and improve speed. |
| `conVoc` | boolean, `true` | Enables controlled-vocabulary synonym expansion. Disable when exact reproducibility is required. |
| `personalization` | string | Up to five semicolon-delimited Primo Central disciplines; boosts records in those disciplines. |
| `journals`, `databases`, `getMore` | string | Narrower or legacy options; use only when the script has a separate requirement for them. |

Verified parameter notes (2026-12-17): `skipDelivery` responses included
delivery data with the parameter unset and with `skipDelivery=false`
(identical totals either way; if delivery data is ever missing, retry with
`skipDelivery=false`), and `conVoc` true/false returned identical totals on a
subject probe, so leave its default unless exact-term behavior is required.

## Primo Record Fields (verified 2026-12-17)

The keyed Search API returns PNX-shaped records. Field inventory for screening,
link construction, and annotation (absorbed from the deprecated PNX reference):

| Field | Content | Use |
|---|---|---|
| `pnx.display.title` | Title | Screening |
| `pnx.display.creator`, `contributor` | Authors/editors | Screening, citations |
| `pnx.display.creationdate` | Publication year | Scope checks, date screening |
| `pnx.display.type` | Format (book, article, video, ...) | Format-coverage analysis |
| `pnx.display.subject`, `mesh` | Subject headings | Relevance classification, vocabulary discovery |
| `pnx.display.publisher`, `place`, `edition`, `series` | Publisher, place of publication, edition, series | Citation construction |
| `pnx.display.description` | Publisher description (books, some articles) | Content verification; description-level annotations |
| `pnx.display.contents` | Table of contents (books) | Chapter-level relevance and coverage claims |
| `pnx.addata.abstract` | Full abstract - present for articles AND many books | Primary first-pass verification source |
| `pnx.addata.doi`, `isbn`, `oclcid`, `lccn` | Identifiers | Cross-verification keys |
| `pnx.addata.source`, `volume`, `issue`, `pages`, `pub` | Venue data | Citation construction |
| `pnx.addata.ristype`, `format` | Machine-readable resource type | Format screening |
| `pnx.control.recordid` | `alma...` or `cdi_...` | UC Library Search permalink construction (Alma records); community-zone marker (`cdi_`) |
| `pnx.sort.creationdate` | Sortable publication year | Scope checks |
| `delivery.bestlocation`, `delivery.holding` | Local holdings: organization, call number, availability status | Retrieval guidance; human retrieval lists |
| `delivery.almaInstitutionsList` | UC-wide holdings: `instCode`, `instName`, `instId`, `availabilityStatus` per campus | Retrieval guidance |

**Availability vocabulary (verified 2026-12-17):** `delivery.availability`
contains one of `available_in_library` (physical copy attached), `not_restricted`
(electronic record present, no restriction), `unavailable` (attached but not
currently available, for example checked out), or `no_inventory` (no copies
attached - common for brand-new and network-zone records).

**Electronic-evidence rule (verified 2026-12-17):** search responses do not
carry working online URLs. "Digitally available" rests on
`delivery.deliveryCategory` containing `Alma-E` plus `availability`
`not_restricted`; actual links require full display or GetIt, which may be
restricted to signed-in or on-campus users. Never present a link the search
response did not return.

UC/CSU owner-code to institution-name mappings are maintained in the
primo-ve-connector skill's `primo-search-api.md` Institution Code Table; harvest
new codes from API-returned `instName` values, never by guessing.

## Response Envelope (verified 2026-12-17)

Every response carries these top-level keys beyond `docs`. Verified against the
primo-ve-connector availability-field-study batches
(`skills-and-tools/primo-ve-connector/testing/artifacts/2026-12-17-availability-field-study/`).

| Key | Contents | Use |
|---|---|---|
| `info` | `totalResultsLocal`, `totalResultsPC`, `total`, `first`, `last` | Paging arithmetic. `totalResultsPC` is `-1` when there are no Primo Central results (observed on catalog-tab queries); otherwise `total` equals Local + PC. |
| `facets` | Aggregated facet array, each entry `{name, values[]}` with `values[].value` and `values[].count` | Harvest candidate facet values here before translating them into `qInclude`/`multiFacets`. Distinct from per-doc `pnx.facets`. |
| `highlights` | Matched-term snippets keyed `termsUnion`, `subject`, `toc`, `description`, `title`, `addtitle`, `lds61` | Shows which field each search term matched; useful for relevance debugging. |
| `timelog` | Named timing stages with millisecond strings | Diagnostics only. |
| `facetsCacheKey` | Integer (observed `1299617233`) | Observed but semantics unmapped; do not rely on it. |

Facet-vocabulary caveat: the response `facets` array uses short names
(`tlevel`, `rtype`, `creationdate`, `topic`, `lang`) while `qInclude` expects
the `facet_`-prefixed contract names (`facet_tlevel`,
`facet_searchcreationdate`, etc.). Response `institution` values are numeric
codes; verified 2026-12-18 they are the exact values
`qInclude=facet_institution,exact,<code>` expects (UC campuses only; numeric
mapping in the primo-ve-connector Institution Code Table). `library` values
are compound codes; probe before use. Harvest values from the array, but
verify each harvested value actually filters as intended against a baseline
probe before using it in a report.

## Pagination

1. Begin with `offset=0` and `limit=20`.
2. Read `info.total`, but do not assume it represents the number of relevant
   results.
3. Continue only while returned results remain materially relevant to the search
   strategy.
4. Stop when `offset + limit >= min(500, info.total)` or relevance drops.
5. Log pages examined and the stop reason.

**Verified 500-result tier (2026-12-17, this skill's own `PRIMO_KEY`):** the
documented contract was updated in September 2026 to allow `offset + limit` up
to 2,000 for non-guest searches, but this key still returns HTTP 401
("Restricted offset for guest users") at `offset=500&limit=1` while
`offset=499&limit=1` (exactly 500 total results) succeeds. Treat 500 as the
hard ceiling and chunk larger searches by facet or year range; recheck only
after a key change.

## Troubleshooting

- **HTTP 401:** verify that `.env` exists and contains a non-empty, valid
  `PRIMO_KEY`.
- **HTTP 401 "Restricted offset for guest users":** pagination past 500 total
  results on this key tier. Chunk the query; see Pagination.
- **Unexpected zero results (no HTTP 400):** malformed `q` shapes — missing
  value, unknown field, or a semicolon inside a clause value — all returned
  HTTP 200 with 0 results on 2026-12-17. No HTTP 400 was reproduced. Rebuild
  `q` and re-probe against a known-good baseline.
- **HTTP 400:** documented for malformed requests in the OpenAPI contract.
  Not reproduced by 2026-12-17 probes (malformed `q` returned 200 with 0
  results), but treat a 400 as a request-syntax signal and rebuild `q`.
- **HTTP 404:** verify the exact `/primo/v1/search` resource path and base URL.
- **Zero results with a date filter:** use
  `facet_searchcreationdate,exact,[YYYY TO YYYY]`, not the UI deep-link date form.
- **30+ second query:** keep the 120-second timeout rather than simplifying the
  query prematurely.
- **HTTP 500:** most likely an invalid scope name (verified 2026-12-17: a
  misspelled scope returned 500 while a valid scope paired with the other tab
  returned 200). Fix the scope name and retry once; otherwise fail loudly while
  preserving the query and response context.

Every request should log the endpoint, complete query parameters, status,
`info.total`, the number of returned docs, and any retry or manual-filter
translation.
Log the `X-Exl-Api-Remaining` response header (governance threshold remaining
calls) on every request when present; it is the documented rate-limit signal.

## Source Notes

Ex Libris Primo Search parameter contract:
`https://developers.exlibrisgroup.com/primo/apis/docs/primoSearch/R0VUIC9wcmltby92MS9zZWFyY2g=/`

Search Output page (JSON/XML envelope samples) and Search API OpenAPI console
parameter list (Clarivate Developer Network), accessed 2026-12-18:
`https://developers.exlibrisgroup.com/primo/apis/search-output/`
and `https://developers.exlibrisgroup.com/console/?url=/wp-content/uploads/primo/openapi/primoSearch.json`

Live verification against UCSD's instance, 2026-12-16 and 2026-12-17: sort
behavior, facet include/exclude/multiFacets semantics, pagination tier and
boundary, `pcAvailability`, `fromDate`, `skipDelivery`, and error-code behavior.
Full probe matrix in `skills-and-tools/primo-ve-connector/testing/2026-12-17-api-syntax-verification.md`.
