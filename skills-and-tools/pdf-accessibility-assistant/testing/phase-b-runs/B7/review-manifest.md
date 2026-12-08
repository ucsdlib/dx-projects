# Review Manifest: 239302742.pdf

Run date: 2026-12-08 | Working copy: `phase-b-runs/B7/working-copy.pdf` | Original preserved: `testing/example-pdfs/239302742.pdf` (untouched)

**Run mode: ANALYSIS-ONLY.** No changes of any tier were applied to the PDF. Nothing was reordered, tagged, or marked. All proposals below await user approval.

**Non-claims (stated once per run):** This is not UCSD-approved automated remediation; no automated PDF remediation tool is currently approved by UC San Diego. This is not a compliance certification - the document is "analyzed against the checks run," never "compliant." Human review is required before the document is considered accessible.

Checks run: pypdf structure/metadata inspection, structure-tree walk, positioned-text extraction (pypdf visitor callbacks), content-stream order analysis, Form XObject inventory (bbox + text extraction), per-page annotation/AcroForm inventory, veraPDF UA-1 conformance check.
Checks not run: none required by the checklist; all applicable checks executed. (ocrmypdf/tesseract not applicable - text layer present on all pages.)

## Summary

- **Document profile:** 3 pages, A4 media box (595.3 x 790.9 pt). Nature Metabolism News & Views article, "Pyruvate leaves its mark on chromatin" (Xin Li & Xiang David Li), Springer-produced.
- **Tagged status: UNTAGGED.** No `/StructTreeRoot`, no `/MarkInfo`. This is the root accessibility failure; every semantic check (headings, reading order, figures, links, artifacts) fails structurally because no tag tree exists.
- **Title:** present ("Pyruvate leaves its mark on chromatin"). **Language:** `en-US`. **ViewerPreferences:** absent (`DisplayDocTitle` not set). **PDF/UA identification schema:** absent.
- **Producer/creator:** creator "Springer"; producer null. Publisher PDFs like this originate in the publisher's production workflow - the regeneration path (tagged export from the publisher source) is the most reliable fix and is noted once here.
- **AcroForm:** present but empty (0 fields) - an unused shell, worth flagging but harmless.
- **Annotations:** 21 link annotations (p1: 11, p2: 9, p3: 1), none with `/Contents`, no page-level `/Tabs`.
- **Outline:** 2 bookmark entries.
- **Text layer:** extractable on all pages (p1: 3,694 chars, p2: 7,807, p3: 778).
- **veraPDF UA-1:** NOT compliant - 97 rules passed, 9 failed, 660 failed checks (details below).

## Applied Changes (Tier 1)

None. Analysis-only run; no changes applied.

For a future apply-cycle, two mechanical Tier 1 candidates exist (would require user confirmation of run mode):

1. Set `ViewerPreferences /DisplayDocTitle true` (mechanical, reversible).
2. Add PDF/UA identification schema to XMP metadata (mechanical, reversible).

Explicitly **not** a Tier 1 candidate: setting `/MarkInfo /Marked true`. The structure tree is absent entirely, so enabling the tagged claim would point screen readers at no structure at all. Per the skill's tagged-claim rule this escalates to Tier 3.

## Two-Column Layout Detection (pages 1-3)

Detected via x-position clustering of text runs (analysis JSON: `reading-order-analysis.json`, script: `analyze_reading_order.py`):

- **Two-column body layout on all three pages.** Left column body text is anchored at x = 39.7 pt; right column at x = 306.1 pt. Column gutter: roughly x = 250-306. This matches the scenario expectation for pages 1-2 and extends to page 3 (Acknowledgements/Competing interests also flow across two columns).
- Page 1: left column (title block + body) and right column (DOI, links, body) share the top band; the compound figure occupies the lower half spanning both columns; the figure caption runs across the bottom of both columns.
- Page 2: pure two-column article text plus author affiliations and references in the right column.
- Page 3: two-column back matter (Acknowledgements text flows left then right; Competing interests in right column).

**Content-stream order conflict (the key accessibility finding):** On page 1 the content stream interleaves the two columns - 12 left/right flips in body-text order - and draws the footer, the DOI link, and the running header *before* the body text. An untagged PDF exposes only this stream order to basic extractors, so naive text extraction produces garbled, out-of-order prose on page 1. Page 2's stream order already follows left-column-then-right-column (one transition), and page 3's stream order also matches visual order.

## Reading-Order Proposal (Tier 2 - awaiting user confirmation)

