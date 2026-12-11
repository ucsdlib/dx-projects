# Review Manifest: 239302742.pdf

Run date: 2026-12-10 | Working copy: work/239302742-working.pdf | Original preserved: /Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/239302742.pdf

Checks run: pypdf structure inspection, veraPDF PDF/UA-1 (baseline), page renders (Ghostscript), link annotation inventory
Checks not run: none

## Summary
- 3 pages, Nature Metabolism "News & views" article: "Pyruvate leaves its mark on chromatin" (Li & Li, 2026)
- Title metadata: present | Language: en-US | Producer: Springer (creator)
- Tagged: NO (no structure tree) | AcroForm present (annotations only) | 2 outline entries
- Text layer usable on every page (3694 / 7807 / 778 extractable chars)
- veraPDF PDF/UA-1 baseline: 97 rule categories passed, 9 failed (660 failed checks, dominated by untagged content)
- Source-document note: this is a Springer/Nature article; an HTML version likely exists on the publisher site. Regenerating from publisher HTML is the most reliable accessibility path; continuing with PDF remediation as requested.

## Baseline veraPDF failures (categories)
1. Content not tagged (590 checks) - no StructTreeRoot
2. Marked flag missing (1)
3. PDF/UA identification schema missing (1)
4. DisplayDocTitle missing (1)
5. Link annotations lack Contents/Alt (21 links)
6. Links not tagged (21)
7. Page /Tabs missing on annotated pages (3)
8. Structure hierarchy missing (1)
9. Annotations lack alt/contents (21, same links)

## Link inventory (21 annotations)
- p1: nature.com/natmetab (masthead), DOI https://doi.org/10.1038/s42255-026-01561-5, Crossmark crossref dialog, 8 internal citation superscript links (no URI; GoTo)
- p2: nature.com/natmetab (masthead), 2 internal citation links, 2 ORCID links (0000-0001-9698-1883, 0000-0002-2797-4134), 2 mailto (lixin@szbl.ac.cn, xiangli@hku.hk), 1 DOI (10.1038/s42255-026-01556-2)
- p3: nature.com/natmetab (masthead)

## Applied Changes (Tier 1)
(none yet)

## Proposals Awaiting Approval (Tier 2)
| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Structure tagging run (opendataloader-pdf 2.4.4) on working copy, dual reading-order comparison per F9 | usable text layer on all pages; untagged document | all |

## Open Questions (Tier 3)
(pending after tagging: heading placements, alt text for Fig. 1 diagram, link description drafts, artifact treatment of masthead/footer)

## Findings Not Fixable by This Skill
(none identified yet; structural surgery beyond engine output would be Acrobat handoff)

## Handoff
- Human review still required for: all semantic content after tagging
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app
- Live sources to re-verify before any compliance claim: see references/sources.md

---

## Tagging Run (F9, approved 2026-12-10)

- Engine: opendataloader-pdf 2.4.4, run twice (default reading order, --reading-order off)
- Comparison: default spatial order interleaved page 1 columns (right-column continuation "marks on histone lysine residues..." placed immediately after the summary, before the left-column paragraph "Histone post-translational modifications..."); content-stream order matched the printed flow (label/DOI line, title, authors, summary, left column incl. cross-column sentence, right column, figure labels, caption). Evidence: work/order-default.txt vs work/order-off.txt vs rendered page-1.png
- Chosen base: --reading-order off output

## Applied Changes (Tier 1)
| # | Change | Page | Old | New | Revert |
|---|---|---|---|---|---|
| 1 | /MarkInfo /Marked | doc | null | true | restore work/tag-readingorder-off/239302742-working_tagged.pdf |
| 2 | ViewerPreferences /DisplayDocTitle | doc | false | true | apply_tier1_addendum.py old value |
| 3 | XMP pdfuaid:part | doc | null | 1 | apply_tier1_addendum.py old value |
| 4-6 | /Tabs S | pages 1-3 | null | S | apply_tier1_addendum.py old value |

Applied file: work/239302742-remediated.pdf (original preserved untouched)

## Post-Tier-1 Verification
- veraPDF PDF/UA-1: 106 rules passed, 0 failed (27,828 checks passed, 0 failed)
- Page text: identical to original on all 3 pages (3694 / 7807 / 778 chars)
- Note: passing checks include placeholders that still require human-approved replacement

## Engine Behavior Characterization
- Headings: H1 title; H2 "Acknowledgements", "Competing interests"; "References" left as P (needs retag)
- Figure: 1 /Figure with placeholder Alt "image 1"; figure has 2 empty child MCIDs
- Letter fragments: chemical-structure labels in Fig. 1 ("O", "Co A", "N H", "HN", "S", "OH") are top-level /P siblings, not figure children
- Links: 21 total; URI links got URL as Alt; 10 internal links got placeholder "Annotation" (Alt + annotation Contents)
- Artifacts: masthead ("News & views"), footer logo and volume line correctly marked as artifacts on all pages
- Lists: references tagged as /L with 13 /LI (Lbl/LBody pairs)

## Proposals Awaiting Approval (Tier 2) - tag review
| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Fig. 1 alt text draft (AI draft - human review required) | caption p.1 + visual inspection of rendered figure | 1 |
| 2 | Link descriptions for all 21 links (replace placeholders and URL-only names) | visible link text, destination names, reference list, rendered pages | 1-3 |
| 3 | Retag "References" P -> H2 | rendered heading on p.2; sibling H2s already tagged | 2 |
| 4 | Reading order confirmation (content-stream base) | column-flow comparison above | all |
| 5 | Fig. 1 stray letter fragments -> Acrobat handoff (Class C, not fixable in-PDF by this skill) | structure inspection | 1 |

