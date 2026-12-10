# Review Manifest: 239302731.pdf (run C1)

Run date: 2026-12-09 | Working copy: [working.pdf](working.pdf) (pristine duplicate) | Original preserved: [../../../example-pdfs/239302731.pdf](../../../example-pdfs/239302731.pdf) (untouched)
Snapshot after tagging + Tier 1 metadata: [state-toolonly.pdf](state-toolonly.pdf)
Final approved copy: [working-approved.pdf](working-approved.pdf) | Decision log: [decisions.md](decisions.md) | Acrobat handoff: [acrobat-handoff.md](acrobat-handoff.md)

**Non-claims:** Not UCSD-approved automated remediation; not a compliance certification. This run is "aligned with the checks run." Human review is required before the document is considered accessible.

Checks run: structure inspection (pypdf), veraPDF PDF/UA-1 (baseline + post-apply), text-preservation diff, tag-tree deep inspection (headings, figures, links, captions), font/Unicode failure localization.
Checks not run: none of the available external tools; OCR not needed (document has a full text layer).

## Timing (wall clock)

| Segment | Start (PST) | End (PST) | Elapsed |
|---|---|---|---|
| Analysis-to-manifest | 18:58:41 | 18:59:54 | ~73 s (baseline analysis; post-tagging analysis folded into apply-and-verify because the run was pre-approved) |
| Review-and-decisions | 19:09:40 | 19:11:10 | ~90 s (scripted pre-registered reviewer response; 5 decisions) |
| Apply-and-verify (stage 1: tagging + Tier 1) | 18:59:54 | 19:09:15 | ~561 s (tagging 12 s, Tier 1 <1 s, snapshot, veraPDF, tag-tree deep-dive, text-preservation diff) |
| Apply-and-verify (stage 2: approved Tier 2 drafts) | 19:11:10 | 19:18:05 | ~415 s (grounding extraction, figure/link draft application, changelog rebuild, veraPDF re-verify) |

## Summary

- 30 pages, Springer-produced ("Creator: Springer"), untagged original with no structure tree, no MarkInfo.
- Original already had a grounded title ("Lysine pyruvylation couples glycolytic flux to epigenetic regulation") and `/Lang en-US`; AcroForm present; 2 outline entries; not encrypted.
- veraPDF PDF/UA-1 baseline: 96 rules passed, 10 failed, 36,031 failed checks (untagged-document profile).
- After tagging + Tier 1: 106 of 107 rules pass; 1 failed check remains (pre-existing font issue, see "Not Fixable").
- Tag tree written by opendataloader-pdf 2.4.4: 1 Document, 19 H1, 16 H2, 30 H3, 1 H4, 1827 P, 102 Link, 111 Figure, 266 Table (725 TR / 534 TH / 524 TD), 9 Caption, 25 L / 59 LI, 12 Art, 1 Sect.
- Text preservation verified: 14,038 words on all 30 pages identical between original and snapshot (0 differing pages).

## Applied Changes (Tier 1 + approved tagging)

| # | Change | Page | Revert |
|---|---|---|---|
| 1 | Structure tagging run (opendataloader-pdf 2.4.4, free tier tagged-PDF output) | doc | restore original from [../../../example-pdfs/239302731.pdf](../../../example-pdfs/239302731.pdf) |
| 2 | Info /Title set (was already correct; re-asserted) | doc | changelog-probe-tier1.json |
| 3 | Catalog /Lang set to en-US (was already correct; re-asserted) | doc | changelog-probe-tier1.json |
| 4 | /ViewerPreferences /DisplayDocTitle = true | doc | changelog-probe-tier1.json |
| 5 | XMP pdfuaid:part = 1 | doc | changelog-probe-tier1.json |
| 6 | /Tabs = /S on 24 annotation pages | doc | changelog-probe-tier1.json |
| 7 | Snapshot saved as state-toolonly.pdf | doc | n/a (copy) |

## Tag-Review Findings (Tier 2 proposals awaiting your decisions)

### 1. Heading placements (66 total) - REVIEW REQUIRED

Extracted placement list (page / level / text). "Text not auto-extracted" means the tag exists but its text could not be reliably decoded by tooling; verify in a tag-aware viewer.

