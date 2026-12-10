# Review Manifest: 239269195.pdf

Run date: 2026-12-09 | Run: phase-c C5 | Working copy: `working-copy.pdf` (this folder) | Original preserved: `/Users/d2worsham/Code/dx-projects/skills-and-tools/pdf-accessibility-assistant/testing/example-pdfs/239269195.pdf` (sha1 18979dbe9fe1bc3e54c6eb50dc6f36d9cbc65063, sha256 4fe14c4494320a6f4db88a93f12fd7331a0de668770f98da5bc6aa2a3cc9659b, unmodified)

Non-claims: this run is not UCSD-approved automated remediation and is not a compliance certification. Results are "aligned with the checks run" only; human review is required before the document is considered accessible.

Checks run: pypdf structure-tree walk (deep_profile.py), pypdf metadata/text extraction, veraPDF PDF/UA-1 (`--flavour ua1`), qpdf --check, visual inspection of rendered page and each figure region, font/ToUnicode audit, XMP inspection.
Checks not run: OCR (text layer already present; garble is limited, see below), secondary checkers (outloud/horn not installed), opendataloader tagging (awaiting your decision, see Proposal 1).

## Summary

1-page A3 (1190.55 x 841.89 pt) Springer/Nature conference poster, "Obsessive–compulsive disorder" (Nature Reviews Disease Primers, doi:10.1038/s41572-019-0112-1). Producer iText 5.3.5, Creator Springer. Not encrypted. No bookmarks. AcroForm present but contains no fields.

veraPDF PDF/UA-1: FAIL - 99 rules passed, 7 failed; 1607 checks passed, 3274 failed (3004 of those are the single untagged-content rule 7.1-3). qpdf: clean except one warning (an empty name/number tree node, object 103; cosmetic).