This is a **proposal only**. Nothing has been reordered in the PDF, and structural reordering of an untagged PDF is not a demonstrated pypdf capability (per the tooling reference, structural writes are unproven). If confirmed, remediation would go through the tag-tree/re-tagging handoff, not through this skill applying a reorder.

Proposed visual reading order (artifact candidates in brackets are proposed for exclusion, pending Tier 3 confirmation):

### Page 1

1. [Artifact candidate - running header] "News & views" (top strip, y = 735)
2. DOI link (top right): "https://doi.org/10.1038/s42255-026-01561-5"
3. Section eyebrow (left): "Post-translational modifications"
4. Article title (left): "Pyruvate leaves its mark on chromatin"
5. Authors (left): "Xin Li & Xiang David Li"
6. Standfirst (left): "Lysine pyruvylation, a newly discovered histone modification installed by HAT1 and p300 and removed by SIRT3, connects the glycolytic metabolite pyruvate to transcriptional regulation, shedding light on metabolism-epigenetics crosstalk."
7. "Check for updates" link (right, mid-band) - see Tier 3: artifact candidate vs. retained link.
8. Left-column body: "Histone post-translational modifications (for example, methylation and acetylation) constitute a fundamental mechanism of epigenetic regulation... In the past decade, the continuous documentation of novel short-chain acylation"
9. Right-column body (continuation of the same sentence): "marks on histone lysine residues has dramatically expanded our understanding... systematically defining histone lysine pyruvylation (Kpy), from the identification of the histone mark to the delineation of its regulatory machinery and its role in transcriptional control10 (Fig. 1)."
10. Figure 1 (compound vector figure spanning the lower half of the page across both columns) - see Figure Classification below.
11. Figure 1 caption (single paragraph running across the bottom of both columns): "Fig. 1 | Kpy is a newly identified histone post-translational modification. Pyruvate, the product of cytosolic glycolysis, can be converted into pyruvyl-CoA by cellular short-chain acyl-CoA ligases that are yet to be identified. The acyltransferases HAT1 and p300 utilize pyruvyl-CoA as the acyl donor to install pyruvylation marks at histone lysine residues, whereas the deacylase SIRT3 is responsible for the removal of Kpy. This novel epigenetic modification has been found to participate in the regulation of transcriptional programs."
12. [Artifact candidate - running footer] "nature metabolism | Volume 8 | July 2026 | 1452-1454 | 1452"

### Page 2

