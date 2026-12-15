# Tooling Reference

## Capability Baseline (verified 2026-12-08)

Verified on a reference-quality tagged PDF/UA file (Matterhorn Protocol 1.1):

1. pypdf reads the full structure tree: `/StructTreeRoot`, `/K` recursion, `/RoleMap` resolution, `/Alt`, `/ActualText`, `/Pg`, per-element tag types.
2. pypdf writes document metadata and catalog `/Lang`, and the structure tree survives the write.
3. In-place structural tag editing with pypdf/pikepdf alone is NOT demonstrated; do not hand-edit marked content. Structural tagging goes through the external tagging engine below (validated 2026-12-09, see `research/probe-opendataloader-2026-12-09.md`) or the Acrobat handoff.

Python note: pypdf requires `NameObject`/`TextStringObject` wrappers for direct catalog writes; `add_metadata` accepts plain string keys.

## pypdf Recipes

Two deterministic scripts ship with the skill and should be preferred over ad-hoc rewrites (both tested on a reference-quality tagged PDF/UA specimen):

1. `scripts/inspect_structure.py <file.pdf> [out.json]` - read-only JSON profile: metadata, tagged status, `structure_meaningful` (the tagged-claim rule predicate), tag-type counts, per-page text presence.
2. `scripts/apply_tier1.py <original.pdf> <output.pdf> [--title T] [--lang L] [--marked]` - applies Tier 1 fixes to a working copy with old/new change log and output verification. It applies display-title, annotation-page tab order, and PDF/UA-1 XMP identification by default; use the corresponding `--no-*` flags only for a narrowly scoped diagnostic. It refuses `--marked` (exit 2) when the tree lacks meaningful structure, with the plain-language reason to relay to the user.
3. `scripts/figure_inventory.py <file.pdf> <out.json> [--layout-json layout.json]` - read-only figure inventory: `/Figure` nodes, pages, existing `/Alt`, parent paths, marked-content references, image placement rectangles (pikepdf when present), and optional opendataloader image/caption geometry. Use before drafting alternatives for fragmented figure sets.
4. `scripts/batch_intake.py` - governed batch intake, validation, checksums, tool preflight, and item classification. Read-only for sources.
5. `scripts/apply_batch_writes.py` - policy-checked Class B string writes for figure alternative text, figure replacement text, and annotation contents. It verifies reachable marked content, page text, page count, and structure-tree presence before replacing its output.
6. `scripts/batch_process.py` - one-item processor for a batch manifest: applies Tier 1 once, reuses figure inventory, applies policy-checked Class B writes, verifies, and checkpoints.
7. `scripts/batch_tagging.py` - runs default and off reading-order variants, compares ordered JSON text blocks, selects a tagged candidate for clear evidence, and holds ambiguous layouts.
8. `scripts/batch_report.py` - aggregates item results into review queues, batch summaries, and best-effort accessibility status notes.

Task-specific inspection beyond these two scripts stays ad-hoc per run (keep scripts in the run directory as provenance).

### Structure-tree walk

```python
from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject

def walk(node, depth=0, stats=None, maxdepth=6):
    if stats is None: stats = {}
    if depth > maxdepth: return stats
    items = [node[i] for i in range(len(node))] if isinstance(node, ArrayObject) else [node]
    for it in items:
        try: ko = it.get_object()
        except Exception: continue
        if not isinstance(ko, DictionaryObject): continue
        stats[str(ko.get('/S', '/?'))] = stats.get(str(ko.get('/S', '/?')), 0) + 1
        if '/K' in ko:
            walk(ko['/K'].get_object(), depth + 1, stats, maxdepth)
    return stats

r = PdfReader(path)
st = r.trailer['/Root']['/StructTreeRoot'].get_object()
stats = walk(st['/K'].get_object())
```

### Tier 1 metadata write

```python
from pypdf import PdfReader, PdfWriter
from pypdf.generic import NameObject, TextStringObject

w = PdfWriter(clone_from=working_copy)
w.add_metadata({'/Title': confirmed_title})
w._root_object[NameObject('/Lang')] = TextStringObject(confirmed_lang)
with open(output_path, 'wb') as f:
    w.write(f)
```

Always write to the working copy; never the original.

## External CLI Tools

Check availability with `command -v <tool>` at the start of a run. Each missing tool means its checks are "not run," reported in the manifest with the install link below.

| Tool | Purpose | Install |
|---|---|---|
| verapdf | PDF/UA + PDF/A conformance validation (JSON output) | https://verapdf.org (downloads may require the browser; site occasionally offline) |
| ocrmypdf | OCR text layer for scanned PDFs | https://ocrmypdf.readthedocs.io |
| tesseract | OCR engine used by ocrmypdf | https://github.com/tesseract-ocr/tesseract |
| qpdf | Structural inspection/repair | https://qpdf.sourceforge.io |

