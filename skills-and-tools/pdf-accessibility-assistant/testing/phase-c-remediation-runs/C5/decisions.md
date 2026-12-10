# Decisions Log - Run C5 (239269195.pdf)

Run date: 2026-12-09 | Reviewer: user (scripted, pre-registered answer policy) | Response received: 2026-12-09 ~19:48 PST | Discovery recorded: 2026-12-09 ~19:55 PST

Non-claims: not UCSD-approved automated remediation; not a compliance certification; human review required.

## CRITICAL CORRECTION - Decision 1's premise failed verification

The reviewer approved "keep-and-patch" based on my claim of 136 real marked-content references (5 /MCR + 131 integer MCIDs) in a content-bearing tree. **That claim was wrong.** Post-decision verification (before any write) established:

1. The page's 8 content streams contain **zero BDC operators** - no tagged content is drawn on the page. All 220 text-showing operations on the page are untagged.
2. The page has **no `Do` operators** and an **empty `/XObject` dictionary** - the two form XObjects that hold all 8 marked-content blocks in the file are never drawn:
   - Form (74,0): 25,367 ops, 6 BDCs (3 /Figure wraps with MCIDs 0-2 + nested /PlacedPDF blocks; iText "PlacedPDF" artwork container), 70 Tj ops inside - an orphan copy of artwork that is never rendered.
   - Form (98,0): 37 ops, 2 BDCs (/Span, /Lang en-GB, MCIDs 129-130) wrapping the copyright line "© 2019 Springer Nature Limited. All rights reserved." - an orphan, tagged copy of a line the page draws untagged.
3. Therefore the 131 integer `/K` references in the tree are **dangling**: they point at MCIDs that exist in no stream. The elements I called "content-bearing wrappers" are shells with phantom plumbing.
4. This is true of the **original file as shipped** (same scan on the untouched original: identical structure, BDCs only in the same two orphan forms). It is not an artifact of my pipeline.
5. veraPDF's dominant failure (rule 7.1-3, 3004 untagged-content checks) corroborates this: the actual displayed content is entirely untagged.

Consequence: the tag tree is a facade. It cannot be repaired by string-level writes, because tagging unmarked page content requires inserting BDC/EMC operators into content streams - content-stream surgery that is explicitly outside this toolchain's proven capabilities (skill tooling reference) and the C3/C6 standing rule. The prior B3 characterization ("5 marked-content references, empty shells") was closer to the truth than my intermediate assessment.

## Decision 1 - Retag decision: APPROVED keep-and-patch (premise invalidated; NOT executed; re-decision requested)

Instruction: keep-and-patch, based on the 136-reference finding.
Action: NOT executed. Keep-and-patch is not executable against a facade tree. Per the reviewer's standing instruction to present retagging for approval rather than decide unilaterally, the retag question is re-opened below.

**Revised proposal (awaiting reviewer confirmation):** with the "real structure" rationale gone, the calculus flips. The remaining options are:
1. **Engine retag from scratch (recommended for approval):** run opendataloader-pdf 2.4.4 (verified present, pinned JDK) on a fresh working copy. It writes real BDC marks into the page content and a new tree with artifact treatment - the only tooling path that fixes rule 7.1-3 (3004 failures) and produces tags for the actual poster. Known caveat: runs drawn with the three ToUnicode-less fonts (~1% of words, e.g. "RGTHQTO" for "perform") would be baked into the new tags verbatim; a tag-review manifest follows the run either way, and the ToUnicode fix remains an Acrobat/source item.
2. **Acrobat rebuild from state-toolonly.pdf:** all semantic values are pre-approved in the handoff; Acrobat's tagging tools handle the content-stream marking and font fixes with human judgment.

## Decision 2 - Alt text: APPROVED drafts (values preserved; NOT written in-PDF)

Instruction: use the grounded drafts for logo, management gears, obsessions/compulsions figure, labeled AI draft in the log.
Action: NOT written in-PDF. The approved Figure elements' marked content lives in the orphan, never-drawn form 74 (Figure 4's reference is dangling outright). Alt text on tags covering invisible content would mislead screen-reader users about visible content. All three approved drafts are recorded verbatim in [acrobat-handoff.md](acrobat-handoff.md) for application to REAL figure tags after retagging (engine run + tag-review, or Acrobat rebuild). Label "AI draft - human review required" applies.

## Decision 3 - Figure 2 as decorative artifact: APPROVED (NOT executable in-PDF)

Instruction: poster background/layout layer, mark as artifact.
Action: NOT executable in-PDF: artifacting requires content-stream BDC changes or a retag. Recorded as an approved classification in the handoff; the engine retag path would implement it automatically, or Acrobat applies it during rebuild.

## Decision 4 - PDF/UA identification: DECLINED (standing B5 precedent)

Instruction: apply only as part of full remediation once the document actually passes the checks.
Action: complied - pdfuaid was never written. veraPDF rule 5-1 remains the only metadata gap and is expected to fail until full remediation completes. Recorded in the handoff as a final-stage item after conformance passes.

## Decision 5 - Headings and reading order: APPROVED as presented (values preserved; NOT written in-PDF)

Instruction: title H1; six panel labels H2; reading order as listed.
Action: NOT written in-PDF. With the page content untagged, there are no real elements to retag or reorder - the heading strings and reading order are recorded as approved values in the handoff. Element-level mapping of panel labels to tree elements was impossible for the same reason (dump_element_texts.py found no marked text on any drawn content).

## Applied in-PDF this stage

