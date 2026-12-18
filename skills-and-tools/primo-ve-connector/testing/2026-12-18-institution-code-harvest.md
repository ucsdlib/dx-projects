# Institution Code Harvest (2026-12-18)

Goal: complete the Institution Code Table for UC and CSU campuses and
establish whether institution-filtered queries are possible through the
Search API. Raw responses and per-probe log:
`testing/artifacts/2026-12-18-institution-code-harvest/` (58 probe files,
`probe-log.tsv`).

## Findings

### Institution facet filtering works, with numeric codes

- `qInclude=facet_institution,exact,<numeric-code>` returns HTTP 200 and
  visibly filters (for example, creativity: 1,100,479 unfiltered vs 138 with
  code 6536). The bare spelling `institution,exact,<code>` behaves
  identically, but standardize on the `facet_`-prefixed form.
- The alphabetical owner code does NOT filter correctly:
  `facet_institution,exact,01UCS_BER` returned 65,974 results with a mixed
  campus doc set, inconsistent with Berkeley's numeric result (15,902). Use
  numeric codes only.
- Numeric codes are view-scoped (harvested under `01UCS_SDI:UCSD`); recheck
  if the connector ever targets a different view.

### Numeric code map (all verified 2026-12-18 via intersection of
`almaInstitutionsList` across filtered docs; 6535 verified via bestlocation)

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

The institution facet exposes exactly the 9 UC campuses (plus UCSD). No CSU
campus appears in the facet; CSU presence comes from `otherInstDelivery`.

### CSU harvest results

Technique that worked: broad keyword probes (`any,contains,<campus name>`)
on the Everything tab with `limit=50`, harvesting
`otherInstDelivery.recordOwner` and `otherInstDelivery.almaInstitutionsList`.
For Cal State Los Angeles only a title phrase
(`title,contains,"California State University, Los Angeles"`) surfaced its
code - keyword probes missed it across 500 sampled docs.

New rows harvested (13 campuses): `01CALS_UBA` CSU Bakersfield, `01CALS_CHI`
CSU Chico, `01CALS_UCI` CSU Channel Islands, `01CALS_UDH` CSU Dominguez
Hills, `01CALS_UFR` Fresno State, `01CALS_FUL` CSU Fullerton, `01CALS_PSU`
Cal Poly, `01CALS_SJO` San Jose State, `01CALS_UNO` CSU Northridge,
`01CALS_USB` CSU San Bernardino, `01CALS_USM` CSU San Marcos, `01CALS_SOL`
Sonoma State, `01CALS_ULA` CSU Los Angeles. Plus `01UCS_SAF` (UCSF), the
missing UC campus.

**Not yet observed: Cal Maritime.** Four query shapes (keyword, title phrase,
"vallejo maritime", 250 sampled docs across offsets) surfaced other CSUs but
never a Cal Maritime owner code. It may not share the peer-delivery scope we
can reach. Its row stays out of the table until harvested.

### Rate limit

`X-Exl-Api-Remaining` was ~3,993,212 across the run; the ~30 probe requests
consumed a negligible share. The header is now part of the documented logging
requirements.

## Table deltas

- Added: 14 rows to the Institution Code Table (13 CSU campuses + UCSF).
- Added: numeric facet-code mapping table (10 UC codes).
- Corrected: the Response Envelope facet caveat - numeric institution values
  ARE directly usable in `qInclude` (the earlier "not readable names" caveat
  implied otherwise).
