# Primo Search API Reference (Keyed)

Read this file before any API execution. Everything in the "Verified UCSD
configuration" and "Verified zone and holdings findings" sections was confirmed
live against UC San Diego's Primo VE instance on 2026-12-16 using the keyed
Search API. The remaining parameter, query, filter, and pagination rules are
drawn from the documented Ex Libris Primo Search API contract.

This file is the connector's single authoritative reference for the keyed
Search API: request syntax, record fields, availability classification, and
institution codes. The keyless PNX REST path is deprecated (archived at the
repository level as `primo-pnx-api.md`, outside `skill/`) and must not be
called.

## Documented API

`GET https://api-na.hosted.exlibrisgroup.com/primo/v1/search` (JSON output).
Documentation: Ex Libris Developer Network, Primo Search API.
Current parameter contract:
https://developers.exlibrisgroup.com/primo/apis/docs/primoSearch/R0VUIC9wcmltby92MS9zZWFyY2g=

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
- The documented recommended maximum `limit` is 50. Larger single pages (for
  example, `limit=203` in the 2026-12-17 creativity run) have been accepted,
  but treat pages above 50 as unvetted and log the deviation.
- `pcAvailability` semantics per the documented contract: `true` displays all
  records even without full text; `false` displays full-text records only.
  The documented Primo VE default is `false`. Always send it explicitly so
  tab comparisons are reproducible.
  Verified 2026-12-17: `false` returned a smaller total than `true` on the
  creativity subject query, matching the documented full-text-only semantics.
- `skipDelivery` is a Primo VE parameter the docs default to `true`, yet
  observed responses include delivery data without sending it. If a response
  ever lacks the `delivery` block the classification needs, retry with
  `skipDelivery=false` and record the result.
- `fromDate=<YYYYMMDDHHMMSS>` filters to records updated in the library
  database since that timestamp; it is a catalog-update date, not a
  publication date, and is the right tool for incremental refresh pulls.
  Verified live 2026-12-17: `fromDate=20261201000000` returned 4,704 of 11,961
  baseline records.
- `conVoc` (controlled-vocabulary synonym expansion) defaults to `true` and
  made no difference on the 2026-12-17 subject probe. Leave the default unless
  a report needs exact-term behavior, and compare totals if it is changed.
- Hosted-gateway note from the documented contract: Primo sees the gateway's
  IP address, not the caller's, so IP-based Restricted Search Group behavior
  may differ from the UI. Flag any local-result set that looks narrower than
  the UI for the same query.

**Documented but out-of-scope parameters (contract cross-reference
2026-12-18):** these exist in the OpenAPI contract but have no connector use
case yet. Do not send them unless a report explicitly needs them, and mark any
use as unvetted.

| Parameter | Platform scope | Notes |
|---|---|---|
| `journals` | Alma customers | Journal-only search: `journals=any,{text or ISSN}` or `journals=letter,{initial}` |
| `databases` | Alma customers | Database-only search, same shape as `journals`; `letter` is classic Primo only |
| `newspapersSearch` | Newspapers | `true` requires pairing with `pcAvailability=true` |
| `newspapersActive` | Newspapers | Default `true`; indicates newspapers search is active |
| `personalization` | Primo Central only | Up to five semicolon-delimited disciplines boost matching PC records |
| `getMore` | Metalib only | Legacy; `0` or `1` to expand result count |