veraPDF usage: `verapdf --flavour ua1 <file> --format json`. Treat conformance output as findings input to the manifest, not as a certification.

## Structure Tagging Engine (opendataloader)

External engine that writes a full structure tree into an untagged PDF (Apache-2.0, JVM-based, separate process). Probe result 2026-12-09: auto-tag + the skill's Tier 1 writes reached veraPDF PDF/UA-1 compliance on six of seven corpus specimens; content (pages, extracted words) preserved byte-for-byte in meaning.

- Check availability: `command -v opendataloader-pdf` (and `java -version` - the engine needs a JVM runtime).
- Usage: `opendataloader-pdf -o <dir> -f tagged-pdf <working-copy.pdf>`. Pin: opendataloader-pdf 2.4.4 (pip package; provenance in `research/repos/repos-inventory.md`).
- Run it ONLY on a working copy, and only when the document has a usable text layer. In the full cycle it is a default step (announced in advance, stoppable, never silent) rather than a permission gate. Never tag an image-only PDF - OCR first, tag the OCR output.

### Run sequence (F9, added 2026-12-10)

1. **Pre-brief the user** that the engine emits placeholder values for figures ("image 1") and links ("Annotation"), and that tag review will replace them with approved, grounded drafts. Placeholders are expected engine output, not discoveries.
2. **Tag twice, decide once, before any metadata write:** run the engine with the default reading order and with `--reading-order off`, then compare both tagged outputs against the rendered pages and visible article flow. Record the comparison (which order matched, evidence) and pick the base; if the variants are equivalent, keep the default. Rationale and evidence (2026-12-10, two specimens): the default order interleaved two-column layouts (239302742) while `off` matched the printed flow; on a single-column article (Shah Z 120726) the variants tied - see `research/probe-reading-order-variants-2026-12-10.md`. The comparison costs about a second per run; always run it.
3. **Apply Tier 1 once** to the chosen base (title/lang where missing, DisplayDocTitle, pdfuaid, /Tabs S per `scripts/apply_tier1.py`), then re-run veraPDF.
4. **Characterize engine behaviors during tag review** so user decisions are anticipated, not post-hoc: header/footer artifact marking, heading promotion of publication/section labels, letter-fragment paragraphs, figure classification (Figure vs. artifact).
5. **Tag-review manifest** to the user: heading placements, list/figure/link tagging, artifact treatment, placeholder replacements. Placeholder `/Alt` values MUST be replaced with approved grounded drafts before delivery (Class B writes per the tiering reference).
6. **Final verification includes rendered evidence:** before/after page renders (Ghostscript) so reading-order and visual claims rest on rendered comparison, not structure alone, alongside the standard text comparison and conformance re-run.

- After tagging, RE-ANALYZE the tagged file and present a tag-review manifest: heading placements, list/figure/link tagging, artifact treatment of headers/footers, and placeholder alt text. Auto-generated `/Alt` values (e.g., "image 1") are placeholders that MUST be replaced with approved, grounded drafts before delivery.
- Follow the run sequence above for the Tier 1 metadata writes (title/lang where missing, DisplayDocTitle, pdfuaid, /Tabs S) exactly as in the probe, then re-run veraPDF.
- If the engine is missing, report the tagging path as "not run" and continue with analysis + Acrobat handoff. Offer the setup in plain language via the missing-tools template (response-templates reference) and the dependency-install flow (installing-dependencies reference). Never install silently.
- Do not tag documents whose text layer fails the OCR quality threshold; a compliant file built on garbled text misrepresents the document (see B9).

## Dependency Policy

- Python libraries (pypdf, later pikepdf if needed) are declared dependencies, not vendored code. If missing, offer to install with the user's consent (`pip install pypdf`), then verify the import.
- External binaries (verapdf, ocrmypdf, tesseract, qpdf, opendataloader-pdf + JVM) are never packaged in the skill. Detect, use when present, report "not run" when absent.
- Never install or modify software silently. Any installation requires explicit user consent first.
- Vendoring upstream code is reserved for small permissive utilities and requires THIRD-PARTY-NOTICES.md plus a verbatim license file (see licensing rules below).

## Licensing Rules (short form; full version in research-library section 14)

- Prefer invoking external CLIs as separate processes over vendoring code.
- Permitted library imports: pypdf (BSD-3), pikepdf (MPL-2.0), pdfcpu (Apache-2.0).
- Never vendor GPL/AGPL code into the skill. veraPDF is consumed under its MPL-2.0 grant via CLI.
- Any vendored component requires an entry in the skill's `THIRD-PARTY-NOTICES.md` and a verbatim upstream license file in `licenses/`.
- Pinned provenance lives in `research/repos/repos-inventory.md`; update it when pins change.
