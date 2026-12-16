# Report: ISBN Availability

**Version:** 0.1 (2026-12-16)
**Script:** `scripts/isbn_report.py`
**Question answered:** For each ISBN - Do we have this title at UC San Diego?
Elsewhere in the UC system? Through libraries beyond UC?

This report simulates the manual Course Materials availability-check workflow
(see the project's process documentation) without Google Sheets integration.
It is a demonstration format; stakeholders will refine the field list after
seeing it.

## Example Prompt

> Here are 40 ISBNs - which do we have at UCSD, elsewhere in UC, or through
> non-UC libraries? Give me a CSV.

## Input

Accept the ISBN list from the prompt text or an attached file. Acceptance
rules:

1. One ISBN per line. A CSV file with a header containing `isbn` (any case)
   is accepted by reading that column.
2. Normalize before searching: strip dashes, spaces, and hyphens; keep a
   trailing `X` for ISBN-10.
3. Blank values, `0`, and non-numeric placeholders become report rows with
   `found=no` and a note; they are never silently dropped.
4. Duplicate ISBNs (after normalization) are deduplicated to one row; note
   the original count if it differed.
5. An invalid check digit does not block the search, but is recorded in the
   note column.

## Execution

Run `scripts/isbn_report.py`:

```bash
python scripts/isbn_report.py <isbn-input> -o <output.csv> --log <run-log.jsonl>
```

The script reads `PRIMO_API_KEY` from the environment, searches each ISBN in
the Everything tab (`tab=ArticleBooksEtc&scope=ArticlesBooksEtc`, `limit=50`),
classifies records per the verified zone findings in
[../primo-search-api.md](../primo-search-api.md), and writes the CSV. If the
script cannot run, follow the parameter recipe manually and apply the
classification rules below, recording the deviation in the reply.

## Classification Rules (verified 2026-12-16)

Per record, then aggregate across all records for the ISBN:

| Zone column | Set to `yes` when |
|---|---|
| `local_zone_ucsd` | Any Alma record shows a UCSD holding (`bestlocation.organization` or `holding[].organization` == `01UCS_SDI`, or `recordOwner` == `01UCS_SDI`) |
| `network_zone_uc_system` | Any Alma record lists other UC campuses in `almaInstitutionsList` |
| `community_zone_non_uc` | Any record ID starts with `cdi_` |

Never use `recordOwner == "01UCS_NETWORK"` alone as evidence of holdings; it
marks catalog membership. Electronic-only Alma records with null ownership and
no holdings are `found=yes` but all zone columns `no`, with an ambiguity note.

**Loose-match guard (verified 2026-12-16):** the catalog's `contains` matching
can return records that do not list the searched ISBN (a checksum-valid but
placeholder ISBN returned 16 records, none carrying it). A row is `found=yes`
only if at least one returned record lists the searched ISBN in ISBN-10 or
ISBN-13 form. Loose matches produce `found=no` with the note "catalog returned
loose matches; no record lists the searched ISBN" - the report never adopts a
title that does not carry the searched ISBN.

## CSV Schema (proposed round 1; not final until stakeholders confirm)

| Column | Content |
|---|---|
| `isbn` | Normalized ISBN as searched |
| `title` | Title from the best record (UCSD-held Alma record preferred, then any Alma record, then community-zone); `Not found` when absent |
| `found` | `yes` if any record was retrieved, else `no` |
| `local_zone_ucsd` | `yes` / `no` |
| `network_zone_uc_system` | `yes` / `no` |
| `community_zone_non_uc` | `yes` / `no` |
| `holding_locations` | UCSD locations, semicolon-separated (`MainLocation, call no. CALLNUMBER`) |
| `permalink` | Catalog permalink for Alma records per the verified pattern; blank for community-zone-only matches |
| `notes` | Ambiguities, invalid check digits, multiple records, CDI duplicates, failures |

## Limitations to State in the Reply

State these as plain-language consequences, never as API mechanics:

1. The report establishes catalog presence, not e-resource licensing: which
   vendor platform provides an e-book, and how many simultaneous users it
   allows, requires opening the full record or the vendor platform. The
   manual workflow's yes/maybe/no decision is a planned follow-up format, not
   part of this round.
2. Community-zone matches are metadata-only; they show a title exists beyond
   UC, not that any particular library holds it.
3. Availability flags reflect what the catalog shows at search time and are
   not a guarantee for a specific patron.
4. Permalinks are constructed from the verified pattern; if a permalink
   cannot resolve on click, report it and fall back to the record ID.

## Audit Log

When `--log` is supplied, the script writes one JSON object per ISBN:

```json
{
  "timestamp": "2026-12-16T18:00:00Z",
  "isbn_input": "978-0-13-518874-3",
  "isbn_normalized": "9780135188743",
  "http_status": 200,
  "total": 1,
  "docs": 1,
  "zones": {"local": false, "network": true, "community": false},
  "notes": []
}
```

Never include the key in the log. Failed lookups (non-200 after retry) get an
entry with the status and an error note, and appear in the CSV as `found=no`
with the failure in `notes` - never as a blank row.

## Change History

- 2026-12-16 v0.1: first registered format; zone rules and permalink pattern
  verified live against UCSD's instance; schema proposed pending stakeholder
  feedback.
