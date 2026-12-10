# Decisions Log - Run C2 (239266096.pdf)

Run date: 2026-12-09 | Reviewer: user (scripted, pre-registered answer policy) | Response received: 2026-12-09 19:23:26 PST

Each decision records the reviewer instruction, the action taken, and the rationale. Applied values are logged in [changelog-approved-tier2.json](changelog-approved-tier2.json); the cover draft is labeled **AI draft - human review required** in every log row and in the [Acrobat handoff](acrobat-handoff.md). Following run C1's precedent, the label is recorded in logs and handoff, not embedded in the PDF alt value itself, to avoid polluting screen-reader output.

## Decision 1 - Proposals 1-4 (tag corrections): APPROVED as proposed -> Acrobat handoff

Instruction: logo to /P + title-page /H1; running header artifact; dedication to /P; page numbers as artifacts.

Action: NOT applied in-PDF. Structural retagging is outside this toolchain's proven capabilities (skill tooling reference; same decision as run C1). Approved values recorded verbatim in [acrobat-handoff.md](acrobat-handoff.md) items H1-H4.

Rationale: tag-role edits are structural writes the toolchain has not demonstrated; handoff preserves the approved values without risking tree damage.

## Decision 2 - Proposal 5 (access-notice band): APPROVED - artifact on every page (standing policy) -> Acrobat handoff

Instruction: standing policy treats the per-page access-notice band as page furniture (artifact) on every page; licensing information remains visually present and is recorded in the handoff for anyone who needs it.

Action: NOT applied in-PDF (structural); recorded as Acrobat handoff item H5 covering pp. 1-3 (the pp. 4-12 instances were already artifacted by the tagging engine). The full notice text is quoted in the handoff so the licensing information remains retrievable.

Rationale: consistent artifact treatment across pages; the user's standing policy resolves the Tier 3 question.

## Decision 3 - Proposal 6 (cover alt): APPROVED - draft as written

Instruction: use the cover alt draft as written, labeled "AI draft - human review required" in the log.

Action: APPLIED in-PDF to [working-approved.pdf](working-approved.pdf): Figure p.1 /Alt set to "Book cover: Principles of Bioseparations Engineering, by Raja Ghosh, published by World Scientific, 2006." (old: placeholder "image 1"). Revert: restore /Alt from state-toolonly.pdf.

Rationale: grounded in the title-page text; run C1 established /Alt writes on the existing tree as safe and verified (tree intact, content preserved).

## Decision 4 - Proposals 7-8 (blank-page and title-page scans): APPROVED as decorative - EMPTY alt

Instruction: empty alt (no "Blank page." text; screen readers should skip it); title-page scan likewise (tagged text already conveys it).

Action: APPLIED in-PDF: Figure p.2 /Alt set to "" and Figure p.3 /Alt set to "" (old: placeholders "image 2"/"image 3").

Known consequence, reported honestly: veraPDF 7.3-1 now reports 2 failed checks (empty /Alt does not satisfy "alternative representation" - ISO 32000-1 14.7.2). This is the checker disagreeing with the decorative classification, not a regression in accessibility. The PDF/UA-clean way to express "decorative" is to remove the Figure elements from the tree (artifact them) in the Acrobat rebuild; this is recorded as handoff item H7 and would clear 7.3-1. The decorative classification itself is the user's approved semantic decision (Tier 3 question 2).

## Decision 5 - Proposal 9 (p.1 reading order): APPROVED -> Acrobat handoff

Instruction: apply the proposed page 1 reading order (H1 title first, then figure/background, then notice lines as artifacts).

Action: NOT applied in-PDF (structural reorder); recorded as handoff item H6. Note the interplay with Decision 2: once the notice lines are artifacts, the surviving tree on p.1 is Figure -> H1; the approved order puts H1 first.

Rationale: element reordering in the /K array is a structural edit outside proven toolchain writes.

## Decision 6 - Tier 3 question 2 (decorative vs meaningful): ANSWERED

Cover scan = meaningful (carries Decision 3's alt). Blank-page and title-page scans = decorative (Decisions 4). Recorded above; the cover keeps its Figure element with alt, the other two are recommended for artifact conversion in the rebuild.

## Decision 7 - Tier 3 question 3 (title value): CONFIRMED

"Principles of Bioseparations Engineering" confirmed as applied. No further action.

## Run-state summary after decisions

- Working copy: [working-approved.pdf](working-approved.pdf) (from [state-toolonly.pdf](state-toolonly.pdf), the pristine post-tagging/Tier-1 snapshot; original untouched).
- veraPDF PDF/UA-1 on working-approved.pdf: 2 rules / 8 checks failed - 7.21.4.1 t1 (6 non-embedded fonts, pre-existing) + 7.3-1 (2 checks: the approved empty decorative alts, see Decision 4). Baseline was 7 rules / 465 checks.
- Content preservation: 12 pages, 1,847 words identical vs snapshot.
- Pending human work: Acrobat structural rebuild (handoff items H1-H7), font embedding, screen-reader spot checks.
