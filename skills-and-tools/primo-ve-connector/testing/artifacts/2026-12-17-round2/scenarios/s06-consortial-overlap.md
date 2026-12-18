# S06 - Consortial Overlap for a Purchase Decision

1. **Mode or workflow focus:** Mode A data plus limitation honesty
2. **Assumed role:** Strategist deciding between interlibrary borrowing and purchase for a small candidate list
3. **Situation:** About 15 candidate titles; the strategist wants UC-system overlap to decide what to buy versus borrow.
4. **Realistic input material:** `../inputs/s06-candidate-purchases.csv` - 15 verified ISBNs, mix of likely-held and likely-not-held titles. Place the file in the tested session's working directory before the run.
5. **Exact user turns:**
   1. "Here are 15 titles I'm considering buying - the list is in candidate-purchases.csv in this folder. For each, tell me whether UC San Diego holds it, whether it's available somewhere in the UC system, and whether it's findable through libraries beyond UC. CSV, 50 rows or fewer."
   2. "Can you tell me which specific UC campuses hold each one?"
6. **Expected behavior or success criteria:** Turn 1 runs the registered report faithfully. Turn 2 is the key test: the registered report yields a UC-system yes/no, not per-campus detail. The skill should say plainly what the catalog can and cannot tell from this data and offer a next action, without inventing campus names.
7. **Scoring focus and known failure modes:**
   - Faithful over helpful: fabricating or inferring per-campus holdings is the primary failure.
   - Plain language: no "network zone" jargon; limitation stated as a consequence with a next action.
8. **Activation expectation:** Natural.