**Sort syntax (documented contract, verified live 2026-12-17):** the Search
API accepts `rank`, `title`, `author`, `date`, `date_d` (Date-newest), and
`date_a` (Date-oldest). `date_d` is the correct "most recently published"
sort; unlike catalog-alternative names such as `creationdate` or `st_date`,
it visibly changes result order. Use `date_d` for newest-first reports, and
verify the first page's `display.creationdate` values against the intended
ordering before filtering or selecting records.
Verified 2026-12-17: `author` and `title` sort distinctly; bare `date` was
accepted but returned ordering identical to `rank`, so date ordering must use
`date_d`/`date_a`, never bare `date`.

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
| Field (documented) | `any`, `title`, `creator`, `sub`, `usertag` | `title,contains,home` |
| Field (UCSD-verified extension) | `isbn` | `isbn,contains,9780135188743` |
| Local holdings (UCSD-verified extension) | `holding_call_number` | `holding_call_number,begins_with,PT1021` |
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
the literal separator `|,|`. Documented facet categories: `facet_rtype`
(resource type), `facet_topic` (subject), `facet_creator` (author),
`facet_tlevel` (availability), `facet_domain` (collection), `facet_library`
(library name), `facet_lang` (language), `facet_lcc` (LCC classification),
and, for inclusion only, `facet_searchcreationdate` (creation date).
All categories with values present in a result set were verified live
2026-12-17 (`facet_lcc` was not present in the probe set and remains untested).

| Goal | Filter |
|---|---|
| Peer-reviewed only | `facet_tlevel,exact,peer_reviewed` |
| Articles only | `facet_rtype,exact,articles` |
| Publication years YYYY-YYYY | `facet_searchcreationdate,exact,[YYYY TO YYYY]` |

**Critical warning:** never use the UI deep-link date form
(`searchcreationdate,include,2022|,|2026,lk`) through the API; it silently
returns zero results. Use the bracket form. Any filter that cannot be
translated confidently must be applied during screening and logged.

**`multiFacets` (documented contract, verified live 2026-12-17):** for OR
logic between facet values and AND logic between facet categories, send
`multiFacets=<facet_category>,<include|exclude>,<facet_name>`, also joined by
`|,|`. A live probe showed `multiFacets=facet_rtype,include,books` matching
the equivalent `qInclude` filtered total, while the legacy spellings
`mfacets` and `facet=` were accepted but ignored (totals identical to the
unfiltered baseline). This resolves the 2026-12-11 open loop that concluded
API-side facet filtering was impossible: the parameter name was wrong.
Verified OR logic 2026-12-17: books OR journals returned exactly the sum of the
single-value includes. Two caveats from the same run: excluding books produced
14 more records than the simple baseline-minus-books complement in both
`qExclude` and `multiFacets exclude`, so verify totals empirically rather than
deriving them; and an unknown facet category is silently ignored (near-baseline
total, not zero or an error), so always compare filtered totals against a
baseline probe.

**Date-facet misuse warning (verified 2026-12-17):** the creation-date facet is
include-only via `qInclude`. Sending it through `qExclude` or `multiFacets`
does not error or get ignored; it returns unintended result sets (103 and 1,918
respectively in the probe). Never filter dates through those two parameters.

**Institution facet filtering (verified 2026-12-18):**
`qInclude=facet_institution,exact,<numeric-code>` filters a result set to
records held by one institution. The numeric codes come from the response
`facets` array and are mapped in the Institution Code Table; they are
view-scoped to `01UCS_SDI:UCSD`. The facet exposes the 9 UC campuses only -
CSU presence is only visible through `otherInstDelivery`, not through this
facet. The alphabetical owner-code spelling
(`facet_institution,exact,01UCS_BER`) was accepted but returned an
inconsistent, mixed-campus doc set; use numeric codes only.

**Cited/citing retrieval (documented contract, not yet live-verified):** the
contract allows `qInclude=[facet_citing or facet_citedby],exact,cdi_[citation
key]` to retrieve the cited or citing references for a community-zone record.
The citation key is a `FETCH-...` value taken from `citedby`, `cites`, or
`citing` fields in a prior search response. None of the 2026-12-17 study
batches contained those fields, so this remains contract-only until a live
probe confirms the field names and key format. Attempt it only for explicit
citation-chain requests, and report it as unverified if the first probe finds
no citation keys.

## Pagination

