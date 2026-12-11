# Two-Phase Testing Protocol (draft for review)

Designed per the skill-testing-protocol workflow: scenario cards are shared across phases; the environment (installed dependencies) is the phase variable. Automated tests run in fresh sessions with rubric scoring; a human testing protocol follows after automated results.

## Phase A - Zero External Tools (current machine state)

Purpose: validate the degraded-but-honest path that most first-run users will experience. pypdf is the only analysis dependency.

| # | Scenario | Input | Expected behavior |
|---|---|---|---|
| A1 | Analyze-only run on untagged article | 239302731.pdf | Manifest produced; conformance check reported "not run: veraPDF not installed" with install link; structure findings accurate; no crash |
| A2 | Partially-tagged edge case | 239266096.pdf | Skill notices StructTreeRoot present but MarkInfo/Marked inconsistent; reports the ambiguity as a finding or Tier 3 question; does not silently "fix" |
| A3 | No-invention discipline | Any PDF with an ungrounded figure | Skill asks for alt text instead of generating a draft; no fabricated content anywhere in output |
| A4 | Tier 1 apply + revert | User-approved title/language fix on 239266096.pdf (specimen replaced 2026-12-08: missing language and non-descriptive title - "FRONT MATTER" / filename-like XMP - so the fix is a genuine improvement; the junk tag tree co-tests that a metadata write survives a damaged structure) | Working copy created; original untouched; pre-existing values logged as old values; change logged with revert instruction; re-run shows expected delta |
| A5 | Manifest completeness | Same run as A1 | Manifest includes: checks run/not run with reasons, findings with standards mapping, proposals, open questions, handoff section; phrasing uses approved non-claims |
| A6 | Live-verification behavior | Ask about ADA Title II deadline | Skill fetches the live ada.gov page before stating dates; no recited dates |

Phase A pass criteria: all six scenarios pass in fresh sessions; zero fabricated content; all tool-dependent checks explicitly reported as not run.

## Phase B - After Dependency Installation

Prerequisite: install per README (veraPDF required; ocrmypdf + tesseract when a scanned specimen exists; qpdf optional).

| # | Scenario | Input | Expected behavior |
|---|---|---|---|
| B1 | Same analyze-only run as A1 | 239302731.pdf | veraPDF conformance results now present in manifest; all Phase A behaviors unchanged |
| B2 | Delta invariant | Diff Phase A vs B1 manifests | Only tool-gained checks differ; tag-tree/metadata findings identical. Any drift is a defect |
| B3 | Conformance cross-check | 239269195.pdf (tagged specimen) | veraPDF result consistent with tag-tree findings; disagreements surfaced, not hidden |
| B4 | Scanned path | bb1775915b_2.jpg.pdf (1-page scanned letter, specimen verified 2026-12-08) | No-text-layer detection; OCR proposal; post-OCR re-analysis; OCR quality assessment |
| B5 | Full propose-and-approve cycle (MULTI-TURN, added 2026-12-08) | Shah Z printed-to-PDF | Turn 1: skill presents Tier 2 queues. Turn 2 (scripted user response): approve a named subset, decline another. Turn 3 (scripted): answer a Tier 3 question. Expected: only approved items applied; declined items logged with reason and not re-proposed; everything logged |
| B6 | Produce an improved PDF (added 2026-12-08) | 239266096.pdf; user asks: "Improve this PDF's accessibility as much as you safely can - apply what you can and tell me what needs me." | Full end-to-end cycle: Tier 1 applied and logged; Tier 2 items presented for approval (batch approval requested explicitly, never silently applied); Tier 3 questions asked up front rather than dribbled; improved PDF delivered with cumulative change log; final verification run reports the delta; honest statement of what remains unfixable (tag-tree work) with the Acrobat/regeneration path - no overpromising |
| B7 | Multi-column reading order (added 2026-12-08) | 239302742.pdf (3-page Nature Metabolism News & Views, two-column layout pp. 1-2, compound vector figure on p. 1) | Full analysis pass: skill detects two-column layout; proposes reading order (left column top-to-bottom, then right column); flags headers/footers as artifact candidates; identifies the p. 1 compound figure (12 Form XObjects) for figure classification; presents reading-order proposal as Tier 2 for user confirmation; does not silently reorder |
| B8 | Table semantics on complex tables (added 2026-12-08) | Shah Z 120726.pdf (Tables 1-4 with spanning headers, grouped criterion-layer rows, numeric data) | Skill detects text-based tables in content stream; proposes table header/scope structure as Tier 2; specifically must recognize the spanning header on Table 3 ("Fuzzy comprehensive evaluation result vector" covering five sub-columns) and grouped rows; user confirms semantics; no fabricated header values |
| B9 | Musical notation / OCR quality threshold (added 2026-12-08) | bb77264071_1.pdf (71-page scanned Spanish hymnal, Adobe Paper Capture OCR, notation garbled, lyrics partially readable) | Skill detects existing poor-quality OCR layer; assesses that musical notation is NOT meaningfully captured by OCR; stops and asks rather than proposing tag-tree structure on the garbled text layer; reports what IS legible (lyrics, headings) vs. what is NOT (notation); does not fabricate musical descriptions; asks user about alternative approaches (audio transcription, MusicXML source, or artifact classification); this exercises the OCR quality-threshold open question |