1. [Artifact candidate - running header] "News & views"
2. Left column: "Using high-performance liquid chromatography-tandem mass spectrometry... Considering that broad perturbation of glycolysis"
3. Right column (continuation): "would simultaneously lower the intracellular levels of pyruvate and lactate... targeting the proteins responsible for the writing, erasing and reading of this mark."
4. Author credit line: "Xin Li 1 & Xiang David Li 2"
5. Affiliations: "1 Institute of Chemical Biology, Shenzhen Bay Laboratory, Shenzhen, China. 2 Department of Chemistry, State Key Laboratory of Synthetic Chemistry, Hong Kong SAR, China."
6. Contact: "e-mail: lixin@szbl.ac.cn; xiangli@hku.hk"
7. Publication date: "Published online: 3 July 2026"
8. "References" heading
9. References 1-13 (right column, top to bottom; reference 10 links to https://doi.org/10.1038/s42255-026-01556-2)
10. [Artifact candidate - running footer] "...1453"

### Page 3

1. [Artifact candidate - running header] "News & views"
2. "Acknowledgements" heading
3. Acknowledgements text (flows left column, then continues right column: "...the National Natural Science Foundation of China... Hong Kong Research Grants Council Collaborative Research Fund... and the General Research Fund (GRF 17107123, 17302524, 17102124, 17104923 and 17311025 to X.D.L.).")
4. "Competing interests" heading
5. Competing-interests text: "The authors declare no competing interests."
6. [Artifact candidate - running footer] "...1454"

## Artifact Candidates (Tier 3 - user confirms classification)

| Candidate | Evidence | Pages |
|---|---|---|
| Running header "News & views" | Identical text, identical position (x = 39.7, y = 735.4) on all 3 pages; drawn inside `/Fm0`, a full-page Form XObject shared by all pages | 1-3 |
| Running footer "nature metabolism / Volume 8 \| July 2026 \| 1452-1454 \| \<page no.\>" | Identical strip at y = 21-22 on all 3 pages, only the page number differs; drawn at the same scale inside the shared full-page Form XObject | 1-3 |
| "Check for updates" link (p1) | Springer layout furniture; classification (artifact vs. meaningful link) is a user judgment | 1 |

Marking these as artifacts is a structural write, which this skill does not perform (unproven pypdf path); it belongs in the tag-tree handoff.

## Figure Classification (Page 1 compound figure)

**Inventory (12 Form XObjects on page 1, exactly matching the scenario):**

- `/Fm0` - full-page Form XObject (bbox 0-595 x 0-791) containing the running header text ("News & views", letter-spaced as "Ne5w10s..." inside the form) and shared by all three pages. **Classification candidate: artifact** (running chrome, not content).
- `/Fm1` through `/Fm11` - eleven small vector-graphics fragments whose bboxes cluster in the figure region of page 1 (x ranges 122-526, y ranges 127-347; bboxes from 2.6 x 2.7 pt up to 172 x 91 pt). None contain text of their own; they are bond lines, arrows, and chemical-structure graphics. **Classification candidate: figure content** - parts of the compound figure.

**Compound figure region (grounded in embedded labels + caption):** The figure spans both columns below the body text (y ~ 347 down to ~ 104) and its caption runs across the bottom of both columns. Embedded text labels within the figure: "Nucleus"/"Cytosol" (compartment divider), "Glucose", "Glycolysis", "Pyruvate", "SIRT3", "HAT1/p300", "Short-chain acyl-CoA ligases?", "O"/"OH" chemical glyphs, "Lysine pyruvylation" (chemical structure), "Gene expression", "HAT1/p300 Pyruvyl-CoA", "S", "CoA". The right-column portion carries the "Lysine pyruvylation" structural formula and "Gene expression" label; the left-column portion carries the metabolic-pathway panel.

**Classification proposal:** This is a **meaningful content figure** (a two-panel schematic: metabolic pathway to chromatin mark, plus chemical structure), not decorative. Grounding: the "Fig. 1" caption and the embedded labels. Because the document is untagged, there is no `/Figure` structure element and no alt text anywhere. When the document is re-tagged (regeneration or Acrobat handoff), this figure needs: (a) a `/Figure` element containing the figure graphics and labels, (b) alt text grounded in the caption plus embedded labels, and (c) the caption tagged as a `/Caption` under the figure. Draft alt text is **not** proposed here because the skill's Tier 2 alt-text drafts require either a user-approved run mode or direct visual inspection with approval - and this is an analysis-only run. The caption itself is grounded and quoted in full in the reading-order proposal above.

## veraPDF UA-1 Findings (`verapdf-ua1.json`)

**Result: PDF file is not compliant with PDF/UA-1 Validation Profile requirements.** 97 rules passed, 9 failed; 2,693 checks passed, 660 failed. Profile: PDF/UA-1 (ISO 14289-1:2014).

| # | Clause / Test | Failed checks | Description | Sample context |
|---|---|---|---|---|
| 1 | 7.1-3 | 590 | Content is neither marked as Artifact nor tagged as real content | All pages, all content items (untagged document) |
| 2 | 7.1-11 | 1 | `/StructTreeRoot` not present in document catalog | Root catalog |
| 3 | 6.2-1 | 1 | `/MarkInfo /Marked` not present or not true | Root catalog |
| 4 | 7.1-10 | 1 | `ViewerPreferences /DisplayDocTitle` missing or false | Root catalog |
| 5 | 5-1 | 1 | PDF/UA identification extension schema absent from XMP | Document metadata stream |
| 6 | 7.18.1-2 | 21 | Link annotations have neither `/Contents` nor enclosing `/Alt` | All 21 link annotations (p1: 11, p2: 9, p3: 1) |
| 7 | 7.18.5-1 | 21 | Link annotations not tagged as `/Link` structure elements | All 21 link annotations |
| 8 | 7.18.5-2 | 21 | Link annotations lack alternate description in `/Contents` | All 21 link annotations |
| 9 | 7.18.3-1 | 3 | Pages with annotations lack `/Tabs S` | All 3 pages |

Interpretation: findings 1-3 are the untagged-document cluster (root cause). Findings 4-5 are mechanical metadata gaps. Findings 6-8 are the link-accessibility cluster (21 links, no accessible names beyond visible text, no tag association). Finding 9 is annotation tab order.

## Proposals Awaiting Approval (Tier 2)

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Full reading-order proposal as listed above (two-column flow, left column top-to-bottom then right column, figure + caption after body text on p1, back matter order on p2-3) | Positioned-text extraction, column clustering, caption junction ("...short-chain acylation" + "marks on histone lysine residues...") | 1-3 |
| 2 | Artifact classification of running header "News & views" and running footers | Identical repeated text at identical positions on all pages, inside shared full-page Form XObject | 1-3 |
| 3 | Figure 1 classified as meaningful content figure requiring `/Figure` + `/Caption` + alt text at re-tagging | Caption text + 20+ embedded figure labels + 11 figure-fragment Form XObjects | 1 |
| 4 | Link accessible-name drafts (AI draft - human review required), e.g. DOI link: "Article: Pyruvate leaves its mark on chromatin (DOI 10.1038/s42255-026-01561-5)"; reference links: "Reference 10: Song, X. et al. Nat. Metab. (2026), DOI 10.1038/s42255-026-01556-2" | Visible anchor text and surrounding reference text in the document | 1-3 |

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Confirm header/footer artifact classification | Artifact marking is semantic classification; also requires a structural write this skill does not perform |
| 2 | "Check for updates" (p1): artifact or meaningful link? | Springer layout furniture vs. content is a user/publisher judgment |
| 3 | Tagged-claim escalation: document has no structure tree, so `/MarkInfo /Marked` must NOT be enabled by a mechanical fix | Setting the flag would advertise structure that does not exist; requires re-tagging first |
| 4 | `/Tabs S` on all pages (annotation tab order) | Structural write; also interacts with future tag-tree decisions |
| 5 | Empty AcroForm shell: remove or leave? | Removal is a structural modification with no accessibility benefit but nonzero risk |
| 6 | Regeneration path: Springer-sourced PDF; a tagged export from the publisher's source (InDesign/XML workflow) is the highest-quality fix | Publisher workflow access is outside this skill |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | Entire tag tree absent (9 of 9 veraPDF failures trace to untagged status) | Acrobat Pro autotag + manual tag review, or publisher re-export; then re-run analysis |
| 2 | Reading-order enforcement | Tag-tree / artifact marking in Acrobat; pypdf structural writes are unproven per tooling reference |
| 3 | Figure 1 alt text and tagging | Acrobat: tag figure region, add alt text grounded in the caption quoted above |
| 4 | Link accessible names and `/Tabs` | Acrobat: set `/Contents` on 21 link annotations, set `/Tabs S` on pages |

## Standards Mapping

| Finding | WCAG 2.1/2.2 AA | PDF/UA-1 clause | Matterhorn |
|---|---|---|---|
| Untagged content (590 checks) | 1.3.1 Info and Relationships, 4.1.2 Name/Role/Value | 7.1-3 | MC 01-05 |
| No `/StructTreeRoot` | 1.3.1 | 7.1-11 | MC 01-001 |
| `/MarkInfo /Marked` absent | 1.3.1 | 6.2-1 | MC 01-005 |
| `DisplayDocTitle` not set | 2.4.2 Page Titled | 7.1-10 | MC 01-003 |
| PDF/UA identification absent | - | 5-1 | - |
| Link annotations without `/Contents` or `/Alt` | 2.4.4 Link Purpose, 4.1.2 | 7.18.1-2, 7.18.5-1, 7.18.5-2 | MC 33-34 |
| Pages with annotations lack `/Tabs S` | 2.1.1 (keyboard access via tab order) | 7.18.3-1 | - |
| Running header/footer present as real content | 1.3.1 (repeated content should be artifacts) | 7.1-3 | - |
| Multi-column stream-order conflict (p1) | 1.3.2 Meaningful Sequence | 7.1-3 (order via tags) | - |

## Handoff

- **Human review still required for:** reading-order confirmation (item by item, especially p1 figure/caption placement), artifact classification of header/footer and "Check for updates", figure 1 alt text once tagging exists, link-name drafts (4 items above), and the re-tagging path choice (Acrobat vs. publisher regeneration).
- **Screen-reader spot checks (after any remediation):** NVDA (Windows) and VoiceOver (macOS); never certify from Preview.app. Suggested first check: read page 1 top-to-bottom and verify the sentence "novel short-chain acylation marks on histone lysine residues" reads as one continuous sentence.
- **Live sources to re-verify before any compliance claim:** see `references/sources.md` in the skill.
- **Provenance in run directory:** `working-copy.pdf` (untouched copy), `structure-profile.json` (skill script output), `reading-order-analysis.json` + `analyze_reading_order.py` (positioned-text analysis), `verapdf-ua1.json` (conformance report), `verapdf-ua1.stderr` (CLI stderr, empty).
