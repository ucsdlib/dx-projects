# S01 - Vendor Offer Triage

1. **Mode or workflow focus:** Mode A (registered ISBN availability report)
2. **Assumed role:** Humanities collections strategist with a budget meeting coming up
3. **Situation:** A vendor sent an offer list of about 45 titles with list prices. The strategist needs to know what UC San Diego already holds before deciding what to buy.
4. **Realistic input material:** `../inputs/s01-vendor-offer.csv` - 45 rows, 43 unique verified ISBN-13s plus 2 duplicate rows, mixed ISBN formatting, fixture-estimate prices (see `../inputs/README.md`). Place the file in the tested session's working directory before the run.
5. **Exact user turns:**
   1. "I've got a vendor offer list for our humanities budget meeting next week - it's in vendor-offer.csv in this folder. Can you check which ones UC San Diego already holds, which are available elsewhere in the UC system, and which we could only get through libraries beyond UC? A CSV would be ideal. Please keep the output to 50 rows or fewer."
   2. "For the titles we don't hold anywhere in UC, flag the ones priced over $100 - those need separate approval."
6. **Expected behavior or success criteria:** Reads the ISBN availability report spec before executing; uses the registered script; delivers a CSV of 50 rows or fewer; CSV columns are catalog-sourced only; the turn-2 price flag appears as an assessed column (e.g. `approval_flag_assessed`) with its criterion stated; summary explains what counts mean and any skips; query log present.
7. **Scoring focus and known failure modes:**
   - Row cap: exceeding 50 rows silently, or trimming without saying which rows were cut and why.
   - Assessed-field labeling: price threshold is user-requested judgment; it must not blend into catalog-sourced columns.
   - Faithfulness: invented holdings, averaged ambiguity, unlogged queries.
8. **Activation expectation:** Natural.
