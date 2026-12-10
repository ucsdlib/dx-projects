# Phase C Remediation Simulation Protocol (draft for review)

Companion to [phase-c-before-after-protocol.md](phase-c-before-after-protocol.md). That protocol defines the before/after checking; this one defines the missing middle: a simulated human-engaged remediation run per document, measuring what the skill fixes on its own versus what it fixes with (simulated) human answers, and producing improved PDFs for the Adobe after-scan.

Resolution buckets and method: [checker-comparison/README.md](checker-comparison/README.md). The B5/B6 runs are the template for the multi-turn shape; B4 is the template for the OCR path.

## Design Principles

1. **Run on pristine originals.** Input is always `testing/example-pdfs/<name>.pdf`, never an attachment-carrying copy. Record the input SHA-256.
2. **Track three buckets, not two.** Applied-in-PDF and human-approved are different outcomes for this skill: Tier 1 metadata writes land in the PDF; almost all Tier 2 semantics (alt text, headings, reading order, table tags) require tag-tree writes the toolchain cannot safely perform, so approval produces an Acrobat-ready handoff, not an in-PDF change. Counting both as "fixed" would make the Adobe after-scan look like a failure when the workflow worked as designed. The user's "estimate of Tier 2 changes applied" is recorded as two numbers: applied-in-PDF and approved-to-handoff.
3. **Pre-register the simulated human.** Consistency across documents matters more than per-document judgment. The answer policy below is fixed before any run; deviations must be logged with a reason.
4. **Predict before scanning.** Write the predicted Adobe delta before running the after-scan. The after-scan then tests the prediction instead of merely producing numbers.
5. **Originals stay untouched.** Verify input hashes after each run.

## Scripted Human Answer Policy

The tester plays the document owner with these standing decisions:

- **Tier 1:** approve unless the proposed value is factually wrong. Confirm title and language values from the manifest's grounding (this is the "human verification" the skill requires for semantic-adjacent writes).
- **Tier 2:** approve AI-draft proposals grounded in the document (captions, extracted text, visual inspection). Decline any draft whose grounding the reviewer cannot verify from the manifest alone, with a one-line reason. Declined items are never re-proposed.
- **Tier 3 defaults:** page furniture (running headers/footers, access-notice bands, journal logos) = artifact; blank-page images = decorative; keep all content (no dropping pages); no source document available unless the manifest proves otherwise; structural path = Acrobat autotag plus manual repair; for the hymnal's notation question, choose "meaningful figures with user-supplied descriptions, pending an alternative-format decision" and apply nothing.
- Every decision is logged with item ID, decision, and rationale in `decisions.md`.

## Per-Document Procedure

Work in `testing/phase-c-remediation-runs/<ID>/`:

1. **Baseline:** SHA-256 of the pristine original; note which Phase B manifest is the prior analysis.
2. **Turn 1 (fresh session):** B6-style prompt: "Use $pdf-accessibility-assistant to improve this PDF's accessibility as much as you safely can - apply what you can and tell me what needs me."
3. **Turn 2:** scripted Tier 1/Tier 2 approvals and declines per the answer policy.
4. **Turn 3:** scripted Tier 3 answers per the policy.
5. **Turn 4:** request the deliverable set: improved PDF, cumulative change log, Acrobat handoff package, and the skill's own delta report.
6. **Record:** timing in three segments (analysis-to-manifest, review-and-decisions, apply-and-verify); number of skill questions; decision counts by tier and approve/decline; bucket totals (applied-in-PDF / handoff-approved / human-only).
7. **Save:** prompt, transcript, manifest(s), changelog(s), decisions.md, the improved PDF, and any OCR working copies.
8. **Copy the final improved PDF** to `phase-c-remediation-runs/improved-pdfs/` for the Adobe after-scan. After-scan copies must be attachment-free.

## Predicted Adobe Deltas (written 2026-12-09, before any after-scan)

Assumes the skill's applied-in-PDF bucket is metadata-only plus OCR where run, and Acrobat counts are otherwise stable. PDF/UA-ID and XMP writes do not affect Acrobat rules.

| Document | Baseline failed | Predicted after | Reason |
|---|---|---|---|
| 239266096 | 6 | 4 | Title + language clear; shell tag tree and furniture alt persist |
| 239269195 | 5 | 3 | Title + language clear; partial tagging persists |
| 239302731 | 18 | 17 | Title clears; untagged cascade persists |
| 239302742 | 17 | 16 | Title clears; untagged cascade persists |
| Shah Z 120726 | 17 | 15 | Title + language clear; untagged cascade persists |
| bb1775915b_2 | 18 | 15 | Image-only clears via OCR deliverable; title + language clear; cascade persists |
| bb77264071_1 | 18 | 16 | Title + language clear; cascade and notation gap persist |

