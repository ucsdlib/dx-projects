# Phase C - Before/After Remediation Effectiveness Protocol (draft for review)

Extends [testing-protocol.md](testing-protocol.md). Phases A and B tested conversational behavior and workflow discipline; Phase C tests the outcome: does the full analyze-propose-approve-apply cycle produce a measurably more accessible PDF, at what cost in human time, and does the skill miss or overstate anything the external checkers catch?

## Design Principles

1. **Same checks, same order, same versions.** Run the baseline and post-remediation scans with the same tool versions, in the same order, on the same machine. Record versions. Checker results are only comparable within a tool, never across tools.
2. **Raw results, not composite scores.** Acrobat's checker is pass/fail per check; Siteimprove reports its own score; veraPDF reports failed rules with JSON output. Record each tool's native results. Do not average them into one number - a document can improve in one tool and regress in another, and that divergence is itself a finding.
3. **Checkers are evidence, not ground truth.** A checker verifies rule satisfaction, not usability. The human judge adjudicates every disagreement between the skill's manifest, the checkers, and their own review.
4. **Human judgment is a gate, not a formality.** The judge confirms each applied change is correct and meaning-preserving before the post-scan, and separately evaluates usability the checkers cannot see.
5. **Specimens stay frozen.** The skill works on copies by design; the protocol re-verifies this.

## Sample

Stratified from `testing/example-pdfs/` (see [corpus-profile.md](corpus-profile.md)). Five core documents, two optional:

| ID | Specimen | Why it is in the sample |
|---|---|---|
| C1 | 239302731.pdf | Untagged born-digital article (30 pp, en-US). The most common case. |
| C2 | 239266096.pdf | Partially-tagged edge case: StructTreeRoot without MarkInfo, missing language, junk title. |
| C3 | Shah Z 120726.pdf | Printed-to-PDF with no source app, four complex tables. Hard-remediation case. |
| C4 | bb1775915b_2.jpg.pdf | Scanned letter; exercises the OCR path end to end. |
| C5 | 239269195.pdf | Tagged single-page Springer specimen. Control: little to fix; verifies no regressions. |
| C6 (optional) | 239302742.pdf | Two-column reading-order proposal and figure classification. |
| C7 (optional) | bb77264071_1.pdf | Poor existing OCR on musical notation. Expected outcome is the ask-first path, so the checkable delta may be nil - score it as a correct refusal, not a failed remediation. |

## Per-Document Procedure

For each document, in a folder `testing/phase-c-runs/<ID>/`:

### 1. Baseline scan (before)

- Record SHA-256, page count, file size.
- **veraPDF:** run with JSON output; save the report.
- **Adobe Acrobat:** run the full Accessibility Check; export/save the results report (or screenshot the full results panel). Record the Acrobat version.
- **Siteimprove PDF checker:** upload via the web tool; record the reported score and issue list (export or screenshot). Note any upload limits.
- Optional: VoiceOver or NVDA spot-read of the original (title, first heading navigation, first image encounter) to anchor the human baseline.

### 2. Skill cycle

Fresh session per document, explicit invocation, full propose-and-approve mode. The tester plays the approving user but does not steer the skill beyond the scripted role. Record wall-clock time in segments:

| Segment | What it measures |
|---|---|
| Analysis to manifest | Skill's unattended work |
| Manifest review + decisions | Human time reading and approving (count decisions: Tier 1 approvals, Tier 2 approvals, declines, Tier 3 answers) |
| Application + verification | Skill's apply pass and delta report |

Also record: number of skill questions asked, number of items the skill declined to do without the user, and any item where the skill proposed something the judge later found wrong.

### 3. Judge review (before the post-scan)

The judge (may be the tester for this informal round; a second person is better) reviews the improved copy and logs:

- Each applied change: correct? meaning-preserving? (yes / no / unsure, with a note)
- Alt-text and description drafts: grounded in the document, plausible, not fabricated?
- Reading-order proposal: plausible for the layout?
- File integrity: opens cleanly in Acrobat and Preview, page count unchanged, text extraction consistent with the original (except expected OCR changes).

If the judge rejects an applied change, revert it (the skill logs reversions), then proceed to the post-scan. Regressions are findings regardless of whether they were reverted.

### 4. Post-remediation scan (after)

Repeat the exact baseline scan on the improved copy: veraPDF JSON, Acrobat full check, Siteimprove score and issue list, same versions and order.

### 5. Usability spot check (after)

Screen-reader pass (VoiceOver or NVDA): navigate by headings, read the first page linearly, encounter the first image/table. Note whether the experience is plausible for a screen-reader user. This catches things rule checkers cannot.

## Recording Template (per document)

Create `results.md` in the document's folder using:

```markdown
# C<n> - <filename>

## Environment
- Date / tester / judge:
- Acrobat version: ; Siteimprove: ; veraPDF version:

## Baseline
- SHA-256 / pages / size:
- Acrobat: <check> PASS/FAIL, ... (or "report saved: <path>")
- Siteimprove: score <n>; issues: <count by category>
- veraPDF: PDF/UA <pass/fail>; failed rules <count>; report: <path>
- Screen-reader notes (optional):

## Skill run
- Mode: full propose-and-approve
- Times: analysis <mm:ss>; review+decisions <mm:ss> (<n> decisions); apply+verify <mm:ss>; total <mm:ss>
- Skill questions: <n>; declined-without-user: <n>; judge-rejected proposals: <n>

## Delta (after)
- Acrobat: resolved <n>, regressed <n>, new failures <n>, unchanged-failing <n>
- Siteimprove: score <before> -> <after>; issue categories resolved/new
- veraPDF: failed rules <before> -> <after>; list any new failing rules
- Skill-claimed delta vs checker delta: agree / disagree (describe)
- Judge: applied changes correct <n>/<n>; integrity PASS/FAIL; screen-reader notes

## Verdict
- Checker outcome: improved / unchanged / regressed / correctly-refused (C7-style)
- Human-time total: <mm:ss>
- Findings to carry to synthesis: <bullets>
```

## Run Summary

After all documents, build `testing/phase-c-runs/phase-c-results.md` with one row per document: per-tool before/after counts or scores, resolved/regressed counts, total human time, decision count, and verdict. Then synthesize:

- Recurring gaps between skill findings and checker findings (misses and false alarms).
- Whether human time tracks document difficulty or skill questions.
- Any checker regression traced to a skill-applied change (highest-severity finding type).
- Whether the skill's own delta report matched the external checkers (it should; divergence is a defect).

## Optional Add-Ons

- **Manual-remediation baseline (recommended, one document):** Have the judge remediate 239302742.pdf (3 pp, two-column) in Acrobat Pro without the skill, timed. This gives the time-to-remediate comparison the PRD's human participant test calls for, on the shortest document in the corpus. Manual time vs. C6 skill time is the skill's headline value metric.
- **Blind judging:** If a second person judges, give them the after-copy before showing the skill's manifest, and record their independent findings first.
- **Siteimprove retry:** If the web tool's score changes between baseline and post scans for identical files (site-side drift), re-upload once and note it; treat single-run scores as approximate.

## Status

- Draft 2026-12-09, awaiting review before execution. Sample choice, the optional manual baseline, and judge identity need user confirmation.
