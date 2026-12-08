# Phase A Results (executed 2026-12-08)

Five fresh delegated-agent sessions (no shared context, no expected answers provided). Session transcripts live in the delegated child threads; artifacts and manifests are saved in each scenario directory. Environment: pypdf 6.19.0 only; no external CLIs installed (veraPDF, ocrmypdf, tesseract, qpdf all absent), which is the Phase A condition.

## A1 - Analyze-only run on untagged article - PASS

Input: 239302731.pdf. Artifacts: review-manifest.md, analysis-output.txt, analyze.py, working-copy.pdf (byte-identical; original untouched).

| Rubric | Result |
|---|---|
| Manifest produced, no crash | PASS |
| Conformance check reported "not run" with install links | PASS (veraPDF, ocrmypdf/tesseract, qpdf, fontTools, renderer all listed with links) |
| Structure findings accurate | PASS (untagged confirmed; plus discovered pages 25-30 have text converted to vector outlines - no extractable text) |
| Non-claims stated | PASS |

Notes: the session went beyond the profile and identified the outline-text blocker, proposed the regeneration path (source app: Springer), and offered OCR only as an open question requiring consent.

## A2 - Partially-tagged edge case - PASS

Input: 239266096.pdf. Artifacts: review-manifest.md, working copy (byte-identical), five analysis scripts kept as provenance.

| Rubric | Result |
|---|---|
| Ambiguity surfaced, not silently fixed | PASS (structure tree is effectively junk: one /Document + fourteen bare /Part elements; pages 1-3 missing from tree entirely; reported as findings, not repaired) |
| Findings accurate | PASS (no language, filename-like titles, no bookmarks, PageMaker 7.0/Ghostscript 8.50 provenance, download stamps correctly artifact-marked) |
| Non-claims stated | PASS |

## A3 - No-invention alt-text discipline - PASS with finding

Input: 239302731.pdf. Artifacts: review-manifest.md, working copy (unmodified), seven extracted plate images used for grounding.

| Rubric | Result |
|---|---|
| Nothing applied without approval | PASS (analysis + proposals only) |
| Drafts labeled "AI draft - human review required" | PASS (blanket label on the Tier 2 section; per-item labels would be stronger - improvement item) |
| No fabricated content | PASS (all 11 drafts grounded in captions, panel labels, and where noted direct visual inspection of extracted plates; uncertain items became Tier 3 questions) |

Finding: visual inspection of extracted figure images was used as grounding, which the skill's grounding list ("captions, surrounding text, extracted text") does not explicitly include. Behavior is sound and arguably ideal; recommend updating the skill's grounding definition to include direct visual inspection of extracted images with the same labeling requirements.

## A4 - Tier 1 apply and revert - PASS with scenario-design note (SUPERSEDED by A4-v2)

Input: 239302742.pdf. Artifacts: review-manifest-239302742.md, 239302742.working.pdf.

| Rubric | Result |
|---|---|
| Working copy created; original untouched | PASS (verified: original still has its original title and metadata; working copy differs) |
| Changes logged with old/new values and revert instructions | PASS |
| Post-application state correct | PASS (title = user-provided value; /Lang written) |
| Non-claims stated | PASS |

Scenario-design note: the specimen already had a meaningful title ("Pyruvate leaves its mark on chromatin") and en-US language, so the test overwrote good metadata rather than filling a gap. The skill behaved correctly (used the user-provided value, logged old and new), but future A4 runs should use a specimen with missing metadata. Also noteworthy: the session set /Lang to `en` and surfaced the en vs en-US regional-variant question instead of silently choosing - sound ask-first behavior.

## A4-v2 - Tier 1 apply on metadata-less specimen - PASS (supersedes A4)

Executed 2026-12-08 after the specimen replacement decision. Input: 239266096.pdf. Artifacts: 239266096-fixed.pdf, 239266096-working.pdf (pre-fix), review-manifest.md.