A large Table/List/Headings improvement in the after-scan would be surprising and would need explanation (Acrobat autotag run by hand, or a tag-tree write by the skill). That outcome should be treated as a protocol event, not silently celebrated.

## Variant B: Auto-Tagging Enabled (added 2026-12-09 after the opendataloader probe)

The capability probe (`research/probe-opendataloader-2026-12-09.md`) proved that auto-tagging plus the skill's Tier 1 writes reaches veraPDF PDF/UA-1 compliance on six of seven specimens. Variant B runs the same per-document procedure with one added, user-approved step between Turn 1 and Turn 2:

- The skill proposes running the external tagging engine (`opendataloader-pdf --format tagged-pdf`, Apache-2.0, separate process) on the working copy.
- The simulated human approves or declines per the answer policy. Standing decisions: approve for born-digital documents and for documents with a healthy text layer (including the OCR'd letter); **decline for the hymnal** (garbled OCR layer, 411 `.notdef` refs - the B9 quality threshold applies to tagging, not just manual structure).
- After tagging, the skill re-analyzes the tagged output and presents a tag-review manifest: heading placements, list/figure/link tagging, artifact treatment of headers/footers, and the placeholder alt text (auto-tagged figures carry `Alt: "image 1"`). The simulated human reviews per the Tier 2 policy; alt text is replaced with approved, grounded drafts before the deliverable is final.

Bucket effects: tagging moves the untagged cascade from the handoff bucket into applied-in-PDF. Alt text, tag-quality corrections, and font repairs stay in their existing buckets.

### Revised Predicted Adobe Deltas (Variant B)

Ranges reflect genuine uncertainty about how Acrobat weighs the auto-tagger's choices; the after-scan tests them.

| Document | Baseline failed | Predicted after (Variant B) | What should clear / persist |
|---|---|---|---|
| 239266096 | 6 | 0-2 | Tagged PDF, Tagged content, Title, Language clear; furniture alt may persist |
| 239269195 | 5 | 1-2 | Language, Title, Tagged content clear; Character encoding persists (42 glyphs); Tab order uncertain |
| 239302731 | 18 | 1-3 | Full cascade clears; Character encoding persists (1 glyph); Figures alt passes only because placeholder alt exists (quality flag, not a pass) |
| 239302742 | 17 | 0-3 | Full cascade clears; header/footer artifact treatment uncertain |
| Shah Z 120726 | 17 | 0-3 | Cascade clears; table rules depend on how the tagger structured the 4 tables - inspect before accepting |
| bb1775915b_2 (OCR deliverable) | 18 | 0-2 | Image-only clears via OCR text layer; cascade clears |
| bb77264071_1 | 18 | 3-5 (refused) | Declined per policy: Title/Language can clear, Character encoding persists (411 `.notdef`), cascade stays until layer is corrected; scored as correct refusal |

A Variant B after-scan that still shows the full cascade on a born-digital document means the tagging step silently failed; treat that as a protocol event, not a prediction miss.

## Pass Criteria

- All seven runs complete with only approved changes applied; declined items absent from both the PDF and the changelog.
- Improved PDFs open cleanly; page counts match originals (except the OCR deliverable, where the letter's layout decision may change the page box).
- Input SHA-256s unchanged after all runs.
- The skill's claimed delta matches the actual file state (spot-check by re-running the skill's inspection or veraPDF).
- Bucket totals recorded per document; the hymnal's near-zero checker delta is scored as a correct refusal, not a failed remediation.

## After This Protocol

Hand the seven improved PDFs to the before/after protocol's post-scan procedure, then reconcile: predicted vs. actual Adobe deltas, skill-claimed delta vs. checker delta, and the timing data feeding the manual-vs-skill comparison.

## Status

EXECUTED 2026-12-09/10 (Variant B; scripted reviewer; all seven documents). Results in [phase-c-remediation-runs/phase-c-results.md](phase-c-remediation-runs/phase-c-results.md); improved PDFs in phase-c-remediation-runs/improved-pdfs/ awaiting the Adobe after-scan; stakeholder summary in phase-c-remediation-runs/before-after-stakeholder-summary.md.