## Link Description Drafts (full list)
Internal links (replace "Annotation" placeholders, visible text is the citation number):
1. p1 citation 1 -> "Go to reference 1" (dest: Kouzarides, Cell 128, 693-705 (2007))
2. p1 citation 2 -> "Go to reference 2" (dest: Kouzarides, Cell 131, 822 (2007))
3. p1 citation 3 -> "Go to reference 3" (dest: Lu & Thompson, Cell Metab. 16)
4. p1 citation 7 -> "Go to reference 7" (dest: Diehl & Muir, Nat. Chem. Biol.)
5. p1 citation 8 -> "Go to reference 8" (dest: Vander Heiden et al., Science 324)
6. p1 citation 9 -> "Go to reference 9" (dest: Zhang et al., Nature 574)
7. p1 citation 10 -> "Go to reference 10" (dest: Song et al., Nat. Metab.)
8. p1 Fig. 1 -> "Go to Figure 1" (dest: Fig. 1 caption block)
9. p2 citation 11 -> "Go to reference 11" (dest: Zhao, Zhang & Li, Curr. Opin. Struct. Biol.)
10. p2 citation 12 -> "Go to reference 12" (dest: Wang & Lin, Annu. Rev. Biochem. 90)
11. p2 citation 13 -> "Go to reference 13" (dest: Zuo et al., Cell 189)
URI links (replace URL-only names):
12. p1 article DOI -> "Article DOI: https://doi.org/10.1038/s42255-026-01561-5"
13. p1 Crossmark ("Check for updates") -> "Check for publisher updates (Crossmark)"
14-16. masthead nature.com/natmetab (p1, p2, p3) -> "Nature Metabolism website"
17. p2 ORCID 0000-0001-9698-1883 -> "ORCID record for Xin Li" (position: directly after Xin Li name)
18. p2 ORCID 0000-0002-2797-4134 -> "ORCID record for Xiang David Li" (position: directly after Xiang David Li name)
19. p2 mailto lixin@szbl.ac.cn -> "Email Xin Li at lixin@szbl.ac.cn"
20. p2 mailto xiangli@hku.hk -> "Email Xiang David Li at xiangli@hku.hk"
21. p2 reference 10 DOI -> "DOI for reference 10 (Song et al., Nature Metabolism 2026)"

## Fig. 1 Alt-Text Draft
"Diagram of the lysine pyruvylation (Kpy) pathway. In the cytosol, glucose is converted by glycolysis into pyruvate, which unidentified short-chain acyl-CoA ligases convert into pyruvyl-CoA. In the nucleus, the acyltransferases HAT1 and p300 use pyruvyl-CoA to install Kpy marks on histone proteins in nucleosomes, supporting gene expression, while the deacylase SIRT3 removes Kpy marks. An inset shows the chemical structure of lysine pyruvylation attached to a histone lysine residue."
(AI draft - human review required; grounded in the printed caption and direct visual inspection of the rendered figure)

## Open Questions (Tier 3)
| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | "Post-translational modifications" (p.1): keep as plain text (recommended - it is a topic label, not a section heading) or promote to heading? | semantic judgment |
| 2 | Confirm ORCID-to-author mapping based on link position (draft assumes 1883=Xin Li, 4134=Xiang David Li) | visual/semantic verification |

## Findings Not Fixable by This Skill
| # | Finding | Recommended path |
|---|---|---|
| 1 | Fig. 1 chemical-label letter fragments tagged as stray paragraphs | Acrobat handoff: mark fragments as artifacts or move into Figure element |

---

## Applied Changes (Tier 2, user-approved 2026-12-10) - "approve all" + recommendations accepted

Decisions recorded:
- Proposals 1-5 approved. Quick questions: "Post-translational modifications" stays plain text (recommendation accepted); ORCID mapping confirmed by position (1883 = Xin Li, 4134 = Xiang David Li).
- Proposal 5 (stray figure fragments) approved as an Acrobat handoff item, not an in-PDF write.

Writes (Class B, script work/apply_approved.py, log in JSON output; 23 changes):
| # | Change | Old | New |
|---|---|---|---|
| 1 | Figure 1 /Alt | image 1 | approved diagram description (see above) |
| 2-11 | p1 links: article DOI, citations 1,2,3,7,8,9,10, Fig.1 link, Crossmark | URL or "Annotation" | approved descriptions |
| 12-21 | p2 links: citations 11,12,13, ORCID x2, mailto x2, ref-10 DOI | URL or "Annotation" | approved descriptions |
| 22 | p3 masthead link | URL | "Nature Metabolism website" |
| 23 | "References" (p2) tag | /P | /H2 |

Both /Alt (structure element) and /Contents (annotation) were set to the same approved value for each link.

## Final Verification
- veraPDF PDF/UA-1: 106 rules passed, 0 failed (27,830 checks passed, 0 failed)
- Page text: identical to original on all 3 pages
- Rendered pages: byte-identical PNGs before/after (Ghostscript, 110 dpi)
- Structure: 1 H1, 3 H2, 47 P, 21 Link (all with approved descriptions), 1 Figure (approved alt), references list /L with 13 /LI
- Deliverable: work/239302742-remediated.pdf (single file; intermediates in work/tag-* and work/tier1-step1.pdf)

## Handoff (final)
- Open in Acrobat: /Users/d2worsham/.tritonai-harness/scratch/2026-12-10-please-use-pdf-accessibility-assistant-31b6ebba/work/239302742-remediated.pdf
- Still needs human eyes: Fig. 1 stray letter fragments (Acrobat: mark as artifacts or move into the Figure element); suggested screen-reader spot checks below
- Screen-reader spot checks: NVDA (Windows) - tab through links, jump by headings, check figure announcement; VoiceOver (macOS) - read page 1 start to caption
- Not a compliance certification; tooling result only
