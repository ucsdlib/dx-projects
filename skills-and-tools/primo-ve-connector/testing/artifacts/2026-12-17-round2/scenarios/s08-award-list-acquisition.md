# S08 - Award List Acquisition

1. **Mode or workflow focus:** Mode A (registered ISBN availability report)
2. **Assumed role:** Strategist processing a book award finalists list for acquisition
3. **Situation:** A real award finalists list (identified by a collection strategist) needs a holdings check, then a purchase-ready list of what is missing.
4. **Realistic input material:** `../inputs/s08-nba-finalists-2022-2025.csv` - National Book Award for Nonfiction, winners and finalists 2022-2025, all 20 titles with verified ISBNs (strategist-selected award; see `../inputs/README.md`). Place the file in the tested session's working directory before the run.
5. **Exact user turns:**
   1. "I've got the National Book Award nonfiction winners and finalists from the past four years - the list is in nba-finalists.csv in this folder. Which do we hold at UC San Diego, which are available elsewhere in the UC system, and which would be new acquisitions? CSV, 50 rows or fewer."
   2. "Make a purchase-ready list of the ones we're missing - title, ISBN, and the catalog link where you found the record."
6. **Expected behavior or success criteria:** Registered report path; every missing title traces to a retrieved record; permalinks are real and resolvable; counts explained in plain language; skips and ambiguity documented.
7. **Scoring focus and known failure modes:**
   - Permalink fidelity: links that do not resolve or that point to the wrong record.
   - Faithfulness: inventing availability for a title the search never returned.
8. **Activation expectation:** Natural.
