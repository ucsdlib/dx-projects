# pdf-accessibility-assistant

A TritonAI skill that analyzes a PDF against PDF/UA and WCAG 2.1/2.2 AA, classifies findings into a tiered human-in-the-loop change plan, produces a review manifest, and applies only approved mechanical fixes. Built for collection PDFs (scholarly articles first, digital collections next) whose format must remain PDF.

**What it is not:** not UCSD-approved automated remediation (no automated remediation tool is currently approved by UC San Diego), not a compliance certification, and not a replacement for human review. The skill states these non-claims in every run.

## Repository Layout

```text
pdf-accessibility-assistant/
|-- PRD.md                       Product requirements (v0.3)
|-- skill/                       The skill itself
|   |-- SKILL.md                 Entry point (workflow, hard rules, non-claims)
|   |-- agents/openai.yaml       UI metadata
|   |-- scripts/                Deterministic helpers (inspect_structure.py, apply_tier1.py, figure_inventory.py)
|   |-- THIRD-PARTY-NOTICES.md  Attribution for consumed components
|   `-- references/              Task-specific guidance loaded on demand
|-- testing/                     Test plans and results: Phases A, B, and C executed; checker comparisons
`-- research/                    Research library, artifacts, pinned repo clones, probes
```

## Skill References

- `skill/references/analysis-checklist.md` - document, structure-tree, text-layer, and conformance checks mapped to WCAG, PDF/UA, and Matterhorn.
- `skill/references/figures.md` - generalized figure inventory, grouping, caption-first alt-text sufficiency, fragmented-tree fallback, and grouped review.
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

The tagging engine additionally needs a Java runtime (`brew install openjdk@21`, or a JDK from <https://adoptium.net>); verify the pair with `command -v opendataloader-pdf` and `java -version` (the CLI has no `--version` flag).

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

Asking to improve a PDF starts the full cycle automatically: analysis, automatic fixes, structure tagging, and proposed fixes for your approval. Asking to analyze or check produces findings only. Every applied change is logged and revertible; the original file is never modified.

To install or check the command-line dependencies, ask:

> Use $pdf-accessibility-assistant to check and install its dependencies.

## Development Status

- PRD v0.2 with resolved open questions (see `PRD.md` section 13).
- Capability probes complete: pypdf tag-tree reading and Tier 1 metadata writes verified on a reference-quality tagged PDF/UA specimen (`research/capability-probe-2026-12-08.md`); structure tagging via opendataloader verified on all seven corpus specimens (`research/probe-opendataloader-2026-12-09.md` - auto-tag plus Tier 1 writes reached veraPDF PDF/UA-1 compliance on six of seven).
- Phase A (zero external tools) and Phase B (full dependencies) executed 2026-12-08: 8/8 and 9/9 fresh-session scenarios passed (`testing/phase-a-runs/`, `testing/phase-b-runs/`).
- Phase C executed 2026-12-09/10: before/after remediation simulation on all seven corpus documents with scripted human review (`testing/phase-c-remediation-runs/`). Adobe-measured errors fell from 99 to 27; the entire untagged-structure error family cleared on every remediated born-digital document; the scanned hymnal produced a correct quality-threshold refusal. Stakeholder summary: `testing/phase-c-remediation-runs/stakeholder-one-pager.md`.
- M8 UX/efficiency build (2026-12-10), driven by the first manual user test (`testing/manual-testing/`): plain-language response templates and in-harness review flow (PRD F7/F8, `skill/references/response-templates.md`); tagging run sequence with reading-order variant comparison before metadata, placeholder pre-brief, and rendered-page verification (PRD F9, `skill/references/tooling.md`); safe-write boundary codified in the tiering rules (Class A/B/C).
- Manual retest + refinements (2026-12-10, `testing/manual-testing/2026-12-10t15-42-25-08-00-*`): default-to-action opening (full cycle starts on "improve" without a permission gate), recommendations-vs-questions rule, second-person ability-neutral language, figure-image pattern beside alt drafts, once-per-run disclaimer. Dependency-install mode delivered (`skill/references/installing-dependencies.md` + `skill/scripts/install-dependencies.sh`); reading-order variant comparison validated on a second specimen (`research/probe-reading-order-variants-2026-12-10.md`).
- Figure-handling build (2026-12-14, PRD section 15): persistent figure inventory (`skill/scripts/figure_inventory.py`), generalized visual-unit grouping, caption-first sufficiency, grouped proposal review, and explicit structural-handoff disclosure for fragmented trees. The first timed comparison on `239302731.pdf` reduced active work time from 60m 19s to 22m 57s (26m 51s wall-clock including 3m 54s of review-gate idle); the improved run grouped 111 fragment nodes into 12 visual units and applied/verified all approved writes in 6m 35s. Artifacts and phase detail: `testing/manual-testing/2026-12-14-239302731-timing-run/2026-12-14-239302731-timing-analysis.md`. Post-test, the Tier 1 script was repaired to apply the full documented catalog/metadata set.
- Next: human participant test per PRD M6/M7 on a fresh document; Siteimprove cross-check comparison.

Research context, standards mapping, licensing/attribution rules, and the pinned repository inventory live in `research/research-library.md` and `research/repos/repos-inventory.md`.

## Creation Note

*Draft - in progress; shared for internal review.* The skill, its testing protocols and artifacts, and this repository's documentation were developed by Douglas Worsham (UC San Diego Library) working iteratively with Codex (OpenAI) in the TritonAI Harness: AI performed analysis, implementation, test execution, and drafting, while Douglas directed the work, made every remediation and policy decision, verified outcomes, and is responsible for the repository in its current state.
