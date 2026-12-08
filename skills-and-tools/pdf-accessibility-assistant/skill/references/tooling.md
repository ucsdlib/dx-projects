# Tooling Reference

## Capability Baseline (verified 2026-12-08)

Verified on a reference-quality tagged PDF/UA file (Matterhorn Protocol 1.1):

1. pypdf reads the full structure tree: `/StructTreeRoot`, `/K` recursion, `/RoleMap` resolution, `/Alt`, `/ActualText`, `/Pg`, per-element tag types.
2. pypdf writes document metadata and catalog `/Lang`, and the structure tree survives the write.
3. In-place structural tag editing (insert/reorder marked content) is NOT yet demonstrated; treat structural writes as unproven and route them to Tier 2/3 or the Acrobat handoff until the evaluation pass proves otherwise.

Python note: pypdf requires `NameObject`/`TextStringObject` wrappers for direct catalog writes; `add_metadata` accepts plain string keys.

## pypdf Recipes

Two deterministic scripts ship with the skill and should be preferred over ad-hoc rewrites (both tested on a reference-quality tagged PDF/UA specimen):

1. `scripts/inspect_structure.py <file.pdf> [out.json]` - read-only JSON profile: metadata, tagged status, `structure_meaningful` (the tagged-claim rule predicate), tag-type counts, per-page text presence.
2. `scripts/apply_tier1.py <original.pdf> <output.pdf> [--title T] [--lang L] [--marked]` - applies Tier 1 fixes to a working copy with old/new change log and output verification; refuses `--marked` (exit 2) when the tree lacks meaningful structure, with the plain-language reason to relay to the user.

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

## Dependency Policy

- Python libraries (pypdf, later pikepdf if needed) are declared dependencies, not vendored code. If missing, offer to install with the user's consent (`pip install pypdf`), then verify the import.
- External binaries (verapdf, ocrmypdf, tesseract, qpdf) are never packaged in the skill. Detect, use when present, report "not run" when absent.
- Never install or modify software silently. Any installation requires explicit user consent first.
- Vendoring upstream code is reserved for small permissive utilities and requires THIRD-PARTY-NOTICES.md plus a verbatim license file (see licensing rules below).

## Licensing Rules (short form; full version in research-library section 14)

- Prefer invoking external CLIs as separate processes over vendoring code.
- Permitted library imports: pypdf (BSD-3), pikepdf (MPL-2.0), pdfcpu (Apache-2.0).
- Never vendor GPL/AGPL code into the skill. veraPDF is consumed under its MPL-2.0 grant via CLI.
- Any vendored component requires an entry in the skill's `THIRD-PARTY-NOTICES.md` and a verbatim upstream license file in `licenses/`.
- Pinned provenance lives in `research/repos/repos-inventory.md`; update it when pins change.
