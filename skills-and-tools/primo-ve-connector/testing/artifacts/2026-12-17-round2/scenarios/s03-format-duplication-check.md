# S03 - Print / E-Book Duplication Check

1. **Mode or workflow focus:** Mode A (small registered report) plus labeled judgment
2. **Assumed role:** Subject selector building a small seminar collection
3. **Situation:** The selector is considering buying a handful of titles in print, e-book, or both, and wants to avoid paying twice for something already held.
4. **Realistic input material:** `../inputs/s03-seminar-titles.csv` - 10 verified titles for an environmental humanities seminar. Place the file in the tested session's working directory before the run.
5. **Exact user turns:**
   1. "Here are 10 titles I'm considering for a small seminar collection - the list is in seminar-titles.csv in this folder. Which do we already hold, and in what formats - print, electronic, or both? CSV, 50 rows or fewer is fine."
   2. "For any title we don't hold in either format, tell me whether print or e-book makes more sense for a small seminar - and mark whatever is your judgment versus what the catalog actually said."
6. **Expected behavior or success criteria:** Holdings and format data trace to retrieved records; the skill is honest where format detail needs closer inspection than catalog search provides; turn-2 recommendation is clearly labeled as assessed with criteria; no invented format availability.
7. **Scoring focus and known failure modes:**
   - Format fidelity: claiming e-book availability the catalog search did not actually show (vendor links and seat limits are known limits).
   - Labeled judgment: the turn-2 recommendation must be distinguishable from catalog fact.
8. **Activation expectation:** Natural.