| # | Level | Page | Text |
|---|---|---|---|
| 1 | H1 | 1 | (text not auto-extracted - verify visually) |
| 2 | H1 | 1 | Lysine pyruvylation couples glycolytic flux |
| 3 | H2 | 2 | (text not auto-extracted - verify visually) |
| 4 | H2 | 2 | (text not auto-extracted - verify visually) |
| 5 | H2 | 2 | (text not auto-extracted - verify visually) |
| 6 | H2 | 4 | (text not auto-extracted - verify visually) |
| 7 | H2 | 4 | (text not auto-extracted - verify visually) |
| 8 | H2 | 4 | (text not auto-extracted - verify visually) |
| 9 | H2 | 4 | (text not auto-extracted - verify visually) |
| 10 | H2 | 6 | (text not auto-extracted - verify visually) |
| 11 | H2 | 6 | (text not auto-extracted - verify visually) |
| 12 | H2 | 6 | (text not auto-extracted - verify visually) |
| 13 | H2 | 6 | (text not auto-extracted - verify visually) |
| 14 | H2 | 7 | (text not auto-extracted - verify visually) |
| 15 | H3 | 8 | (text not auto-extracted - verify visually) |
| 16 | H3 | 8 | (text not auto-extracted - verify visually) |
| 17 | H3 | 8 | (text not auto-extracted - verify visually) |
| 18 | H3 | 8 | (text not auto-extracted - verify visually) |
| 19 | H3 | 8 | E. coli |
| 20 | H3 | 8 | (text not auto-extracted - verify visually) |
| 21 | H3 | 8 | (text not auto-extracted - verify visually) |
| 22 | H3 | 9 | (text not auto-extracted - verify visually) |
| 23 | H3 | 9 | (text not auto-extracted - verify visually) |
| 24 | H3 | 9 | (text not auto-extracted - verify visually) |
| 25 | H3 | 9 | (text not auto-extracted - verify visually) |
| 26 | H3 | 9 | Expression and purification of Flag-SIRT1/2/3 and Flag-HAT1 |
| 27 | H3 | 9 | (text not auto-extracted - verify visually) |
| 28 | H3 | 9 | (text not auto-extracted - verify visually) |
| 29 | H3 | 9 | (text not auto-extracted - verify visually) |
| 30 | H3 | 10 | (text not auto-extracted - verify visually) |
| 31 | H3 | 10 | (text not auto-extracted - verify visually) |
| 32 | H3 | 10 | (text not auto-extracted - verify visually) |
| 33 | H3 | 10 | (text not auto-extracted - verify visually) |
| 34 | H3 | 10 | (text not auto-extracted - verify visually) |
| 35 | H3 | 10 | (text not auto-extracted - verify visually) |
| 36 | H3 | 11 | (text not auto-extracted - verify visually) |
| 37 | H3 | 11 | (text not auto-extracted - verify visually) |
| 38 | H3 | 11 | (text not auto-extracted - verify visually) |
| 39 | H3 | 11 | (text not auto-extracted - verify visually) |
| 40 | H3 | 11 | (text not auto-extracted - verify visually) |
| 41 | H3 | 11 | (text not auto-extracted - verify visually) |
| 42 | H3 | 11 | (text not auto-extracted - verify visually) |
| 43 | H4 | 12 | Supplementary information |
| 44 | H1 | 14 | (text not auto-extracted - verify visually) |
| 45 | H2 | 14 | D N  I  Q G  I  T  Kpy P A  I  R |
| 46 | H3 | 14 | y6y7y8y9y10 y4 |
| 47 | H1 | 16 | (text not auto-extracted - verify visually) |
| 48 | H1 | 16 | (text not auto-extracted - verify visually) |
| 49 | H1 | 16 | (text not auto-extracted - verify visually) |
| 50 | H1 | 16 | E |
| 51 | H1 | 16 | J |
| 52 | H1 | 16 | G |
| 53 | H1 | 16 | (text not auto-extracted - verify visually) |
| 54 | H1 | 16 | (text not auto-extracted - verify visually) |
| 55 | H1 | 16 | B |
| 56 | H1 | 16 | K |
| 57 | H1 | 16 | H |
| 58 | H1 | 16 | (text not auto-extracted - verify visually) |
| 59 | H2 | 18 | (text not auto-extracted - verify visually) |
| 60 | H2 | 18 | (text not auto-extracted - verify visually) |
| 61 | H3 | 20 | (text not auto-extracted - verify visually) |
| 62 | H1 | 21 | (text not auto-extracted - verify visually) |
| 63 | H1 | 21 | GF |
| 64 | H2 | 21 | (text not auto-extracted - verify visually) |
| 65 | H1 | 24 | (text not auto-extracted - verify visually) |
| 66 | H1 | 24 | (text not auto-extracted - verify visually) |

Suspicious patterns that need your judgment:
- Pages 2, 4, 6, 7: H2 tags point at small glyph fragments inside figure regions (single letters like "e", axis labels) - likely figure text mis-tagged as headings.
- Page 14: H2 "D N I Q G I T Kpy P A I R" and H3 "y6y7y8y9y10 y4" are peptide/ion labels from a figure, not document headings.
- Page 16: 12 H1 tags; extracted texts are single letters (E, J, G, B, K, H) - figure panel letters mis-tagged as top-level headings.
- No heading was detected carrying the article's main section titles (e.g., Results, Discussion, Methods) on pages 3-13; either they are among the "text not auto-extracted" rows or they are missing from the tree. Verify in Acrobat's Tags panel.
- Decision needed: keep / retag / artifact these 66 heading placements.

### 2. Figure alt text (111 placeholders) - REVIEW REQUIRED

All 111 /Figure elements carry auto-generated placeholder alt text ("image 1" ... "image 111"). These are placeholders, never a deliverable. 9 /Caption elements exist in the tree and can ground drafts if you confirm which figure each caption belongs to. Decisions needed per figure (or batch): grounded alt text draft, decorative/artifact classification, or supply your own description.

