# Decisions Log - Run C1 (239302731.pdf)

Run date: 2026-12-09 | Reviewer: user (scripted, pre-registered answer policy) | Response received: 2026-12-09 19:11 PST

Each decision below records the reviewer instruction, the action taken, and the rationale. Drafts applied to [working-approved.pdf](working-approved.pdf) are individually logged in [changelog-approved-tier2.json](changelog-approved-tier2.json) and are labeled **AI draft - human review required** in every log row and in the [Acrobat handoff](acrobat-handoff.md). (The label is recorded in the logs and handoff, not embedded in the PDF alt values themselves, to avoid polluting screen-reader output.)

## Decision 1 - Heading review: APPROVED as Acrobat-handoff corrections

Instruction: remove figure-content mis-tags (panel letters p.16, peptide/ion labels p.14, glyph fragments on figure pages 2-7) and set the real section titles (Results/Discussion/Methods where visible) as headings in the rebuild.

Action: NOT applied in-PDF (structural tag editing is outside this toolchain's proven capabilities, per the skill's tooling reference). Recorded as approved values in [acrobat-handoff.md](acrobat-handoff.md).

Scope recorded:
- Mis-tags to remove: p1 "nature metabolism" H1 (masthead; recommend artifact) and p1 DOI-link H1 (retag as link content only); p2 H2 x3, p4 H2 x4, p6 H2 x4, p7 H2 x1 (glyph fragments in figure regions); p14 H1 "A" + H2 "y10 y9 y8 y7 y6 y4" + H3 "b2b3" (peptide/ion labels); p16 H1 x12 (panel letters A-L); p18 H2 "E", "M N O"; p20 H3 "A"; p21 H1 "A", "B C D E" + H2 "H I"; p24 H1 "Lactate", "Glycolysis" (graphical-summary panel titles). The p18/p20/p21/p24 items extend the reviewer's named examples; they are the same figure-content mis-tag class and were included under the approved category.
- Real section titles to set as headings: Methods (p7), Data availability (p11), Code availability (p11), References (p12), Acknowledgements (p12), Author contributions (p12), Competing interests (p12).
- "Results" and "Discussion" do not appear as visible headings anywhere in the document text (Nature-family Letter format); per "where visible in text," nothing is set for them.
- Keep: article title H1 (p1) and Methods subsection H3s (p8-11). H4 p12 "The online version" is flagged for review (likely body text, recommend removing the heading role).

Rationale: heading semantics are user judgments; the reviewer approved the correction values, and the rebuild must happen in Acrobat where tag editing is supported.

## Decision 2 - Alt text: grounded drafts for captioned figures; placeholders declined otherwise

Instruction: approve grounded drafts ONLY for figures whose captions exist in the tree, generated from caption text, each labeled AI draft; decline placeholder alt for figures without captions; do not fabricate.

Action: applied 109 grounded figure-alt drafts in-PDF to [working-approved.pdf](working-approved.pdf); 2 figures remain with placeholder alt, recorded as needing human-supplied descriptions or decorative/artifact classification.

Grounding evidence (all draft values derive from caption text in the document):
- p2 (17 panels) -> Fig. 1: caption "Fig. 1 | Comprehensive characterization of histone Kpy..." on the same page in the tree.
- p4 (51 panels) -> Fig. 2: caption on p3; images on p4 (p3 has none); consistent with the caption-precedes-images layout used by Figs. 2-4.
- p6 (5 panels) -> Fig. 3: caption on p5; images on p6.
- p14 (2) -> Extended Data Fig. 1: p14 carries "Extended Data Fig. 1 | See next page for caption."; the real caption is on p15 and p15 has no figure elements.
- p16 (3) -> Extended Data Fig. 2 (same "See next page" pattern; real caption p17).
- p18 (1) -> Extended Data Fig. 3 (real caption p19); p20 (1) -> ED Fig. 4 (caption p20); p21 (1) -> ED Fig. 5 (caption p21); p22 (1) -> ED Fig. 6 (real caption p23); p24 (27) -> ED Fig. 7 "Graphical summary..." (caption p24).
- Draft wording: "<Figure N> panel: <caption first sentence>" - honest figure identity without inventing panel-level content. The tree's 9 /Caption elements turned out to be figure-internal labels (axis titles such as "Glucose (mM)", "HEK293T"), NOT figure captions; they were not used as alt sources.

Declined / remaining:
- p1 (1 figure - logo/Crossmark region) and p25 (1 figure - stray image, no text) keep placeholder alt pending decorative/artifact classification or a human-supplied description.
- All 109 applied drafts remain "AI draft - human review required"; panel-level refinement is optional and belongs to the human pass.

Rationale: the reviewer's condition (captions exist in the tree) is satisfied for these figures; the mapping is document-verifiable and recorded above for audit. Figures without a verifiable caption mapping were not drafted, per the do-not-fabricate rule.

## Decision 3 - Links: grounded names for the 63 "Annotation" placeholders

Instruction: approve grounded names for the 63 generic links from visible anchor text and surrounding context, labeled AI draft; keep the 39 URL-text links as-is pending the reviewer's skim.

Action: applied 63 in-PDF drafts. Anchor extraction (structure-tree MCID resolution) showed all 63 are superscript citation markers ("1", "2", "1a", "2b,c", "3b-e", ...). Drafted names: "Citation <n>" (single) / "Citations <n>" (multiple or range), e.g. "Citation 1", "Citations 2b,c", "Citations 3b-e". Both the structure-element /Alt and the annotation /Contents were set (veraPDF 7.18.5 checks /Contents). The 39 URL-text links were left unchanged.

Rationale: names are grounded in visible anchor text; no interpretation beyond the citation-marker pattern was added. The 39 URL-text links await the reviewer's skim, as instructed.

## Decision 4 - Reading order: APPROVED as presented

Action: no change applied (the engine order stands). Pages 2, 4, and 16 flagged for screen-reader spot-check in the handoff.

Rationale: text-preservation check confirmed content order was preserved; visual-vs-logical order on multi-panel figure pages is the residual risk, which only human spot-checking can close.

## Decision 5 - Blank pages 26-30: KEEP (standing policy)

Instruction: keep all content; removal is not approved; making them accessible requires source regeneration or Acrobat vector-text repair (Tier 3).

Action: no change. Recorded in the handoff as a Tier 3 item with the source-regeneration / Acrobat vector-text repair paths. The veraPDF residual (1 unmapped glyph, font Harding-Regular3, p7) is likewise recorded with the Acrobat/source-regeneration path.

## Run-state summary after decisions

- Working copy: [working-approved.pdf](working-approved.pdf) (from [state-toolonly.pdf](state-toolonly.pdf), which remains the pristine post-tagging snapshot; original untouched).
- veraPDF PDF/UA-1: 106 of 107 rules pass; the 1 failed check is the pre-existing font-Unicode issue (unchanged by this stage).
- Text preservation: 14,038 words on all 30 pages, 0 diffs vs snapshot.
- Pending human work: 2 figure classifications (p1, p25), final review of 109 figure-alt drafts + 63 link-name drafts, skim of 39 URL-text links, Acrobat tag rebuild (headings), reading-order spot checks (p2/p4/p16), blank-page accessibility path decision.
