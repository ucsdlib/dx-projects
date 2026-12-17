# Primo Search API Syntax Verification - 2026-12-17

## Scope and Method

Target: UCSD's keyed Primo Search API (`https://api-na.hosted.exlibrisgroup.com/primo/v1/search`,
`vid=01UCS_SDI:UCSD`, Everything tab `tab=ArticleBooksEtc&scope=ArticlesBooksEtc` unless noted).
Baseline query: `q=sub,contains,creativity` (total 11,961 with `pcAvailability` unset).
Purpose: verify every parameter and syntax claim in
`skill/references/primo-search-api.md` that lacked live confirmation, and retest
claims that did not match the documented Ex Libris contract.

Probes were single `curl` requests with `offset=0`, `limit=1-3` (except
pagination-boundary probes), 120-second timeout, key sent as `apikey`.
Full log: [artifacts/2026-12-17-api-syntax-verification/query-log.csv](artifacts/2026-12-17-api-syntax-verification/query-log.csv).
The CSV is local-only because the repository ignores `*.csv`; the results
matrix below is the committed evidence trail.
Raw baseline response (for facet values):
[artifacts/2026-12-17-api-syntax-verification/baseline.json](artifacts/2026-12-17-api-syntax-verification/baseline.json).

## Already Verified Before This Run

- `sort=rank`, `sort=title` accepted (2026-12-17 probe); `sort=title` stable for
  the holdings pilot.
- `sort=date_d` (newest) and `sort=date_a` (oldest) visibly change ordering;
  `date_d` returns 2027 imprints first for the creativity subject query.
- `multiFacets=facet_rtype,include,books` matches the equivalent `qInclude`
  total; legacy `mfacets` and `facet=` are accepted but ignored.
- Requests past 500 total results are rejected with HTTP 401 on this key tier
  (2026-12-16 verified; retested today).
- `pcAvailability=true` does not suppress best-location data on either tab
  (100-record probes today: 21/100 UCSD bestlocations on the catalog tab, 24/100
  on the Everything tab, with and without the parameter).
- Zone/holdings classification signals, permalinks, year-facet include syntax,
  and the deep-link date-filter failure mode (2026-12-16).

## Results Matrix

| Probe | Expectation | Observed | Verdict |
|---|---|---|---|
| `sort=rank` | baseline ordering | 2023 relevance-led results | pass |
| `sort=title` | title ordering | alphabetical from `01 10 : creatividad...` | pass |
| `sort=author` | author ordering | author-led ordering | pass |
| `sort=date` | a date ordering | identical to `rank` ordering | **docs-listed value behaves as rank; use `date_d`/`date_a`** |
| `sort=date_d` | date-newest | 2027 imprints first | pass |
| `sort=date_a` | date-oldest | undated/oldest first | pass |
| `q=usertag,contains,creativity` | documented field | HTTP 200, 0 results (no user tags) | pass |
| `q=title,contains` (no value) | HTTP 400 per reference | HTTP 200, 0 results | **reference 400 row unconfirmed** |
| `q=creativity` (no field) | probe | HTTP 200, 0 results | no 400 |
| `q=title,exact` (no value) | probe | HTTP 200, 0 results | no 400 |
| `q=notafield,contains,creativity` | probe | HTTP 200, 0 results | no 400 |
| `q=title,contains,foo;bar` (semicolon in value) | documented limitation; 400? | HTTP 200, 0 results (clauses split) | no 400; semicolon still breaks the clause |
| `qInclude=facet_topic,exact,Creative Thinking` | documented category | HTTP 200, total 1,028 | pass |
| `qInclude=facet_creator,exact,Creativelive Inc` | documented category | HTTP 200, total 23 | pass |
| `qInclude=facet_domain,exact,Walter De Gruyter: Open Access Journals` | documented category | HTTP 200, total 8 | pass |
| `qInclude=facet_library,exact,6535-124157410006535` | documented category | HTTP 200, total 821 | pass |
| `qInclude=facet_lang,exact,dut` | documented category | HTTP 200, total 17 | pass |
| `qInclude=facet_lcc,...` | documented category | no `lcc` facet in this result set; skipped | untested |
| `qExclude=facet_rtype,exact,books` | total < baseline | HTTP 200, total 1,080 | works, see caveat |
| `qExclude=facet_searchcreationdate,exact,[2020 TO 2025]` | invalid category; ignored or 400 | HTTP 200, total 103 (unintended set) | **do not use date facets via qExclude** |
| `multiFacets=facet_rtype,include,books\|,\|facet_rtype,include,journals` | OR within category | total 10,967 = books 10,895 + journals 72 exactly | pass |
| `multiFacets=facet_rtype,exclude,books` | baseline - books | total 1,080 (same as `qExclude`), vs simple complement 1,066 | works; exclude runs 14 above simple complement |
| `multiFacets=facet_searchcreationdate,include,[2020 TO 2025]` | invalid category; ignored or 400 | HTTP 200, total 1,918 (unintended set) | **do not use date facets via multiFacets** |
| `pcAvailability=true` vs `false` | false = full-text records only | totals 12,253 vs 11,961 | pass |
| `fromDate=20261201000000` | recent catalog updates only | total 4,704 of 11,961 | pass |
| `skipDelivery` default vs `false` | delivery present | both: 2/2 docs with delivery, identical totals | pass (no change observed) |
| `conVoc=true` vs `false` | synonym expansion | identical totals 11,961 | accepted; no effect on this query |
| `offset=499&limit=1` | boundary pass | HTTP 200 | pass |
| `offset=500&limit=1` | 401 past 500 on this tier | HTTP 401 | pass |
| `tab=default_tab&scope=ArticlesBooksEtc` | mismatched pairing 500? | HTTP 200, Everything-like results | **cross-pairing with a valid scope name is accepted** |
| `tab=default_tab&scope=ArticleBooksEtc` (missing S) | 500 per Dec 16 finding | HTTP 500 | pass |
| `qInclude=notafacet,exact,x` | unknown facet | HTTP 200, total 11,746 (silently narrowed) | silently ignores unknown category; do not treat as validation |

