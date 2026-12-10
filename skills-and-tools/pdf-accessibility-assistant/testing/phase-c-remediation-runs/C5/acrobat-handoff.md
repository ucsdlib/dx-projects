# Acrobat Handoff Package - Run C5 (239269195.pdf) - UPDATED after engine retag

**Current best state: `final-approved.pdf`** (retagged by opendataloader 2.4.4 + Tier 1 metadata + approved heading retags). veraPDF PDF/UA-1: 104/106 rules pass; 43 failed checks remain (42 font ToUnicode + 1 pdfuaid, both policy-gated). Original never modified. The ORIGINAL handoff below is superseded by this section; the original values remain approved and are restated where still needed.

Context for the operator: the shipped tree was a facade; it has been replaced by a real, engine-generated tree tagging the actual page content (117 BDCs). What remains needs Acrobat's structural tools or source regeneration.

## Remaining Acrobat items (all verified against the retagged tree)

### H1 - Layout table restructure
The engine wrapped the poster body in a single /Table: /TR >/TH (title cell) and /TR >/TD (all 103 body Ps). This is a layout table with a misused /TH. Restructure to sections (Div/Part per panel) or standard content flow; demote the /TH to /P or /TD.

### H2 - Merge single-letter /P elements
The curved gear-label text (Psychotherapy, Psychoeducation, Neuromodulation, Pharmacological therapy) was tagged as 67 one-letter /P elements - screen readers will spell them out letter by letter. Merge each word into a single /Span (or /P) per label.

### H3 - Create /Figure elements with approved alt drafts (AI draft - human review required)
The engine artifacted all illustrations as background graphics; there are no /Figure elements in the tree, so the three approved alt drafts could not be applied in-PDF (verification per reviewer condition 3 did not support them). Create /Figure tags around the three illustrations and set:
1. Nature Reviews Disease Primers logo (top right): "Nature Reviews Disease Primers logo"
2. Management gears illustration (center): "Head silhouette with four interlocking gears labelled Psychotherapy, Psychoeducation, Neuromodulation, and Pharmacological therapy, illustrating OCD management options"
3. Obsessions/compulsions figure (bottom right): "Split silhouette contrasting common obsessions (concerns about dirt and germs, thoughts about harm, forbidden thoughts, symmetry, hoarding) with common compulsions (washing or cleaning, checking, mental rituals or praying, ordering or counting, hoarding behaviours)"
Note: the obsessions/compulsions LABEL TEXT is already tagged as Ps (good); only the graphics need figure tags.

### H4 - Reading order
The engine's tree order diverges from the approved sequence: panel labels come after their panel bodies; the outlook columns appear before quality of life and management; the top-band "For the Primer" DOI line sits at the tree's end. Reorder to the approved sequence:
1. Poster title "Obsessive-compulsive disorder" and top-band DOI line(s)
2. Definition callout
3. EPIDEMIOLOGY panel
4. MECHANISMS panel
5. MANAGEMENT panel (gears illustration + callouts)
6. QUALITY OF LIFE panel
7. DIAGNOSIS panel
8. Outlook panel text (three columns, left to right)
9. Obsessions/compulsions figure
10. Footer (Primer DOI line, article citation ID, copyright, credits)

### H5 - PRIMEVIEW brand line
The "PRIMEVIEW" text in the title band is layout furniture; per the standing furniture policy, classify it as artifact (or confirm as content).

### H6 - Font /ToUnicode repair (blocks full conformance)
veraPDF 7.21.7-1: 42 checks fail - three CID fonts (DiverdaSansCom subsets, Identity-H) have no ToUnicode maps; ~1% of words extract as shifted garbage ("RGTHQTO" = "perform", "HWTVJGT" = "further", "QH" = "of", "NKHG" = "life"). Fix via source regeneration or Acrobat font-map repair. The reviewer accepted the garble caveat for this document; this remains the last accessibility barrier.

### H7 - PDF/UA identification (FINAL step)
Reviewer policy (B5, reaffirmed C5 Decision 4): write pdfuaid ONLY after the file passes the checks run. Once H6 is fixed, every other rule passes; pdfuaid is then the last write before the final clean veraPDF run.

## Verification checklist for the rebuild