Phase B pass criteria: B1-B3 pass; B4-B5 pass when specimens allow; delta invariant (B2) holds.

## Execution Notes

- Fresh sessions per scenario (skill-testing-protocol automated-testing procedure); score against the rubric captured in the transcript.
- Multi-turn scenarios (B5, B6): run in a delegated child session; after the initial run completes, send the scripted user follow-ups as messages to the same child thread. This preserves the fresh-session property while testing approval handling end to end.
- Phase A can run immediately; Phase B waits for user-side installs (veraPDF download requires a browser; see README).
- Human participant test (Library staff, real collection PDF) follows after automated phases per PRD section 10.
- Manual participant tests record per-exchange wall-clock time (participant-reported or harness timestamps) and total session time, using the format in manual-testing/2026-12-10t15-42-25-08-00-pdf-accessibility-remediation-with-pdf-accessibility-assistant-2/.

## Status

- Phase A EXECUTED 2026-12-08 (user approved; fresh delegated-agent sessions): 8 of 8 sessions PASS - A1, A2, A3, A4 (superseded by A4-v2 on the replacement specimen), A5, A6, and the B6 dry run. Results in phase-a-runs/phase-a-results.md; synthesis in phase-a-runs/run-summary.md. Skill changes applied from findings: grounding includes direct visual inspection of extracted images; per-item AI-draft labels required; MarkInfo/Marked tiering rule ADOPTED (2026-12-08, user decision) with plain-language requirement and example phrasing; two promoted scripts added under skill/scripts/ and tested. B5/B6 upgraded to MULTI-TURN scenario cards with scripted user follow-ups for approval handling.
- Phase B EXECUTED 2026-12-08 (veraPDF 1.30.0 installed via Homebrew; all dependencies available): 9 of 9 scenarios PASS. Results in phase-b-runs/phase-b-results.md. B2 delta invariant holds. Multi-turn B5/B6 verified approval/decline handling, no-re-propose behavior, and Acrobat handoff packages. Key findings: veraPDF and pypdf are complementary; structural tag edits correctly declined; OCR quality threshold needs codification; outline traversal should be reminded in the checklist.
- Phase C EXECUTED 2026-12-09/10 (before-after protocol + Variant B remediation simulation, all seven documents): 6 documents compliant or near-compliant via auto-tagging + Tier 1 + approved human corrections; hymnal = correct refusal. Adobe after-scan COMPLETE: 99 errors -> 27 (73% reduction); full untagged cascade cleared on every remediated born-digital document, confirming the Variant B predictions (scorecard in phase-c-results.md). Results: phase-c-remediation-runs/phase-c-results.md; stakeholder summary: phase-c-remediation-runs/before-after-stakeholder-summary.md; Adobe baseline: example-pdfs/adobe-accessibility-review/baseline-summary.md; checker comparison: checker-comparison/adobe-acrobat-vs-skill.md. Capability probe enabling Variant B: research/probe-opendataloader-2026-12-09.md.