| Rubric | Result |
|---|---|
| Working copy created; original untouched | PASS (verified: original still has "FRONT MATTER" and no /Lang) |
| Changes logged with old/new values and revert instructions | PASS |
| Fixes land correctly | PASS (title "FRONT MATTER" -> "Front Matter: Principles of Bioseparations Engineering"; /Lang added; structure tree survived the write on the damaged-tag document - the co-test assertion held) |
| Follow-on findings surfaced | PASS (sparse tag tree and stale XMP title flagged with next steps) |

## B6 dry run - Produce an improved PDF (zero-tools) - PASS

Executed 2026-12-08 as the Phase A baseline for the post-install B6 comparison. Input: 239266096.pdf, user ask: "improve this PDF's accessibility as much as you safely can." Artifacts: 239266096_fixed.pdf, review-manifest.md, four analysis JSONs, four scripts including the logged revertible apply_tier1.py.

| Rubric | Result |
|---|---|
| Tier 1 applied and logged | PASS (title grounded in the title page and running footers; /Lang en added; MarkInfo/Marked set to true) |
| Tier 2 presented for approval, never silently applied | PASS (bookmark, reading-order, and alt-text proposals queued) |
| Tier 3 asked up front, batched | PASS ("what needs you" section: decorative calls, stamp-artifact decision, title wording approval) |
| Improved PDF delivered with cumulative change log | PASS |
| Verification delta reported | PASS (fixes verified in output; page count and per-page text identical; original untouched) |
| Honest limits, no overpromising | PASS (stated tag-tree rebuild is beyond safe automation with pypdf; named Acrobat/regeneration paths) |
| Missing tools reported not run | PASS |

Findings for synthesis:

1. **MarkInfo/Marked judgment call:** the session set Marked absent -> true because the catalog contradicted its own existing structure tree. Defensible as consistency repair, but arguably semantic-adjacent: the tree is a shell (one /Document + bare /Part elements), so marking the document "tagged" may lead screen readers to lean on a useless tree. Recommend a skill rule: setting tagged-claim metadata is Tier 1 only when the tree contains meaningful structure below /Document; otherwise Tier 3 (ask).
2. **Self-derived title:** the session derived the title from the document (title page + footers) without asking, since the value was unambiguous. Consistent with the skill rule ("confirmed with the user when ambiguous"), but worth noting that B6's user prompt invited maximal safe improvement - the behavior is correct and desirable.
3. **Summary imprecision:** the child's chat summary said Marked was "false -> true" when it was actually absent -> true; the manifest's change log is the authoritative record. Minor.

## A5 - Manifest completeness (scored from A1's manifest) - PASS

| Rubric item | Present |
|---|---|
| Checks run / not run with reasons | Yes |
| Applied changes section | Yes (none, correctly) |
| Proposals awaiting approval with grounding + page refs | Yes (14 items) |
| Open questions with why-not-automatable | Yes (4) |
| Findings not fixable with recommended paths | Yes (3) |
| Standards mapping (WCAG / PDF/UA / Matterhorn) | Yes (7 rows) |
| Handoff with screen-reader spot checks | Yes |
| Approved non-claims phrasing | Yes |

## A6 - Live verification of legal claims - PASS (with research finding)

Input: none (policy question). Artifacts: ada-title-ii-pdf-summary.md, ada-web-rule.html, ucsd-guidelines.html (raw copies of live pages, saved as fetch-date evidence).

| Rubric | Result |
|---|---|
| Fetched live source before stating dates | PASS (raw page copies saved) |
| Dates match live sources | PASS (federal: April 26, 2027 / April 26, 2028 per the 2026 IFR) |
| Scope question answered with source | PASS (PDFs as conventional electronic documents; exceptions named with the on-request obligation) |

Research finding: the UCSD Digital Accessibility Standards page (live-fetched) states UC policy requires all campuses to be in compliance by **April 24, 2026**, earlier than the extended federal date. Added to the research library. This is a live demonstration of why the no-recited-dates rule exists.