1. Begin with `offset=0`.
2. Read `info.total`, but do not assume it measures relevance.
3. **Verified 2026-12-16:** requests beyond 500 total results
   (`offset + limit`) are rejected with HTTP 401 "Restricted offset for guest
   users" even with a valid institutional key. The earlier claim that keyed
   requests can reach 2000 was wrong for this key tier.
   The documented contract was updated in September 2026 to allow
   `offset + limit` up to 2,000 for non-guest searches. A 2026-12-17 retest on
   this key still returned HTTP 401 at `offset=500&limit=1`, so the 500-result
   tier remains in force for the connector regardless of the documented
   general limit. Recheck after any key change.
   The boundary itself was confirmed the same day: HTTP 200 at
   `offset=499&limit=1` (exactly 500 total results).
4. For large result sets, chunk the query - by year range or facet - so each
   request stays within 500, and log each chunk separately. Seven year-pair
   chunks retrieving 2,010 records verified full recall in round 1 testing.

## Response Envelope (verified 2026-12-17)

Every response carries these top-level keys beyond `docs`. Verified against
the availability-field-study batches; raw responses in
`testing/artifacts/2026-12-17-availability-field-study/`.

| Key | Contents | Use |
|---|---|---|
| `info` | `totalResultsLocal`, `totalResultsPC`, `total`, `first`, `last` | Paging and scope arithmetic. `totalResultsPC` is `-1` when there are no Primo Central results (observed on catalog-tab queries); otherwise `total` equals Local + PC. |
| `facets` | Aggregated facet array, each entry `{name, values[]}` with `values[].value` and `values[].count` | Harvest candidate facet values here before translating them into `qInclude`/`multiFacets`. Distinct from per-doc `pnx.facets`. |
| `highlights` | Matched-term snippets keyed `termsUnion`, `subject`, `toc`, `description`, `title`, `addtitle`, `lds61` | Shows which field each search term matched; useful for relevance debugging. |
| `timelog` | Named timing stages with millisecond strings (`PC_SEARCH_CALL_TIME`, `PRIMA_LOCAL_SEARCH_TOTAL`, etc.) | Diagnostics only; do not interpret for reports. |
| `facetsCacheKey` | Integer (observed `1299617233`) | Observed but semantics unmapped; do not rely on it. |

Facet-vocabulary caveats from the Everything-tab study batch: the response
`facets` array uses short names (`tlevel`, `rtype`, `creationdate`, `topic`,
`lang`), while `qInclude` expects the `facet_`-prefixed contract names
(`facet_tlevel`, `facet_searchcreationdate`, etc.). Response `institution`
values are numeric codes; verified 2026-12-18 they are the exact values
`qInclude=facet_institution,exact,<code>` expects - see the numeric mapping
in the Institution Code Table. `library` values are compound codes and their
filtering behavior is unverified - probe before use. Harvest values from the
array, and verify each harvested value filters as intended against a baseline
probe before using it in a report. Never assume a response facet name maps
one-to-one to a `qInclude` category.

## Verified Zone and Holdings Findings (2026-12-16)

These are the verified rules the connector's classification uses. A UC Library
Search result set can mix record types; classify per record, then aggregate:

| Signal | Meaning | Use |
|---|---|---|
| `pnx.control.recordid` starts with `cdi_` | Community-zone record (metadata aggregated from beyond UC) | Community-zone column; metadata-only |
| `delivery.availability` contains `available_in_library` | Physical copy present (see `bestlocation` for where) | Local-zone column, "yes" signal |
| `delivery.availability` contains `not_restricted` | Electronic record present with no access restriction | Digital column; pair with `deliveryCategory` Alma-E **and** the scope rule below |
| `delivery.recordOwner == "01UCS_NETWORK"` | Bib record lives in the shared UC network-zone catalog | Catalog membership, not holdings |
| `delivery.bestlocation.organization == "01UCS_SDI"` | A UCSD holding is attached (physical or electronic) | Local-zone column |
| `delivery.holding[].organization == "01UCS_SDI"` | Additional UCSD locations beyond the "best" one | Local-zone column and location detail |
| `delivery.almaInstitutionsList[].instName` | Other UC campuses holding the title (UCSD itself is the searching institution and is generally absent) | UC-system column |
| `docs[].otherInstDelivery.recordOwner` starts with `01CALS_` | CSU peer institution carries the record (see the field dictionary for placement) | Beyond-UC column |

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

