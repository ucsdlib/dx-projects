# Round 2 Test Fixtures - Provenance

## Sources

- **S08 award list:** National Book Award for Nonfiction, winners and
  finalists 2022-2025, from the Wikipedia NBA Nonfiction page (fetched
  2026-12-17). 20 titles: 4 winners, 16 finalists.
- **ISBNs:** every ISBN-13 was resolved through the Open Library search API
  and then validated by looking the ISBN back up and comparing the returned
  work title. Result: 91 ISBNs validated, 0 title mismatches
  (`isbn-validation-problems.json` is empty).
- **The Man Who Could Move Clouds:** Open Library initially surfaced only the
  Spanish edition record. The English hardcover (One World, 2022) was
  confirmed from the work's edition list: ISBN 9780385546669.
- **S01 vendor list:** a fixture of 43 real, verified titles plus 2
  intentional duplicate rows (45 rows total), mixed ISBN formatting
  (every third row hyphenated), as vendor lists actually arrive.
- **S01 prices:** all prices are fixture estimates, clearly marked
  `fixture estimate - confirm with vendor` in `price_note`. Prices are test
  inputs for the turn-2 approval-flag request; the connector never treats
  them as catalog data. The two reference works are set above $100 so the
  turn-2 flag has real work to do.
- **S07 call number range:** PT 2601-2699, continuing the round-3 pilot's
  sampled shelf area. See `s07-call-number-range.md`.

## Files

| File | Used by | Rows |
| --- | --- | --- |
| `s01-vendor-offer.csv` | S01 | 45 (43 unique + 2 duplicates) |
| `s03-seminar-titles.csv` | S03 | 10 |
| `s06-candidate-purchases.csv` | S06 | 15 |
| `s08-nba-finalists-2022-2025.csv` | S08 | 20 |
| `s07-call-number-range.md` | S07 | range rationale |

## Build scripts

`build-inputs.py` (initial lookups; Google Books hit rate limits, so
`retry-inputs.py` switched to Open Library), `retry-inputs.py` (shortened
retries plus per-ISBN validation), `build-fixtures.py` (final CSVs).