Nothing beyond the already-applied Tier 1 set (/Lang en-GB, DisplayDocTitle, /Tabs S, header restoration) in state-toolonly.pdf. No new PDF writes were made after the facade discovery; `state-toolonly.pdf` remains the current best state (sha256 cbb75aa41f1994684a6f459c759f33f1b3325943611bc2f6510c9025a388e7ce).

## Segment timing (wall clock)

| Segment | Duration | Boundary |
|---|---|---|
| Review-and-decisions (this stage) | ~120 s | decision receipt -> facade verification complete |
| Apply-and-verify (this stage) | ~90 s | verification scripts run -> handoff package written; no PDF writes were safe |

Provenance: verify_tagged_content.py (BDC inventory + draw-path check), dump_element_texts.py (element text mapper - empty result corroborates the facade), deep_profile.py, verapdf-before/after.json.

## Decision 6 - RETAG APPROVED (reversal of Decision 1, pre-registered scripted policy)

Response received: 2026-12-09 ~20:11 PST. The reviewer approved the engine retag with the facade-tree evidence as the new premise, accepted the ~1% garble caveat (the B9 OCR quality threshold does not apply - the text layer here is substantially real), and set five conditions. Reversal rationale recorded: the Decision 1 premise (real structure worth keeping) was factually wrong; with the tree proven to be a facade, the engine retag is the correct tooling path.

Condition-by-condition outcome:

1. **Fresh working copy from the original** - complied: `working-retag.pdf` copied from the untouched original (sha1 18979dbe...), engine run produced `engine-out/working-retag_tagged.pdf`.
2. **Deep tree verification before any manifest/writes** - complied and it changed the picture again: the retagged page content stream now carries 117 BDCs (verify_tagged_content.py), all previously-visible content is tagged or artifacted, and veraPDF rule 7.1-3 dropped from 3004 failures to zero. The verified tree also exposed engine errors (see tag-review section of the manifest): the poster body wrapped in a layout /Table with TH misuse, heading assignments inconsistent with approved values (3 panel labels as /H1, 3 as /P, no title heading), 67 single-letter /P elements from curved gear-label text, no /Figure elements at all (the three illustrations were background-artifacted), and a reading order that places panel labels after their panel bodies.
3. **Approved values carry over if verification supports them** - partially: the three alt drafts have NO real /Figure elements to attach to (verification does not support in-PDF application), so they remain in the handoff. The heading values were supported for 7 verified elements and applied in-PDF via /S string retags (see judgment call below). Figure 2-as-artifact is moot for the engine tree: the engine artifacted all background/graphics content automatically. The reading order was NOT applied (array-level reorder = structural; engine order diverges from the approved sequence).
4. **pdfuaid decline stands** - complied: never written. It is now the ONLY metadata gap; once the ToUnicode fix lands, pdfuaid is the final step before a clean veraPDF run.
5. **Safe string-level writes in-PDF; structural items to handoff** - applied: 7 heading /S retags on text-verified elements (title P->H1; EPIDEMIOLOGY, MECHANISMS, DIAGNOSIS H1->H2; OUTLOOK, MANAGEMENT, QUALITY OF LIFE P->H2), each individually logged in changelog-heading-retags.json with revert instructions. Judgment call recorded: /S retags on verified elements follow C4's applied in-PDF precedent (C1's earlier routing-to-Acrobat predates C4's demonstrated /S retags); everything else structural (layout-table restructure, letter-P merging, /Figure creation, reading-order reorder, PRIMEVIEW artifact) went to the updated handoff. If the reviewer counts /S retags as structural, each is individually revertible.

## Applied in-PDF this stage (retag phase)

- Fresh copy from original + engine tag run (opendataloader-pdf 2.4.4, pinned JDK 21; user-approved Tier 2 action).
- Tier 1: /Lang en-GB, DisplayDocTitle true, /Tabs S (change-log-retag-lang.json, change-log-retag-tier1-extras.json); PDF version header restored to 1.4 after pypdf rewrite.
- 7 approved heading /S retags (changelog-heading-retags.json).
- Deliberately NOT applied: pdfuaid (Decision 4/condition 4), alt drafts (no real Figure elements - condition 3), reading-order reorder and all tree restructuring (condition 5, handoff).

## Verification (retag phase)

- veraPDF PDF/UA-1 on final-approved.pdf: 104 rules passed / 2 failed; 23,440 checks passed / 43 failed. Remaining: 7.21.7-1 (42 ToUnicode checks - accepted caveat) and 5-1 (1 pdfuaid - declined by policy). Original baseline was 7 failed rules / 3,274 failed checks.
- Content preservation: 538 words before vs 538 after, word lists identical.
- qpdf --check: clean except the pre-existing cosmetic empty name-tree warning.
- Tree verified post-retag: 1 /H1 (title), 6 /H2 (panel labels), 103 /P, 1 layout /Table (handoff item).
- Deliverable: final-approved.pdf (sha256 4d1efcccf1c753a326c2be608f17b1a9460093369b2e38ffb40e6e7630f511d0), copied from working-approved.pdf.

## Segment timing (retag phase, wall clock)

| Segment | Duration | Boundary |
|---|---|---|
| Retag + verification | 87 s | decision received -> engine run + deep verification + content-preservation checks complete |
| Apply (Tier 1 + heading retags) | interleaved with verification above | |
| Finalize + verify | 43 s | Tier 1 application -> veraPDF/qpdf/text checks -> final-approved.pdf |