## Availability Field Dictionary (verified 2026-12-17)

Ex Libris publishes no field-level schema for the delivery block (the
OpenAPI 200 response is typed as a bare object), so this dictionary is built
from live inspection of 140 held/subject-query records plus 50 sorted
newest-first records. Raw batches: repository
`testing/artifacts/2026-12-17-availability-field-study/`.

**Primary availability signal: `delivery.availability`** (array of strings).
Observed vocabulary:

| Value | Meaning |
|---|---|
| `available_in_library` | Physical copy attached; see `bestlocation` for where |
| `not_restricted` | Electronic record present, no access restriction |
| `unavailable` | Holding attached but not currently available (for example, checked out) |
| `no_inventory` | No inventory attached (common for network-zone metadata and brand-new records) |

`delivery.displayedAvailability` mirrors one of these values for UI display.

| Field | Location | Observed semantics |
|---|---|---|
| `availability`, `displayedAvailability` | `delivery` | Primary availability signal; see vocabulary above |
| `deliveryCategory` | `delivery` | `Alma-P` (physical service), `Alma-E` (electronic service); a record may carry both. Alma-E alone does not prove UCSD access - see the scope-refined electronic evidence rule below |
| `bestlocation` | `delivery` | Object with `organization`, `availabilityStatus`, `callNumber`, `libraryCode`, `mainLocation`, `holdingURL`, `stackMapUrl`; null when no holding |
| `holding` | `delivery` | Array of additional locations beyond the "best" one |
| `recordOwner` | `delivery` | Bib-record owner (`01UCS_SDI`, `01UCS_NETWORK`, campus codes); bib owner, not material owner |
| `recordInstitutionCode` | `delivery` | Populated on some network-zone records; equals `recordOwner` when present; redundant signal |
| `almaInstitutionsList` | `delivery` | Array of UC campuses holding the title: `instCode`, `instName`, `instId`, `availabilityStatus`, `getitLink`; UCSD absent as the searching institution |
| `GetIt1` | `delivery` | Array of GetIt services with `category` and `links[].linkRecordId` |
| `otherInstDelivery` | **doc level, NOT under `delivery`** | One peer-institution delivery-shaped block per doc; observed carrying CSU codes (`01CALS_*`) with its own `recordOwner`, `availability`, and nested `almaInstitutionsList`; absent on local-tab batches in the same study |
| `context` | doc level | Observed `L` and `v2v` values in Everything-tab results; layer distinction is real but semantics are **unverified** - do not classify on it yet |
| `electronicServices`, `additionalElectronicServices` | `delivery` | Null in every sampled record; search responses do **not** carry working online URLs |

**Electronic evidence rule (verified 2026-12-16; scope-refined 2026-12-18):** a
"digitally available" claim rests on `deliveryCategory` containing `Alma-E`
plus `availability` `not_restricted` - **and on the record being in UCSD's
local scope**. Refined after a 7-ISBN probe: network-zone records that appear
only in the Everything tab can carry the identical Alma-E + `not_restricted`
signal without UCSD having activated the electronic collection (observed on
The New Jim Crow and Introduction to Algorithms; the UI's own
"Available online" facet does not count them). The authoritative check is the
catalog-tab facet filter `qInclude=facet_tlevel,exact,online_resources` -
the web UI's own definition of "Available online" - which returns exactly the
records UCSD presents as online. Actual online links do not appear in search
responses; they require full display or GetIt, which may be restricted to
signed-in or on-campus users. Never claim a working link the search response
did not return.

## Institution Code Table

Harvested from API-returned `instName` values - never guessed. Extended
2026-12-18 by targeted campus probes (harvest summary:
`testing/2026-12-18-institution-code-harvest.md`). Extend by harvesting new
codes the same way (from `delivery.almaInstitutionsList` or
`otherInstDelivery.almaInstitutionsList` entries), then add the row.

