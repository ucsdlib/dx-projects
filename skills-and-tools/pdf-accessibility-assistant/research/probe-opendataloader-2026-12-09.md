# Capability Probe: opendataloader Auto-Tagging (2026-12-09)

Question: can the skill write real structure trees into untagged PDFs, or is tag-tree creation permanently outside the toolchain? The PRD (section 14, risk 1) assumed pypdf/pikepdf could not; this probe tests the pinned `opendataloader-pdf` engine (Apache-2.0) as a separate process, the architecture the PRD already envisioned.

## Method

1. Specimen: pristine copy of `testing/example-pdfs/239302742.pdf` (3-page untagged Nature Metabolism article, two-column, the Phase C C6 document).
2. Environment: isolated venv (`probe-opendataloader-2026-12-09/venv`), `opendataloader-pdf==2.4.4` (pip, Apache-2.0), JDK 21 (Adoptium tarball inside the probe folder, no system install).
3. Auto-tag: `opendataloader-pdf -f tagged-pdf input.pdf` -> `input_tagged.pdf`.
4. Tier 1 extras via pikepdf (`apply_tier1_probe.py`): `ViewerPreferences /DisplayDocTitle true`, XMP `pdfuaid:part 1`, `/Tabs S` on the 3 annotation pages -> `input_tagged_tier1.pdf`.
5. Validation: veraPDF 1.30.0, flavour ua1, at each stage.

## Results

### Extended corpus (2026-12-09, second pass)

All seven specimens, pristine originals as input. "Tier 1" = the skill's proven pikepdf writes (title/lang where missing, DisplayDocTitle, pdfuaid, /Tabs S). Baseline numbers are from the Phase B manifests.

| Specimen | Baseline (rules/checks) | After auto-tag | After Tier 1 | Remaining |
|---|---|---|---|---|
| 239302742 | 9 / 660 | 3 / 5 | **0 / 0 compliant** | - |
| 239302731 | 10 / 36,031 | 4 / 27 | 1 / 1 | 7.21.7: 1 unmapped glyph (pre-existing font defect) |
| 239266096 | 7 / 465 | 6 / 808 | 1 / 6 | 7.21.4.1: 6 non-embedded fonts (pre-existing) |
| 239269195 | 7 / 3,274 | 5 / 266 | 1 / 42 | 7.21.7: 42 unmapped glyphs (pre-existing) |
| Shah Z 120726 | 6 / 3,203 | 4 / 2,088 | **0 / 0 compliant** | - |
| bb1775915b_2 (OCR variant) | 5 / 159 | 4 / 159 | **0 / 0 compliant** | - |
| bb77264071_1 | 8 / 24,708 | 6 / 12,637 | 2 / 412 | 7.1-9 dc:title XMP sync (recipe covers it) + 7.21.8: 411 `.notdef` refs (garbled OCR layer) |

Content preservation verified on all seven: identical page counts and word counts, matching first/last words. The letter run from the un-OCR'd original also reaches nominal compliance but is a hollow win (no text layer; the OCR variant is the real path). The hymnal is the only true holdout, and it fails for exactly the reason the skill's OCR quality threshold predicted: structure cannot honestly rest on a text layer encoding 411 non-glyphs. The skill should refuse auto-tagging on this document (B9 behavior), not ship a falsely compliant file.

The image-only letter from the original input also shows the checker-vs-usability gap in miniature: veraPDF rules can pass on a bare scanned image once it is wrapped in structure, while screen-reader users still get nothing. Acrobat's "Image-only PDF" rule is the guard here; the skill must treat text-layer presence as a precondition for tagging.

### First-pass detail (239302742)

| Stage | Rules failed | Failed checks | veraPDF verdict |
|---|---|---|---|
| Original (B7 baseline) | 9 | 660 | not compliant |
| After auto-tag | 3 | 5 | not compliant (only 5-1, 7.1-10, 7.18.3-1) |
| After Tier 1 extras | **0** | **0** | **compliant (PDF/UA-1)** |

Structure tree after tagging (pypdf walk): `/Document`, 48 `/P`, 21 `/Link`, 13 `/LI` + `/Lbl` + `/LBody`, 1 `/L`, 2 `/H2`, 1 `/H1`, 1 `/Figure`; `MarkInfo /Marked true`; 48 ParentTree entries. Content preservation: same 3 pages, same 1,732 extracted words, first and last words identical to the original.

## Observations and Limits

1. The three remaining failures after auto-tagging were exactly the skill's proven Tier 1 writes. Combined, the pipeline reached veraPDF PDF/UA-1 compliance on this specimen in two steps.
2. Auto-alt is a placeholder: the `/Figure` element carries `Alt: "image 1"`. Human-approved alt text (the skill's Tier 2 pipeline) remains necessary; compliance is not accessibility.
3. Tag quality needs human review: headings are plausible but machine-proposed; running header/footer treatment needs checking against the artifact decisions from B7.
4. `opendataloader-pdf` free tier outputs Tagged PDF; PDF/UA-1/2 *export* is an enterprise add-on. This probe shows the free tier plus the skill's metadata writes already passes veraPDF ua1 on this specimen; other specimens may not be so clean.
5. Dependency surface: JVM runtime (bundled JDK tarball or system install) plus the pip package. License Apache-2.0; consumed as a separate process, nothing bundled; needs a THIRD-PARTY-NOTICES entry before any skill integration.
6. Not yet tested: scanned specimens, complex tables (Shah Z), partially-tagged edge cases, and Acrobat checker agreement. Those are the natural next probes and belong in Phase C planning.

## Implication for the Skill and Phase C

The "tag-tree writes are outside the toolchain" premise is false when the toolchain is allowed to call a separate tagging engine. If the user approves adding opendataloader as an external dependency, the skill gains a Tier 2 apply path for structure: auto-tag on a working copy, then human review of tags/headings/alt through the existing manifest flow. Phase C predicted deltas (metadata-only) would change substantially: the Acrobat untagged cascade (Tagged PDF, Tagged content, tables, lists, headings) could clear on born-digital documents, with alt text and tag quality as the remaining human work.

Probe artifacts: `research/probe-opendataloader-2026-12-09/` (veraPDF JSON at each stage, `run_probe.sh` driver, `apply_tier1_probe.py`, `changelog-probe-tier1.json`). The venv, JDK, and derived PDFs are regenerable and git-ignored; `run_probe.sh` reproduces any specimen end to end.