## Findings That Change the Reference

1. **Bare `sort=date` is not a date sort in practice.** It returned the same
   ordering as `rank`. Date ordering must use `date_d` / `date_a`.
2. **HTTP 400 was not reproducible for malformed `q`.** Missing values, unknown
   fields, and semicolons inside values all returned HTTP 200 with zero results.
   The reference's "HTTP 400, empty body" troubleshooting row is unconfirmed.
3. **HTTP 500 comes from an invalid scope name**, not from tab/scope
   cross-pairing generally: `scope=ArticleBooksEtc` (missing S) returned 500,
   while `tab=default_tab&scope=ArticlesBooksEtc` returned 200.
4. **The creation-date facet is include-only via `qInclude`.** Sending it
   through `qExclude` or `multiFacets` does not error or get ignored; it returns
   unintended result sets (103 and 1,918 respectively). Date filtering must use
   `qInclude`.
5. **Exclude arithmetic is not an exact complement.** Both `qExclude` and
   `multiFacets exclude` excluded books to 1,080 while the simple complement
   (baseline 11,961 minus books 10,895) is 1,066. Verify totals empirically;
   do not derive them arithmetically.
6. **Unknown facet categories are silently ignored** (`qInclude=notafacet,...`
   returned the near-baseline 11,746, not zero or an error). A probe must check
   totals against a baseline, not just HTTP 200.
7. All documented facet categories with values present in the result set worked
   (`facet_topic`, `facet_creator`, `facet_domain`, `facet_library`,
   `facet_lang`). `facet_lcc` had no instance in this result set and remains
   untested.

## Untested / Out of Scope

- `personalization` (Primo Central only), `newspapersSearch`, `databases`,
  `journals` (Alma catalog-specific), `getMore` (Metalib) - not relevant to
  this connector's catalog workflows.
- On-premises guest-JWT path (UCSD is hosted).
- Keyless PNX REST API (dormant; separate reference file).
- `facet_lcc` filtering (no LCC facet present in the probe result set).
- Write operations (the connector is read-only by policy).

## Request Log (key redacted)

All probes used base `https://api-na.hosted.exlibrisgroup.com/primo/v1/search?vid=01UCS_SDI:UCSD&inst=01UCS_SDI&lang=eng&apikey=REDACTED` plus:

| Probe | Extra parameters |
|---|---|
| baseline / sort probes | `tab=ArticleBooksEtc&scope=ArticlesBooksEtc&q=sub%2Ccontains%2Ccreativity&offset=0&limit={1\|3}&sort={rank\|title\|author\|date\|date_d\|date_a}` |
| usertag | `...&q=usertag%2Ccontains%2Ccreativity&offset=0&limit=1` |
| malformed q probes | `...&q={title%2Ccontains\|creativity\|title%2Cexact\|notafield%2Ccontains%2Ccreativity\|title%2Ccontains%2Cfoo%3Bbar}&offset=0&limit=1` |
| qInclude facets | `...&q=sub%2Ccontains%2Ccreativity&offset=0&limit=1&qInclude={facet_topic\|facet_creator\|facet_domain\|facet_library\|facet_lang}%2Cexact%2C{value from baseline.json}` |
| qExclude probes | `...&q=...&offset=0&limit=1&qExclude={facet_rtype%2Cexact%2Cbooks\|facet_searchcreationdate%2Cexact%2C%5B2020+TO+2025%5D}` |
| multiFacets probes | `...&q=...&offset=0&limit=1&multiFacets={facet_rtype%2Cinclude%2Cbooks%7C%2C%7Cfacet_rtype%2Cinclude%2Cjournals\|facet_rtype%2Cexclude%2Cbooks\|facet_searchcreationdate%2Cinclude%2C%5B2020+TO+2025%5D}` |
| pcAvailability | `...&q=...&offset=0&limit=1&pcAvailability={true\|false}` |
| fromDate | `...&q=...&offset=0&limit=1&fromDate=20261201000000` |
| skipDelivery | `...&q=...&offset=0&limit=2&skipDelivery={unset\|false}` |
| conVoc | `...&q=...&offset=0&limit=1&conVoc={true\|false}` |
| pagination | `...&q=...&offset={499\|500}&limit=1` |
| scope pairing | `tab={default_tab}&scope={ArticlesBooksEtc\|ArticleBooksEtc}` with the standard `q` |
| unknown facet | `...&q=sub%2Ccontains%2Ccreativity&offset=0&limit=1&qInclude=notafacet%2Cexact%2Cx` |

## Follow-Ups

- Apply the corrections above to `skill/references/primo-search-api.md`
  (done in this run) and keep the CSV as the evidence trail.
- Recheck the pagination tier after any API-key change (the documented general
  limit rose to 2,000 in September 2026; this key remains at 500).
- Test `facet_lcc` against a query whose results actually carry LCC facets.