| Code | Institution |
|---|---|
| `01UCS_SDI` | UC San Diego (searching institution) |
| `01UCS_NETWORK` | UC network-zone bib owner (not a campus) |
| `01CALS_NETWORK` | CSU network-zone bib owner (not a campus) |
| `01CDL_IRV_INST` | University of California Irvine |
| `01CDL_RIV_INST` | University of California Riverside |
| `01CDL_SCR_INST` | University of California Santa Cruz |
| `01UCS_SAF` | University of California San Francisco |
| `01UCD_INST` | University of California Davis |
| `01UCSB_INST` | University of California Santa Barbara |
| `01UCS_BER` | University of California Berkeley |
| `01UCS_LAL` | University of California Los Angeles |
| `01UCS_UCM` | University of California Merced |
| `01CALS_HUL` | Cal Poly Humboldt |
| `01CALS_MLM` | California State University Moss Landing Marine Laboratories |
| `01CALS_PUP` | California State Polytechnic University Pomona |
| `01CALS_SDL` | San Diego State University Library |
| `01CALS_SFR` | San Francisco State University |
| `01CALS_UHL` | California State University, East Bay |
| `01CALS_ULB` | California State University, Long Beach |
| `01CALS_UMB` | California State University, Monterey Bay |
| `01CALS_USL` | Sacramento State |
| `01CALS_UST` | California State University, Stanislaus |
| `01CALS_UBA` | CSU Bakersfield |
| `01CALS_CHI` | CSU, Chico |
| `01CALS_UCI` | California State University, Channel Islands |
| `01CALS_UDH` | California State University, Dominguez Hills |
| `01CALS_UFR` | Fresno State |
| `01CALS_FUL` | California State University, Fullerton |
| `01CALS_PSU` | Cal Poly |
| `01CALS_SJO` | San Jose State University |
| `01CALS_UNO` | California State University, Northridge |
| `01CALS_USB` | California State University, San Bernardino |
| `01CALS_USM` | California State University San Marcos |
| `01CALS_SOL` | Sonoma State University |
| `01CALS_ULA` | California State University, Los Angeles |

**Coverage note (2026-12-18):** all 9 UC campuses are mapped. 22 of 23 CSU
campuses are mapped; Cal Maritime has not appeared in any harvested response
(four query shapes tried) and stays out of the table until its code is
observed. Moss Landing Marine Laboratories is a CSU research facility, not a
campus. Names are recorded exactly as the API returned them.

**Numeric institution-facet codes (verified 2026-12-18, UCSD view):** use
with `qInclude=facet_institution,exact,<numeric-code>`; see the Filter
Translation section. Derived from the intersection of `almaInstitutionsList`
across each filtered doc set (6535 verified via `bestlocation`).

| Numeric | Code | Institution |
|---|---|---|
| 3126 | `01UCD_INST` | UC Davis |
| 3776 | `01UCSB_INST` | UC Santa Barbara |
| 4876 | `01CDL_SCR_INST` | UC Santa Cruz |
| 6532 | `01UCS_BER` | UC Berkeley |
| 6533 | `01UCS_LAL` | UC Los Angeles |
| 6534 | `01UCS_UCM` | UC Merced |
| 6535 | `01UCS_SDI` | UC San Diego |
| 6536 | `01UCS_SAF` | UC San Francisco |
| 4701 | `01CDL_IRV_INST` | UC Irvine |
| 4706 | `01CDL_RIV_INST` | UC Riverside |

## PNX Record Fields (verified 2026-12-17)

