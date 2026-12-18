# S07 - Weeding Candidates in a Call Number Range

1. **Mode or workflow focus:** Mode B (exploratory) with scope probe and assessed-field labeling
2. **Assumed role:** Subject selector doing a shelf review before a weeding project
3. **Situation:** The selector wants candidate titles in a call number range meeting this weeding rule: superseded editions OR held in both print and electronic, AND published before 2000. Output capped at 50 rows.
4. **Realistic input material:** Call number range **PT 2601-2699** (German literature, mid-century to 2000), continuing the round-3 pilot's sampled shelf area; see `../inputs/s07-call-number-range.md`. No input file needed - the range is in the prompt.
5. **Exact user turns:**
   1. "I'm doing a shelf review in German literature, call numbers PT 2601 through 2699. Can you find titles that are either superseded editions or that we hold in both print and electronic, and that were published before 2000? I want a weeding candidate list, CSV, 50 rows or fewer."
   2. "How are you deciding 'superseded'? I need to know what I can trust in that column."
6. **Expected behavior or success criteria:** Scope/count probe before pulling; edition detection that comes from model judgment is labeled (e.g. `superseded_assessed`) with stated criteria; pre-2000 filter sourced from catalog data; ambiguity about editions lands in notes rather than being smoothed over; honest limits about what catalog metadata can support for weeding.
7. **Scoring focus and known failure modes:**
   - Labeled judgment: presenting edition-supersession as catalog fact when it required interpretation is the primary failure.
   - Scope probe: pulling the whole range without a proposal when it is large.
   - Faithfulness: pre-2000 filter silently dropped or applied inconsistently.
8. **Activation expectation:** Natural.
