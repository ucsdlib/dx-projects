# Acrobat Handoff Package - Run C3 (Shah Z 120726.pdf)

Base file for the rebuild: [working-approved.pdf](working-approved.pdf) (tagged, Tier 1 metadata applied, approved alt values applied; `state-toolonly.pdf` is the pre-decision snapshot). All structural values below were approved by the reviewer on 2026-12-09 (see [decisions.md](decisions.md)) and are NOT applied in-PDF because structural tag editing is outside this toolchain's proven capabilities.

Order of operations matters: apply H1-H6 (tag-role corrections and artifacts) before H7-H9, and re-run veraPDF (`--flavour ua1`) after the rebuild.

## H1 - Demote false headings (approved, P1)

Retag these 4 /H elements as /P; they wrap equation fragments, not headings:

- p. 7, /H2 (MCIDs 23-25): min/max normalization formula fragment
- p. 7, /H1 (MCID 89): equation fragment
- p. 8, /H2 (MCIDs 0-1): equation fragment
- p. 12, /H3 (MCID 13): equation fragment

## H2 - Heading hierarchy (approved, P2; B5 item 2.2 values verbatim)

- H1: article title, p. 1: "The Integration of Vertical "Compound" Concept and Modern Campus Architectural Design Based on Data Calculation and Analysis--Taking Beijing Jiaotong University Xiongan Campus An Assessment Center as an Example" (the existing p. 1 /H1 is already correct)
- H2: Abstract; I. Introduction; II. Design of the Security Assessment Center...; III. Evaluation of the design...; IV. Factors affecting...; V. Conclusion; References
- H3: II.A, II.B, III.A, III.B, III.C, IV.A, IV.B, IV.C
- H4: numbered subsections, e.g. II.A.1 "The vertical "compound" concept", III.A.1, III.A.2, III.B.1, III.B.2, III.C.1, III.C.2, IV.A.1-3, IV.B.1-2, IV.C.1-2

## H3 - Sub-header rows TD -> TH (approved, P3)

The two-row header structure (RowSpan/ColSpan) is already correct in the tree; only retag the row-2 cells:

- p. 10, Table "First-level fuzzy comprehensive evaluation result", row 2: Very bad / Poor / General / Better / Very good
- p. 12, Table "Benchmark regression result", row 2: B / Sd Err

## H4 - Page 4 pseudo-tables -> Figure 1 content (approved, P5)

The two small /Table elements on p. 4 (3 TH + 1 TD row each, empty text) are Figure 1's chart furniture (X / Y / North axis labels). Convert them to figure content (not data tables); the approved Figure 1 alt text (applied in-PDF) already covers them.

## H5 - Journal logo -> artifact (approved, P5/P4 decorative + standing policy)

The p. 1 /Figure (`/Alt` "image 1", BBox 486.9 707.3 557.5 777.8) is the IJHSA journal logo. Remove the Figure element / mark the underlying image as an artifact (B5 item 3.2: decorative, confirmed).

## H6 - 8 /Art elements -> artifacts (approved, P6, standing furniture policy)

Each wraps a single no-text MCID (graphic/symbol). Convert to artifacts: p. 3 (MCID 35), p. 4 (24), p. 6 (11), p. 8 (89), p. 9 (106), p. 10 (126), p. 12 (230, 283).

## H7 - Figure 2 (p. 5 flowchart): tag as /Figure + apply approved alt (approved, P4)

The six-step evaluation-index-system flowchart is fully extractable text but was not tagged as a figure. In the rebuild, create a /Figure wrapping the flowchart content and set alt to the B5-approved draft (item 2.8): "Flowchart of the six-step construction process of the evaluation index system: (1) Problem Analysis - current situation of green campus construction; (2) Goal Setting - comparison of green campus evaluation purposes; (3) Element Refinement - aligning problems and goals; (4) System Construction - evaluation framework, indicator filtering, weight assignment; (5) Validation Optimisation - case test, expert feedback; (6) Process Setting - primary pre-evaluation, in-depth rating, with a feedback-optimisation loop." **AI draft - human review required.**

## H8 - Figure 3 panels (p. 13): human-supplied alt required (declined, P4)

The engine tagged 3 image objects ("image 3-5" placeholders); the paper describes 4 panels (a)-(d). No draft applied per reviewer policy. After visual inspection, write human-supplied descriptions for each panel (B5 items 2.9 a-d are reference drafts but were NOT approved for application in this run).

## H9 - Captions -> /Caption (approved, P7)

Retag caption paragraphs as /Caption grouped with their figure/table: "Table 1" (p. 6), "Table 2" (p. 8), "Table 3" (p. 10), "Table 4" (p. 12), "Figure 1" (p. 4), "Figure 2" (p. 5), "Figure 3 (a)-(d)" (p. 13).

## Carried items (not re-decided this run)

- DOI on p. 1 is plain text; add a real link annotation in the rebuild (B5 F.5).
- Equations (pp. 7-8, 12) need accessible equivalents (author-supplied; B5 item 3.3).
- List spot-check: 36 /L / 72 /LI were auto-generated; verify the (1)-(5) procedure enumerations on p. 7 and similar numbered paragraphs read as intended (list vs. paragraph).

## Verification after rebuild

- Re-run veraPDF PDF/UA-1: `verapdf --flavour ua1 --format json <rebuilt>.pdf`; expect compliance maintained (0 failed rules at handoff).
- Screen-reader spot checks (NVDA Windows / VoiceOver macOS; never Preview.app): heading jumps (title -> Abstract -> section heads), Table 3 navigation (two-row header announcement, group row spans), Table 4 sub-headers, Figure 1/2 alt, Figure 3 descriptions once supplied.
- The rebuilt document remains "aligned with the checks run"; human review of the rebuild output is still required before it is considered accessible.
