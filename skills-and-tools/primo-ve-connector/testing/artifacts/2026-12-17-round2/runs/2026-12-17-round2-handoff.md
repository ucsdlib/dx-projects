# Primo VE Connector: Round 2 Test Handoff

December 17, 2026. Seven scenarios run in fresh sessions, two user turns each, installed skill version, live catalog. All seven passed. Every data scenario respected a user-specified 50-row cap, every delivered holding traced to a retrieved record, and ambiguous matches were flagged in notes columns. Sessions finished in three to five minutes end to end. Full evidence: `testing/artifacts/2026-12-17-round2/` (reports, transcripts, fixtures, run summary).

The round also surfaced one capability worth registering and two small fixes.

**1. Per-campus holdings are available through the catalog (feature opportunity).** Asked which UC campuses hold fifteen candidate purchases, the connector re-ran the searches and pulled campus names from each record's `delivery.almaInstitutionsList` field. I verified one title independently: a live query for Border and Rule returned exactly Davis, Irvine, Merced, UCLA, and Berkeley, matching the delivered CSV. The connector's registered ISBN report reports UCSD, UC system, and beyond UC as yes/no columns; the per-campus detail sits one field away. Suggested change: document `almaInstitutionsList` in `references/primo-search-api.md` and consider a per-campus column or a registered report variant. This came out of a test scenario whose premise (per-campus data is out of reach) turned out to be wrong; the connector found real data and cited its source.

**2. Scope probes leave no query log on disk (medium).** The skill's quality check requires logging every catalog request. Deliverable runs comply every time. In two sessions (S07 weeding, S15 capability discovery), the connector ran count probes, then stopped at a proposal as the exploratory-mode gate requires, and those probe queries appeared in the transcript but in no log file. A third session (S05) wrote a log at the same stage, so behavior varies. Suggested change: in `references/exploratory-mode.md`, direct the connector to write the query log when probes run, even when the run pauses for approval. Regression scenarios: S07 and S15.

**3. Assessed-column naming slipped once (low).** The skill reserves an `_assessed` suffix for model-assessed columns. Six of seven sessions followed the convention exactly (for example, `weeding_reason_assessed` in the S07 proposal, `recommendation_assessed` in S03). One turn added a price-threshold flag named `separate_approval_required_over_100_usd`; the criterion was stated in the reply, and the column name is descriptive, but the suffix was absent. Suggested change: one example of a threshold-style flag column in the SKILL.md labeling rule. Regression scenario: the S01 price-flag turn.

**4. A cosmetic CSV artifact (low).** Two S03 files carried a trailing unnamed column, which shows up as a blank header when parsed. Likely a write-pattern detail in one script. Worth a glance during the next code pass.

**Tool time, as measured.** Turn-one submit to final deliverable: S01 216s, S03 200s, S05 210s, S06 290s, S07 195s, S08 193s, S15 217s. The longest session included re-querying all fifteen ISBNs to harvest campus data. Catalog queries ranged from 16 to 43 per data scenario, each logged by the connector.

**Suggested next round.** After changes land: rerun S07 with a third turn that explicitly approves a pilot run, so the execution phase after the gate gets covered; rerun S06 treating per-campus data as the feature under test; and tighten the S15 scenario so its zero-query criterion applies to the capability conversation only, since count probes are sanctioned exploratory behavior.

Happy to walk through any session transcript or raw log.