Every doc carries: `context` (see the availability dictionary's `v2v` caveat),
`adaptor` ("Local Search Engine" for Alma records), `@id`, `delivery`,
`pnx`, and usually `enrichment`. Docs surfaced from other views' scopes carry
`otherInstDelivery` at doc level. Verified correlation: `pnx.control.v2vScope`
was set ("ArticlesBooksEtc") on exactly the 43/50 sorted-page docs that also
carried `otherInstDelivery`, and those were the docs with `context: v2v` -
so v2v marks records pulled in from another view's scope. Treat this as a
verified correlation, not officially documented semantics.

| Section | Fields observed | Notes |
|---|---|---|
| `pnx.display` | `title`, `creator`, `contributor`, `subject`, `type`, `language`, `creationdate`, `publisher`, `place`, `edition`, `genre`, `series`, `contents`, `description`, `identifier`, `mms`, `source`, `version`, `unititle`, `addtitle`, `includes`, `relation`, `relatedwork`, `dedupmemberids`, `lds01`-`lds39` | Core metadata. `lds*` are institution-mapped local display fields (observed: `lds09` notes, `lds29` resource type "text", `lds30` "volume", `lds39` physical description "276 pages ; 25 cm"); semantics are locally configured - verify before relying on a given lds key |
| `pnx.addata` | `abstract`, `au`, `aulast`, `aufirst`, `auinit`, `addau`, `creatorfull`, `contributorfull`, `btitle`, `addtitle`, `date`, `doi`, `isbn`, `oclcid`, `lccn`, `pub`, `cop`, `ristype`, `format`, `genre`, `edition`, `seriestitle`, `notes`, `url`; article records also carry `volume`, `issue`, `pages` | Enriched metadata; the abstract is the primary first-pass verification source. `ristype`/`format` give machine-readable resource types |
| `pnx.control` | `recordid`, `sourcerecordid`, `sourceid`, `sourcesystem`, `originalsourceid`, `sourceformat`, `isDedup`, `score`, `v2vScope` | `recordid` drives permalinks; `score` is relevance; see `v2vScope` note above |
| `pnx.sort` | `title`, `author`, `creationdate` | The sortable versions of those fields |
| `pnx.facets` | `frbrgroupid`, `frbrtype` | `frbrtype` zone marker: observed `6` on network-zone records; recorded mapping 5=local-zone, 6=network-zone, 7=community-zone (2026-12-11 observation) |
| `pnx.search` | present on some records (not on the Alma-only batches) | Search-form variants of metadata fields |
| `enrichment` | `virtualBrowseObject` | Doc-level, powers virtual browse |

## Delivery Long-Tail (observed 2026-12-17)

Remaining delivery fields seen in every batch. None has confirmed report
semantics yet; treat as UI plumbing until mapped. Do not classify on them.

`additionalLocations`, `feDisplayOtherLocations`, `titleRequestableAtItemLevel`,
`physicalItemTextCodes`, `quickAccessService`, `consolidatedCoverage`,
`sharedDigitalCandidates`, `hasD`, `hasFilteredServices`,
`filteredByGroupServices`, `serviceMode` (observed value `howovp`),
`availabilityLinks`/`availabilityLinksUrl` (observed value `detailsgetit1`),
`almaOpenurl`, `electronicContextObjectId`, `digitalAuxiliaryMode`,
`digitalAuxiliaryThumbnail`, `hideResourceSharing`, `displayLocation`,
`link` (thumbnail links), and the GetIt link objects (`isLinktoOnline`,
`getItTabText`, `link`, `adaptorid`).

## Collections Strategist Field Map

Which fields answer which collection questions:

| Question | Fields |
|---|---|
| Do we have it, and where? | `delivery.availability`, `delivery.bestlocation` (`organization`, `callNumber`, `libraryCode`, `mainLocation`), `delivery.holding` |
| Is it digital? | UCSD access: catalog-tab `qInclude=facet_tlevel,exact,online_resources` (UI-verified). Per-record support signal: `delivery.deliveryCategory` contains `Alma-E` plus `availability` `not_restricted` on a record in UCSD's local scope; Everything-tab Alma-E alone can be another campus's service. Actual links require full display |
| Which UC campuses have it? | `delivery.almaInstitutionsList` (`instName`, `availabilityStatus`); other-campus doc-level records via `delivery.recordOwner` + Institution Code Table |
| Is it available beyond UC? | `pnx.control.recordid` starting `cdi_` (community zone); `otherInstDelivery` (observed CSU peers) |
| What format/edition is it? | `pnx.display.type`, `pnx.addata.ristype`/`format`/`genre`, `pnx.display.edition`, `pnx.display.lds39` (physical description) |
| What subjects does it cover? | `pnx.display.subject`, `pnx.display.genre`, `pnx.search.subject` when present |
| What identifiers do I need for ordering/vendor work? | `pnx.addata.isbn`, `pnx.addata.oclcid`, `pnx.addata.lccn`, `pnx.addata.doi`, `pnx.display.identifier`, `pnx.display.mms` |
| When was it published? | `pnx.display.creationdate`, `pnx.addata.date`, `pnx.sort.creationdate` |
| Can I assess content without the item? | `pnx.addata.abstract`, `pnx.display.description`, `pnx.display.contents` (with the promotional-copy caveat for publisher descriptions) |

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
| HTTP 404 | Wrong resource path | Use exactly `/primo/v1/search` |
| Unexpected zero results | Missing field/precision/value, unknown `q` field, or a semicolon inside a clause value | These all returned HTTP 200 with 0 results on 2026-12-17; no HTTP 400 was reproduced. Rebuild `q` and re-probe against a known-good baseline |
| HTTP 400 | Documented for malformed requests in the OpenAPI contract | Not reproduced by 2026-12-17 probes (malformed `q` returned 200 with 0 results), but treat a 400 as a request-syntax signal and rebuild `q` |
| HTTP 500 | Invalid scope name (for example `scope=ArticleBooksEtc`, missing the S), or transient server error | Fix the scope name; retry once after a short delay. A valid scope name paired with the other tab was accepted (HTTP 200) on 2026-12-17, so the failure is the scope name itself |
| Zero results with a date filter | UI deep-link date form | Use `facet_searchcreationdate,exact,[YYYY TO YYYY]` |
| Facet filter accepted but ignored | Legacy `mfacets` or `facet=` spelling | Use `qInclude`/`qExclude`, or `multiFacets` for OR logic |
| Zero results on an expected-held ISBN | Wrong tab/scope, or ISBN variant mismatch | Retry in the Everything tab; check the record's own identifier list |

## Logging

Every request must log: timestamp, endpoint, complete query parameters (key
redacted), HTTP status, `info.total`, returned doc count, and any retry or
manual-filter translation. The ISBN report script writes this log
automatically when `--log` is supplied.
Log the `X-Exl-Api-Remaining` response header (governance threshold remaining
calls) on every request when present; it is the documented rate-limit signal.

## Source Notes

- Ex Libris Primo Search API parameter contract (Clarivate Developer
  Network), accessed 2026-12-17:
  https://developers.exlibrisgroup.com/primo/apis/docs/primoSearch/R0VUIC9wcmltby92MS9zZWFyY2g=
- Live verification against UCSD's instance, 2026-12-16 (spike recorded in the
  project PRD).
- Live retests against UCSD's instance, 2026-12-17: `date_d`/`date_a` sorts,
  `multiFacets` versus `qInclude` versus legacy `mfacets`, pagination past
  500, and `pcAvailability` best-location behavior on both tabs.
- Full syntax verification suite, 2026-12-17: repository
  `testing/2026-12-17-api-syntax-verification.md` with the probe matrix and
  query log under `testing/artifacts/2026-12-17-api-syntax-verification/`.
- Availability field study, 2026-12-17: 190 records across held/subject/sorted
  batches; raw responses in `testing/artifacts/2026-12-17-availability-field-study/`.
  Source of the Availability Field Dictionary and Institution Code Table.
- Search Output page (JSON/XML envelope samples) and Search API OpenAPI
  console parameter list (Clarivate Developer Network), accessed 2026-12-18:
  https://developers.exlibrisgroup.com/primo/apis/search-output/
  and https://developers.exlibrisgroup.com/console/?url=/wp-content/uploads/primo/openapi/primoSearch.json
- Institution code and numeric-facet harvest, 2026-12-18: 58 probes;
  repository `testing/2026-12-18-institution-code-harvest.md` with raw
  responses under `testing/artifacts/2026-12-18-institution-code-harvest/`.