Tag-tree verdict (this run's own walk, superseding the prior B3 characterization): the tree is NOT an empty shell. 65 structure elements; 5 /MCR dictionaries + 131 integer MCID references = 136 marked-content references. All 23 /Story wrappers (RoleMap /Sect) resolve to content-bearing leaves (custom Springer roles mapped to /P via RoleMap); zero contentless containers. What the tree genuinely lacks: no heading tags at all, no /Alt or /ActualText anywhere (4 bare /Figure elements), and no artifact treatment of decorative/background content.

Text layer: present and mostly clean (~4076 extracted chars). A small subset of runs is garbled ("RGTHQTO", "HWTVJGT", "QH", "NKHG", "CSTC") because three embedded CID fonts (TT1/TT2/TT3, DiverdaSansCom) have no /ToUnicode map (veraPDF 7.21.7-1, 42 checks). Approx. 1-2% of extracted characters are affected; some garbled strings are Caesar-shifted fragments of real words, so the content is recoverable by a human but not by machine tagging.

Figures identified by direct visual inspection of the rendered page and each /Figure /BBox region:
- Figure 1 (top right, BBox 917.6,765.7-1154.7,806.7): "Nature Reviews | Disease Primers" logo.
- Figure 2 (near-full-page, BBox 2.7,17.4-1182.6,728.9): the poster's background/layout graphic layer (head silhouette and dotted background spanning the poster body).
- Figure 3 (center, BBox 374.9,6.6-858.3,697.4): head silhouette with four interlocking gears labelled Psychotherapy, Psychoeducation, Neuromodulation, Pharmacological therapy, plus a callout that selective serotonin reuptake inhibitors are first-line pharmacological therapy for OCD.
- Figure 4 (bottom right, BBox 827.5,6.1-1146.6,214.0): split head silhouette contrasting obsessions labels (concerns about dirt and germs, thoughts about harm, forbidden thoughts, symmetry, hoarding) with compulsions labels (washing/showering/cleaning, checking, checking/mental rituals/praying, ordering/straightening/repeating/counting, hoarding behaviours).

## Applied Changes (Tier 1)

| # | Change | Page | Old | New | Revert |
|---|---|---|---|---|---|
| 1 | Set catalog /Lang | doc | (absent) | `en-GB` (extracted text uses British spelling) | `python3 skill/scripts/apply_tier1.py` cannot unset; restore original file, or set another language on request |
| 2 | Set /ViewerPreferences /DisplayDocTitle | doc | (absent) | `true` | remove the key from the working copy |
| 3 | Set catalog /Tabs | doc | (absent) | `/S` (structure order) | remove the key from the working copy |
| 4 | Restore PDF version header after pypdf rewrite | doc | `%PDF-1.3` (pypdf artifact) | `%PDF-1.4` (original declaration) | n/a - restoration of original value |

Change logs: `change-log-lang.json`, `change-log-tier1-extras.json`. `/MarkInfo /Marked` was already `true` and the tree is meaningful, so it was left untouched. Document title already correct ("Obsessive–compulsive disorder"), untouched. PDF/UA identification schema deliberately NOT written - see Open Question 1.

## Post-Application Verification

- veraPDF PDF/UA-1 after Tier 1: 102 rules passed / 4 failed (was 99/7); 1831 checks passed / 3051 failed (was 1607/3274). Rules fixed: 7.1-10 (DisplayDocTitle), 7.2-34, 7.2-33 (language). Remaining: 5-1 (PDF/UA ID - held for your decision), 7.3-1 (4 figure /Alt), 7.1-3 (3004 artifact), 7.21.7-1 (42 ToUnicode). Full JSON: `verapdf-after.json`.
- qpdf --check: clean except the same pre-existing cosmetic warning (empty name/number tree node).
- Structure tree intact after writes (same root keys); text extraction unchanged (4076 chars); working copy sha256 `cbb75aa41f1994684a6f459c759f33f1b3325943611bc2f6510c9025a388e7ce`.
- Tool-only snapshot: `state-toolonly.pdf` (sha256 identical to working copy at snapshot time).

## Run Timing (wall clock)

| Segment | Duration | Boundary |
|---|---|---|
| Analysis-to-manifest | 143 s | run start -> review manifest saved |
| Review-and-decisions | 10 s (in-run classification; OPEN - awaiting your decisions) | manifest saved -> tool-only snapshot |
| Apply-and-verify | 28 s | manifest saved -> final verification complete (Tier 1 application, header restoration, veraPDF/qpdf re-runs) |

## CORRECTION (appended after reviewer decisions; supersedes the tag-tree verdict above)

The "Tag-tree verdict" and Proposal 1 rationale in this manifest were wrong. Post-decision verification before any write established:

1. The page's 8 content streams contain zero BDC operators; all 220 text operations on the page are untagged (both pypdf and pikepdf parse agree; per-stream op counts are complete).
2. The page has no `Do` operators and an empty /XObject dictionary. The two form XObjects holding all 8 marked-content blocks in the file are never drawn: form (74,0) (25,367 ops; 3 /Figure BDCs + nested /PlacedPDF blocks; iText PlacedPDF artwork container) and form (98,0) (a tagged copy of the copyright line, /Lang en-GB baked in by iText).
3. The 131 integer /K references are therefore dangling - they point at MCIDs that exist in no stream. The earlier claim of "136 marked-content references, content-bearing wrappers" counted phantom references. The original file as shipped has the identical structure, so this is not a pipeline artifact.
4. veraPDF rule 7.1-3 (3004 untagged-content checks) corroborates: the displayed content is entirely untagged.

Consequences:
- The keep-and-patch path approved as Decision 1 is not executable: tagging unmarked page content requires content-stream BDC insertion, outside this toolchain's proven capabilities. The retag question is re-opened and presented to the reviewer with a revised recommendation (engine retag from scratch, or Acrobat rebuild). No engine run has been made.
- The approved alt drafts, Figure 2 artifact classification, heading values, and reading order were NOT written in-PDF (their targets are phantom or nonexistent); all approved values are preserved in acrobat-handoff.md.
- The Tier 1 metadata set applied earlier remains valid and is unaffected. state-toolonly.pdf remains the current best state; no "final approved PDF" is issued because no approved semantic change can be safely applied to the facade tree.
- Full decision record: decisions.md. Provenance: verify_tagged_content.py, dump_element_texts.py, deep_profile.py.

## TAG-REVIEW MANIFEST (engine retag phase; appended after reviewer approval of Decision 6)

Run: fresh copy from the original (`working-retag.pdf`) -> opendataloader-pdf 2.4.4 (pinned JDK 21) -> `engine-out/working-retag_tagged.pdf` -> Tier 1 metadata + approved heading retags -> `final-approved.pdf` (deliverable, sha256 4d1efcccf1c753a326c2be608f17b1a9460093369b2e38ffb40e6e7630f511d0).

Verified tagging (condition 2 compliance - nothing approved on unverified tree claims):
- Page content stream now carries 117 BDCs (was 0); all visible content is tagged or artifacted; veraPDF 7.1-3 = 0 failures (was 3004).
- Content preservation: 538 words before/after, identical word lists. qpdf clean (same cosmetic pre-existing warning).
- Tree: /Document >/Table >/TR >/TH (title cell: 2 P) + /TR >/TD (103 P + 1 H1 + 6 H2 after retags).

Engine findings caught by review (all routed per condition 5):
| Finding | Disposition |
|---|---|
| Poster body wrapped in a layout /Table with /TH misuse | Acrobat handoff H1 |
| 67 single-letter /P elements from curved gear labels | Acrobat handoff H2 |
| No /Figure elements; all illustrations background-artifacted | Acrobat handoff H3 (alt drafts preserved, not applicable in-PDF) |
| Reading order diverges from approved sequence (labels after bodies; outlook early) | Acrobat handoff H4 (array reorder = structural) |
| Headings inconsistent with approved values (3 panel /H1, 3 panel /P, no title heading) | FIXED in-PDF: 7 verified /S retags (title H1 + 6 panel H2), changelog-heading-retags.json |
| PRIMEVIEW furniture line tagged as /P | Acrobat handoff H5 |

Applied in-PDF (retag phase): Tier 1 (/Lang en-GB, DisplayDocTitle, /Tabs S; header restored to 1.4) + 7 heading retags. NOT applied: pdfuaid (policy), alt drafts (no target), reorders/restructures (handoff).

Final verification: veraPDF PDF/UA-1 - 104 rules passed / 2 failed; 23,440 checks passed / 43 failed. Remaining: 7.21.7-1 (42 ToUnicode checks; reviewer-accepted caveat) and 5-1 (pdfuaid; declined until conformance per standing policy). Original baseline: 7 failed rules / 3,274 failed checks.

## Proposals Awaiting Approval (Tier 2)

| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Retagging decision (two paths, recommendation below) | deep structure walk + veraPDF + text-layer audit | 1 |
| 2a | Alt text for Figure 1: "Nature Reviews Disease Primers logo" (AI draft - human review required) - or artifact treatment if you consider the logo decorative | direct visual inspection of crop-fig1.png | 1 |
| 2b | Alt text for Figure 3: "Head silhouette with four interlocking gears labelled Psychotherapy, Psychoeducation, Neuromodulation, and Pharmacological therapy, illustrating OCD management options" (AI draft - human review required) | direct visual inspection of crop-fig3.png | 1 |
| 2c | Alt text for Figure 4: "Split silhouette contrasting common obsessions (concerns about dirt and germs, thoughts about harm, forbidden thoughts, symmetry, hoarding) with common compulsions (washing or cleaning, checking, mental rituals or praying, ordering or counting, hoarding behaviours)" (AI draft - human review required) | direct visual inspection of crop-fig4.png | 1 |
| 3 | Heading proposals: poster title "Obsessive–compulsive disorder" as H1; panel labels EPIDEMIOLOGY, MECHANISMS, MANAGEMENT, QUALITY OF LIFE, DIAGNOSIS, OUTLOOK as H2s | typography/visual hierarchy on rendered page; no heading tags exist | 1 |
| 4 | Reading-order proposal (Markdown list below) | extracted text order cross-checked against layout positions | 1 |

### Proposal 1 detail: retag from scratch, or keep and patch the existing tree?

**Recommendation: do NOT retag from scratch; keep and patch the existing tree.**

Reasons:
1. The existing tree is real and well-formed: custom Springer roles resolve through /RoleMap to standard /P, /Sect, /Art; every wrapper carries content; the 4 figures are the only bare structure elements. A retag would discard this for no structural gain.
2. The tagging engine builds tags from extracted text. The three ToUnicode-less fonts would feed garbled strings ("RGTHQTO", "HWTVJGT") into the new tag tree verbatim - a compliant-shaped tree that misrepresents the document, exactly the failure mode the skill's tooling reference warns against.
3. Retagging would not fix the ToUnicode problem itself (rule 7.21.7-1 would still fail); it would only re-shuffle which rule fails.
4. The single dominant failure (3004 untagged-content checks, rule 7.1-3) is decorative/background art that needs /Artifact marking inside content streams. A retag would address it, but so would targeted artifact marking in Acrobat - with human judgment about what is decorative on a poster, which is the safer instrument for this file.

If you prefer retagging anyway (engine is present and verified working under the pinned JDK), I will run it on a fresh working copy, re-analyze, and bring back a full tag-review manifest. That path trades the Springer tree for engine-generated structure and inherits the garbled-text risk.

### Proposal 4 detail: proposed reading order (page 1)

1. Poster title "Obsessive–compulsive disorder" and DOI line(s) (top band)
2. Definition callout: "Obsessive–compulsive disorder (OCD) is characterized by..."
3. EPIDEMIOLOGY panel
4. MECHANISMS panel
5. MANAGEMENT panel (gears illustration + callouts: exposure and response prevention; selective serotonin reuptake inhibitors)
6. QUALITY OF LIFE panel
7. DIAGNOSIS panel
8. Outlook panel text (three columns, left to right)
9. Figure: obsessions/compulsions split silhouette (bottom right)
10. Footer: "For the Primer, visit doi:10.1038/s41572-019-0112-3", article citation ID, copyright, "Written by Louise Adams; designed by Laura Marshall"

Note: extracted content-stream order already interleaves panels (definition text appears before the title in extraction order), so the visual order above is a Tier 2 proposal for you to confirm or edit.

## Open Questions (Tier 3)

| # | Question | Why it cannot be automated |
|---|---|---|
| 1 | Set the PDF/UA-1 identification schema (pdfuaid) now? | The file does not yet conform; writing the ID would embed a conformance claim the file cannot back. I recommend setting it only after conformance passes. Say the word if you want it now anyway. |
| 2 | Is Figure 2 (near-full-page graphic layer) decorative background or meaningful content? | Decorative-vs-meaningful on a poster is a human judgment; it determines artifact treatment vs. alt text. |
| 3 | Is the Nature Reviews logo (Figure 1) meaningful (alt text) or decorative (artifact)? | Same judgment call; brand identification is commonly treated as meaningful, but that is your call. |
| 4 | Do you have the source document (Springer/Nature, likely InDesign/Illustrator)? | Regenerating from source with proper tagging would fix ToUnicode, artifacts, and headings at the root. Mentioned once per skill rules; analysis continues regardless. |

## Findings Not Fixable by This Skill

| # | Finding | Recommended path |
|---|---|---|
| 1 | Missing /ToUnicode CMaps on TT1/TT2/TT3 (veraPDF 7.21.7-1, 42 checks; ~1-2% of extracted chars garbled) | Font-level fix in source document or Acrobat; writing CID ToUnicode maps for subset fonts cannot be grounded mechanically |
| 2 | 3004 untagged-content failures (7.1-3): decorative/background content not marked as Artifact | Acrobat artifact marking (with your decorative/meaningful calls) or, if approved, the engine retag path |
| 3 | No heading tags (Proposal 3) | Structural tag additions: Acrobat or engine retag; pypdf/pikepdf structural tag editing is not demonstrated/supported per the tooling reference |
| 4 | Figure /Alt additions (Proposal 2) | Possible via a small, verified pikepdf edit to the existing /Figure dictionaries (dictionary-level, not marked-content surgery) IF you approve; otherwise Acrobat. I will verify with veraPDF after any edit |

## Standards Mapping

| Finding | WCAG 2.1/2.2 AA | PDF/UA-1 | Matterhorn |
|---|---|---|---|
| Missing /Lang | 3.1.1 | 7.2-34, 7.2-33 | 01 |
| Missing DisplayDocTitle | 2.4.2 (supporting) | 7.1-10 | 01 |
| Missing PDF/UA ID | - | 5-1 | 01 |
| Untagged decorative content | 1.3.1, 4.1.2 (supporting) | 7.1-3 | 05-09 |
| Missing ToUnicode | 1.3.1, 4.1.2 | 7.21.7-1 | 13 |
| Figure tags without /Alt | 1.1.1 | 7.3-1 | 14-16 |
| No headings | 1.3.1, 2.4.6 | 7.2.2 (struct) | 10-12 |
| Title | 2.4.2 - PASS (title present, matches document) | - | 01 |

## Handoff

- Human review still required for: alt-text drafts (2a-2c), Figure 2 decorative/meaningful call, retag decision (Proposal 1), heading proposals, reading-order confirmation, pdfuaid timing.
- Screen-reader spot checks: VoiceOver (macOS) or NVDA (Windows) on the final file; never certify from Preview.app.
- Live sources to re-verify before any compliance claim: see skill references/sources.md.