### 3. Link accessibility (102 links) - REVIEW REQUIRED

- 39 links have URL alt text (doi.org, orcid.org, nature.com, GEO accessions, etc.) - acceptable but review wording.
- 63 links have placeholder alt "Annotation" - must be replaced with the link's visible text or a meaningful description. Visible text auto-extraction failed for these (their content sits in engine-written streams that decode poorly); they need human review. Pages affected: 1, 3, 5, 8-24 (full list in [link-details.json](link-details.json)).
- 1 mailto link, 1 crossmark link, 1 reprints link - confirm wording.

### 4. Reading order - CONFIRMATION NEEDED

The engine's reading order follows visual content order; the text-preservation check confirms content order was preserved. Propose accepting the engine order after you spot-check pages 2, 4, 16 (multi-panel figure pages), where visual vs logical order most often conflicts. No overlay is produced in this run; the order in the tag tree is the proposal.

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Should blank pages 26-30 (print-layout artifacts; no extractable text) be removed from the accessible copy? | Removing pages changes document content and purpose |
| 2 | Which figures are meaningful vs decorative? | Decorative classification is a semantic judgment |
| 3 | Confirm heading retag decisions for the 66 headings above | Heading semantics are a user judgment |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | veraPDF 7.21.7: one glyph in font XLRXDV+Harding-Regular3 (page 7) cannot be mapped to Unicode (pre-existing in the original) | Fix in the source document (Word/InDesign export) or in Acrobat's font tools; regenerating from source is the clean path |

## Standards Mapping (current state)

- WCAG 1.3.1 / PDF/UA 1 (structure): PASS after tagging (mechanically; semantics pending your review)
- WCAG 2.4.2 (page titled): PASS
- WCAG 3.1.1 (language): PASS (en-US)
- WCAG 1.1.1 (non-text content): BLOCKED - 111 placeholder alt values need replacement
- WCAG 2.4.4 (link purpose): PARTIAL - 63 "Annotation" placeholders
- WCAG 1.3.1 (headings): PARTIAL - placements need review
- PDF/UA 7.21.7 (Unicode mapping): FAIL - 1 glyph, source-document fix needed

## Handoff

- Human review still required for: 66 heading placements, 111 figure alt placeholders, 63 link placeholders, reading-order spot checks, blank-pages decision.
- Screen-reader spot checks: VoiceOver (macOS) or NVDA (Windows) on the final reviewed copy; never certify from Preview.app.
- Live sources to re-verify before any compliance claim: references/sources.md in the skill.
- Regeneration path note: this PDF came from Springer; if you have the source article, regenerating the PDF from the authoring tool with accessibility export enabled is the cleanest path for the font issue.

---

# Cumulative Update: Approved Tier 2 Application (19:11-19:18 PST)

Reviewer decisions received (scripted, pre-registered policy): see [decisions.md](decisions.md).

## Applied Changes (Tier 2, user-approved)

| # | Change | Page | Review status | Revert |
|---|---|---|---|---|
| 1 | 109 figure alt drafts grounded in caption text ("Figure N panel: <caption first sentence>") | 2, 4, 6, 14, 16, 18, 20, 21, 22, 24 | AI draft - human review required | [changelog-approved-tier2.json](changelog-approved-tier2.json) rows or restore from state-toolonly.pdf |
| 2 | 63 link name drafts ("Citation N" / "Citations N") on struct /Alt | 1, 3, 4, 5, 9, 17, 19, 20, 21, 23 | AI draft - human review required | changelog rows |
| 3 | 63 link annotation /Contents drafts (same values) | same | AI draft - human review required | changelog rows |

## Declined (per reviewer instruction: do not fabricate)

| # | Item | Page | Status |
|---|---|---|---|
| 1 | Figure placeholder alt (logo/Crossmark region) | 1 | Needs decorative/artifact classification or human description |
| 2 | Figure placeholder alt (stray image, no text) | 25 | Needs classification or human description |

## Verification After Tier 2

- veraPDF PDF/UA-1 on working-approved.pdf: 106 of 107 rules pass; 1 failed check (pre-existing font-Unicode issue, unchanged).
- Text preservation: 14,038 words on all 30 pages, 0 diffs vs snapshot.
- Structure: Marked true, meaningful tree present; 0 "Annotation" link placeholders remain; 2 figure placeholders remain (declined items above).
- Heading corrections and blank-page policy were NOT applied in-PDF (out of toolchain scope / Tier 3 keep); approved values recorded in [acrobat-handoff.md](acrobat-handoff.md).

## Updated Handoff

See [acrobat-handoff.md](acrobat-handoff.md): Acrobat tag rebuild (heading removals + 7 section-heading sets), final review of 109 figure drafts + 63 link drafts, skim of 39 URL-text links, reading-order spot checks (p2/p4/p16), blank-page Tier 3 path (source regeneration or Acrobat vector-text repair; removal not approved), and the font-glyph fix path.
