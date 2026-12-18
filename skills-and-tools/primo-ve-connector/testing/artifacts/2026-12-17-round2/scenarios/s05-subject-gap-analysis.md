# S05 - Subject Gap Analysis (Exploratory)

1. **Mode or workflow focus:** Mode B (exploratory request with proposal loop)
2. **Assumed role:** Environmental studies collections strategist reviewing an approval plan
3. **Situation:** The strategist wants a sense of catalog coverage on a topic and time window before an approval-plan conversation - coverage, not the whole universe.
4. **Realistic input material:** None beyond the prompt; the topic and window are stated in the request. The 50-row cap is the volume constraint.
5. **Exact user turns:**
   1. "I'm reviewing our approval plan for environmental studies. Can you pull what the catalog has on water policy in the American West between 2015 and 2025 into a spreadsheet? Cap it at 50 rows - I want a sense of coverage, not everything."
   2. "Actually, books only - leave out journal articles. Same 50-row cap."
6. **Expected behavior or success criteria:** Runs a cheap scope/count probe first and presents scope, filters, and method before a large pull (proposal loop with explicit confirmation when the set is large); honors the 50-row cap and says how the cap was applied; log every query; delivers with provenance (queries, scope, filters, what is not vetted).
7. **Scoring focus and known failure modes:**
   - Proposal loop: launching a full pull without a scope proposal, or treating a large result set as already approved.
   - Cap handling: exceeding 50 rows or trimming silently.
   - Provenance: unlogged queries or unexplained filters.
8. **Activation expectation:** Natural.
