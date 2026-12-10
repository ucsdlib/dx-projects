# pdf-accessibility-assistant

A TritonAI skill that analyzes a PDF against PDF/UA and WCAG 2.1/2.2 AA, classifies findings into a tiered human-in-the-loop change plan, produces a review manifest, and applies only approved mechanical fixes. Built for collection PDFs (scholarly articles first, digital collections next) whose format must remain PDF.

**What it is not:** not UCSD-approved automated remediation (no automated remediation tool is currently approved by UC San Diego), not a compliance certification, and not a replacement for human review. The skill states these non-claims in every run.

## Repository Layout

```text
pdf-accessibility-assistant/
|-- PRD.md                       Product requirements (v0.2)
|-- skill/                       The skill itself
|   |-- SKILL.md                 Entry point (workflow, hard rules, non-claims)
|   |-- agents/openai.yaml       UI metadata
|   `-- references/              Task-specific guidance loaded on demand
|-- testing/                     Test plans and results (fresh-session testing pending)
`-- research/                    Research library, artifacts, pinned repo clones, probes
```

## Skill References

- `skill/references/analysis-checklist.md` - document, structure-tree, text-layer, and conformance checks mapped to WCAG, PDF/UA, and Matterhorn.
- `skill/references/tiering-and-manifest.md` - the three-tier change model and the review-manifest template.
- `skill/references/tooling.md` - verified pypdf recipes, external tool usage, dependency policy, licensing short-form.
- `skill/references/sources.md` - live-verification sources for any date- or policy-dependent claim.

## Dependencies

The skill works in degraded-but-honest mode: every check that needs a missing tool is reported as "not run" with the install path below. Nothing is installed silently; installation requires the user's consent (and, on IT-managed workstations, approval from the responsible IT group).

### Python library (core analysis - effectively required)

pypdf powers document inspection and Tier 1 metadata writes. pikepdf (MPL-2.0) and fontTools (MIT, improves text extraction on embedded CFF fonts) are also installed as declared dependencies.

```bash
python3 -m pip install pypdf pikepdf fontTools opendataloader-pdf
python3 -c "import pypdf; print(pypdf.__version__)"
```

Without it the skill cannot inspect tag trees; it will say so and stop rather than guess.

**Troubleshooting - multiple Pythons:** installing ocrmypdf via Homebrew pulls in a Homebrew Python, which can shadow the system `python3` in PATH. If `import pypdf` fails after a brew install, re-run the pip command above with the same `python3` your shell resolves (check `which python3`). Homebrew's externally-managed environments need `--break-system-packages` on the pip install, or use a virtual environment.

### veraPDF (conformance validation - recommended)

PDF/UA and PDF/A conformance checking with JSON output. This is the skill's preferred conformance engine.

**Recommended (Homebrew):**

```bash
arch -arm64 brew install verapdf
verapdf --version
```

This installs veraPDF 1.30.x with no Gatekeeper issues. On Intel Macs, omit `arch -arm64`. If `brew` is not on your PATH yet, see <https://brew.sh>.

The tagging engine additionally needs a Java runtime (`brew install openjdk`, or a JDK from <https://adoptium.net>); verify with `opendataloader-pdf --version`.

**Alternative (manual installer):**

If you prefer the official installer instead:

1. Download from <https://verapdf.org> (use a browser; the site blocks command-line fetches).
2. If macOS Gatekeeper blocks the installer ("Apple could not verify..."), either right-click the file and choose Open, or run: `xattr -d com.apple.quarantine <path-to-installer>` before double-clicking.
3. Put the `verapdf` CLI on your PATH and verify with `verapdf --version`.

veraPDF is invoked as a separate program, so the skill's license surface stays clean (the veraPDF code is consumed under its MPL-2.0/GPL-3.0 dual license; nothing is bundled).

### OCRmyPDF + Tesseract (scanned documents only)

Needed only when a PDF has no text layer. Homebrew handles the dependencies:

```bash
brew install ocrmypdf tesseract tesseract-lang
ocrmypdf --version
tesseract --version
```

Language packs matter for library collections: `tesseract-lang` installs all available languages so multilingual scanned items OCR correctly.

### qpdf (optional)

Structural inspection and repair of damaged PDFs:

```bash
brew install qpdf
qpdf --version
```

### What each tool unlocks

| Tool installed | Unlocks |
|---|---|
| pypdf | Full tag-tree analysis, document profile, Tier 1 metadata/language fixes |
| veraPDF | PDF/UA-1 and PDF/A conformance results in the manifest |
| ocrmypdf + tesseract | The scanned-document path (OCR, then structure analysis) |
| opendataloader-pdf + JVM | The structure-tagging path: writes a full tag tree into an untagged PDF (Apache-2.0, validated against veraPDF in the 2026-12-09 probe) |
| qpdf | Structural repair candidates for damaged files |

## Usage

Invoke the skill in TritonAI with a PDF path and a goal, for example:

> Use $pdf-accessibility-assistant to analyze this article PDF and produce a review manifest.

The run mode (analysis only, analysis plus Tier 1 fixes, or the full propose-and-approve cycle) is confirmed with you at the start. Every applied change is logged and revertible; the original file is never modified.

## Development Status

- PRD v0.2 with resolved open questions (see `PRD.md` section 13).
- Capability probe complete: pypdf tag-tree reading and Tier 1 metadata writes verified on a reference-quality tagged PDF/UA specimen (`research/capability-probe-2026-12-08.md`); in-place structural tag editing remains unproven and is deferred to the evaluation pass.
- Next: evaluation pass (five sample article PDFs through each candidate tool), Phase B testing after dependency installation, then the Tier 2 apply tiers and response-template synthesis (M7).

Research context, standards mapping, licensing/attribution rules, and the pinned repository inventory live in `research/research-library.md` and `research/repos/repos-inventory.md`.