1. veraPDF `--flavour ua1`: expect only 5-1 to remain until H7; it clears after pdfuaid.
2. VoiceOver/NVDA spot check against the H4 order (never certify from Preview.app).
3. Confirm the three H3 alt drafts still read accurately against the real tagged figures.
4. Confirm artifact boundaries exclude meaningful content (engine artifacted all graphics; H3 reverses that for the three meaningful illustrations).
5. Content typo observed in the artwork (not accessibility-blocking; flag to the content owner): the gear label reads "Neuromodulaltion". Also note the top-band DOI line reads "doi:10.1038/s41572-019-0102-3" in the file (extraction-identical before and after retagging, i.e. faithful to the shipped file); verify against the campaign's intended link.

---

# ORIGINAL HANDOFF (pre-retag; retained for audit - superseded by the sections above)

## Approved values (reviewer-approved 2026-12-09, scripted policy)

### 1. Figure alt text (Decision 2) - each is an AI draft, human review required

| Figure (visual identity) | Location on poster | Approved draft |
|---|---|---|
| Nature Reviews Disease Primers logo | top right | "Nature Reviews Disease Primers logo" |
| Management gears illustration | center | "Head silhouette with four interlocking gears labelled Psychotherapy, Psychoeducation, Neuromodulation, and Pharmacological therapy, illustrating OCD management options" |
| Obsessions/compulsions figure | bottom right | "Split silhouette contrasting common obsessions (concerns about dirt and germs, thoughts about harm, forbidden thoughts, symmetry, hoarding) with common compulsions (washing or cleaning, checking, mental rituals or praying, ordering or counting, hoarding behaviours)" |

Grounding: direct visual inspection of the rendered page regions (crop-fig1/3/4.png in this folder). The reviewer approved these exact values.

### 2. Decorative/artifact classifications (Decision 3 + reviewer policy)

| Item | Classification |
|---|---|
| Near-full-page background/layout graphic layer (former "Figure 2") | ARTIFACT - decorative poster background/layout layer (approved) |
| All other background art, dotted textures, colored panels without text | ARTIFACT (same class; operator judgment within the approved decorative-background category) |

### 3. Headings (Decision 5) - apply to the visible text in the rebuilt tree

| Level | Text |
|---|---|
| H1 | Obsessive–compulsive disorder (poster title) |
| H2 | EPIDEMIOLOGY |
| H2 | MECHANISMS |
| H2 | MANAGEMENT |
| H2 | QUALITY OF LIFE |
| H2 | DIAGNOSIS |
| H2 | OUTLOOK |

### 4. Reading order (Decision 5) - approved as presented

1. Poster title "Obsessive–compulsive disorder" and top-band DOI line(s)
2. Definition callout: "Obsessive–compulsive disorder (OCD) is characterized by..."
3. EPIDEMIOLOGY panel
4. MECHANISMS panel
5. MANAGEMENT panel (gears illustration + callouts: exposure and response prevention; selective serotonin reuptake inhibitors)
6. QUALITY OF LIFE panel
7. DIAGNOSIS panel
8. Outlook panel text (three columns, left to right)
9. Obsessions/compulsions split-silhouette figure (bottom right)
10. Footer: "For the Primer, visit doi:10.1038/s41572-019-0112-3", article citation ID, copyright line, "Written by Louise Adams; designed by Laura Marshall"

### 5. Font / ToUnicode repair (not fixable by this toolchain)

Three embedded CID fonts have no /ToUnicode map (veraPDF 7.21.7-1, 42 checks; ~1% of words extract as shifted garbage: "RGTHQTO" = "perform", "HWTVJGT" = "further", "QH" = "of", "NKHG" = "life"). Fix by rebuilding with correct ToUnicode from the source document, or repair the font maps in Acrobat. Until fixed, those runs will remain garbled in any tag tree built from extracted text.

### 6. PDF/UA identification (Decision 4 - declined for now)

Do NOT write the pdfuaid identification schema until the document actually passes the checks (standing B5 precedent). Revisit as the final step after the rebuild passes veraPDF PDF/UA-1.

## Verification checklist for the rebuild

1. veraPDF `--flavour ua1`: expect 7.1-3 (artifacts), 7.3-1 (figure alt), 7.21.7-1 (fonts) to clear; 5-1 clears only after the pdfuaid step in item 6.
2. Reading-order spot check with VoiceOver or NVDA against the approved order in item 4 (never certify from Preview.app).
3. Confirm the three alt drafts (item 1) still read accurately against the real tagged figures; refine if the operator sees detail the drafts missed.
4. Confirm artifact boundaries (item 2) exclude any meaningful content.
5. Content typo observed during visual inspection (not accessibility-blocking, flag to the content owner): the gear label reads "Neuromodulaltion" in the artwork.
