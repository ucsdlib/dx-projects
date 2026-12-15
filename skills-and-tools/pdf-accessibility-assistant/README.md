# pdf-accessibility-assistant

A TritonAI skill that helps you review and improve PDFs for people using screen readers, keyboard navigation, magnification, and other assistive technology. It checks against PDF/UA and WCAG 2.1/2.2 AA, organizes findings into a prioritized human-in-the-loop change plan, produces a review manifest, and applies only approved mechanical fixes. It also supports an explicitly invoked governed batch mode. It is built for collection PDFs (scholarly articles first, digital collections next) whose format must remain PDF.

**What it is not:** not UCSD-approved automated remediation (no automated remediation tool is currently approved by UC San Diego), not a compliance certification, and not a replacement for human review. The skill states these non-claims in every run.

**New to this? Start with [Getting Started](#getting-started).** The later sections are for contributors, testers, and IT staff.

## Getting Started

This section is for someone who has never used TritonAI, has little or no accessibility background, and does not want to open Terminal or PowerShell. You can do the first run on Mac or Windows using only your browser, TritonAI, and a PDF.

PDF accessibility means people using screen readers, keyboard-only navigation, magnification, or other assistive technologies can get the same information from the PDF as sighted readers. WCAG and PDF/UA are the rulebooks used to check that. This assistant helps you find problems, drafts fixes, applies approved mechanical changes, and gives you a clear list of what still needs human judgment. It does **not** certify a PDF as compliant, and you always review the result.

### Before You Begin

You need:

1. **Access to TritonAI.** Sign in to TritonAI in your browser. No special setup is needed for the first run.
2. **A PDF to test.** Use a copy of a real document you work with. Put the original somewhere safe; the assistant never changes the original.
3. **Adobe Acrobat Pro or the original source file.** You can run the first analysis without either, but finishing remediation usually requires Acrobat Pro or regenerating the document from Word, InDesign, Google Docs, or another source.
4. **Permission to install software, if you want the full toolkit.** On a library- or campus-managed computer, check with your IT group before installing anything.

If you are completely new to PDF accessibility, this is enough to start:

- A *tagged* PDF has an invisible structure layer that assistive technology can read: headings, paragraphs, lists, tables, reading order, figures, and links.
- *Alternative text* describes images, charts, and figures for someone who cannot see them.
- *Reading order* is the order assistive technology reads the content. It should match the visual/logical flow, especially in two-column layouts.
- *Document language* and *document title* are simple but important.
- A screen-reader spot check is still part of a careful review. On Mac, use VoiceOver. On Windows, use NVDA or JAWS. Do not rely on Preview or Adobe Reader alone.

### Step 1: Install the Skill in TritonAI

A TritonAI skill is a reusable set of instructions for a specific job. Installing this skill teaches TritonAI how to run the PDF accessibility workflow; it does not install any external PDF tools by itself.

Watch this short introduction: [Install Triton AI Skills From GitHub](https://www.loom.com/share/02c4b666af434764b087082310e75ae4).

The same steps are:

1. Open TritonAI.
2. Go to **Settings**.
3. Choose **Skills**.
4. In the **Add from link** area, paste this address:

   ```text
   https://github.com/ucsdlib/dx-projects/tree/main/skills-and-tools/pdf-accessibility-assistant/skill
   ```

5. Choose **Add**.
6. If the skill does not appear immediately, close and reopen TritonAI, then check the **Local skills** list for **PDF Accessibility Assistant**.

No command line is required. The TritonAI skill installer reads the GitHub skill folder for you.

### Step 2: Run Your First PDF Check

1. Open a new TritonAI chat.
2. Start your message with the skill name. In TritonAI, you can type `$` to see the skill list, then choose **PDF Accessibility Assistant**.
3. Attach the PDF or give TritonAI access to the file in your workspace.
4. Use a prompt like:

   ```text
   Use $pdf-accessibility-assistant to analyze this PDF. I am new to PDF accessibility. Please explain what you find in plain language and do not change anything yet.
   ```

   When you are ready to have the assistant prepare a remediation workflow, use:

   ```text
   Use $pdf-accessibility-assistant to improve this PDF. Please keep the original untouched, explain what needs my review, and tell me exactly what to approve.
   ```

5. Read the assistant’s numbered proposals. You can approve all of them with a message like `Approve all`, approve selected items such as `Approve 1, 3, and 7`, or ask questions first.
6. When the assistant says the work is complete, save the delivered PDF separately from your original.

If you type `$` and do not see the skill, restart TritonAI once. If it still does not appear, repeat Step 1 and make sure you used the GitHub URL above.

### Step 3: Choose How Far to Go

The first run works without extra setup, but additional tools unlock more complete checks. You do not need to install them yourself. Ask the assistant:

```text
Use $pdf-accessibility-assistant to check and install dependencies. I am using macOS.
```

or:

```text
Use $pdf-accessibility-assistant to check and install dependencies. I am using Windows. Please guide me step by step and tell me when I need to click or approve something.
```

The assistant will explain what each tool does, ask before installing anything, and tell you what still works if a tool is missing.

| Setup level | Good for | Mac | Windows |
|---|---|---|---|
| **First check** | Understanding the main accessibility problems in one PDF | Ready after installing the skill | Ready after installing the skill |
| **Full analysis** | Tag-tree review, conformance checks, and detailed reporting | Guided setup tested | Guided setup available; automated setup is still being tested |
| **Full remediation** | Applying approved changes and preparing an Acrobat handoff | Uses Acrobat Pro or source-file path | Uses Acrobat Pro or source-file path |
| **Scanned PDFs** | OCR before structure review | Extra OCR tools needed; the assistant can guide setup | Extra OCR tools needed; setup is more manual |

For your first experience, start with one born-digital PDF, not a scan, and use the “analyze” prompt above. Once you are comfortable reading the report, use the “improve” prompt on a copy.

### What You Will See

A typical run gives you:

- a short plain-language summary of the document;
- findings grouped by importance;
- proposed fixes, with alternatives and reasons;
- images or page excerpts when visual review matters;
- clear approval choices;
- a review manifest you can save;
- a repaired or improved PDF, when changes are approved; and
- a handoff list for Acrobat, source-document, or screen-reader work that remains.

The assistant will say plainly when something is a draft, when evidence is missing, when a task belongs in Acrobat or the source document, and when the result is not a compliance certification.

### If You Are on a Managed Mac or Windows Computer

Do not install tools yourself without checking local policy. Paste this into TritonAI instead:

```text
Use $pdf-accessibility-assistant to explain the dependencies in plain language. I am on a managed Mac/Windows computer and need to know what to ask IT to install.
```

The assistant can produce a short explanation you can send to your IT group, including what each tool unlocks and why it is needed.

### Common First-Run Questions

**Will this make my PDF compliant?**

No. It improves the PDF against the checks it can run and documents remaining work. A human reviewer and screen-reader spot check are still required.

**Will it change my original PDF?**

No. The assistant works on a copy. Keep the original in a safe place.

**Can it process a folder or overnight list?**

Yes. If you ask the assistant to improve, process, or remediate a folder, it starts a governed batch. If you ask it to analyze, check, or rehearse the folder, it makes no changes. Time-sensitive document-delivery queues default to best-effort mode. Curated collection batches default to balanced mode, and other workflows default to conservative mode unless you name another policy. Batch outputs are a review work package, not a pass/fail verdict: they are grouped as Light-check, Moderate, Intensive review, or Blocked, and documented as assistant-improved and pending review.

**Can I use this with confidential PDFs?**

Follow your unit’s data-handling rules before uploading or sharing any document.

**Do I need to know code?**

No. The first setup and run are conversational. The assistant handles the technical steps after you approve them.

**What is the fastest first win?**

Run an analysis on one commonly used article or flyer. Fix its document title, language, headings, reading order, and figure descriptions first; those often affect usability the most.

**Do I need Acrobat?**

Not to run an analysis, but yes for many final structural fixes. If you have the original Word, InDesign, or Google Docs file, the assistant can also tell you when regenerating the PDF is better than remediating the PDF directly.

## Repository Layout

```text
pdf-accessibility-assistant/
|-- PRD.md                       Product requirements (v0.4)
|-- skill/                       The skill itself
|   |-- SKILL.md                 Entry point (workflow, hard rules, non-claims)
|   |-- agents/openai.yaml       UI metadata
|   |-- scripts/                Deterministic helpers (inspection, Tier 1, figures, and governed batch processing)
|   |-- THIRD-PARTY-NOTICES.md  Attribution for consumed components
|   `-- references/              Task-specific guidance loaded on demand
|-- testing/                     Test plans and results: Phases A, B, and C executed; checker comparisons
`-- research/                    Research library, artifacts, pinned repo clones, probes
```

## Skill References

- `skill/references/analysis-checklist.md` - document, structure-tree, text-layer, and conformance checks mapped to WCAG, PDF/UA, and Matterhorn.
- `skill/references/figures.md` - generalized figure inventory, grouping, caption-first alt-text sufficiency, fragmented-tree fallback, and grouped review.
- `skill/references/tiering-and-manifest.md` - the three-tier change model and the review-manifest template.
- `skill/references/batch-mode.md` - governed batch intake, auto-approval policies, per-item processing, resume behavior, and accessibility status notes.
- `skill/references/tooling.md` - verified pypdf recipes, external tool usage, dependency policy, licensing short-form.
- `skill/references/sources.md` - live-verification sources for any date- or policy-dependent claim.

## Advanced Setup and Dependencies

Most people can stop after **Getting Started** and let TritonAI handle setup in chat. This section is for people who want to see the tools, support a managed computer, or troubleshoot.

### Platform Support At A Glance

| Capability | Mac | Windows |
|---|---|---|
| Install the skill in TritonAI | Browser-based | Browser-based |
| First conversational PDF check | Available | Available |
| Automated dependency setup in chat | Tested through the helper script | Available, but automation is not yet fully tested |
| Guided/manual dependency setup | Tested | Available |
| Final PDF remediation | Acrobat Pro or source-document path | Acrobat Pro or source-document path |

If a tool is missing, the skill reports the affected check as “not run” and continues with the checks it can perform. It never installs software without permission.

### The Easiest Tool Setup

In TritonAI, ask:

```text
Use $pdf-accessibility-assistant to check and install dependencies.
```

The assistant will show what is installed, explain what each missing tool unlocks, ask for one approval, install only what is needed, and verify the result.

On macOS, this path uses the tested helper script. On Windows, the same prompt can start a guided setup, but the one-click automation is newer and less tested; the assistant may provide short manual steps instead. If you are on a managed computer, use the managed-computer prompt in Getting Started rather than installing directly.

### Batch And Overnight Work

For a recurring document-delivery queue, collection batch, or other list of PDFs, a folder is treated as a batch. Use a rehearsal mainly for the first run with a new list, after a dependency change, or when you want a no-change check:

```text
Use $pdf-accessibility-assistant to set up a batch rehearsal for this folder of PDFs. Do not change any files yet.
```

To run the batch itself, ask for an improve run. For example:

```text
Use $pdf-accessibility-assistant to run a governed batch improve on this folder with the best-effort policy. Prepare accessibility status notes for staff review, but do not email or transmit any files.
```

The assistant will validate the folder, process suitable PDFs one at a time, retain the best safe candidate, and produce a morning summary plus a prioritized review queue. Results are grouped into Light-check, Moderate, Intensive review, and Blocked. Best-effort mode may use printed captions when a complete figure description cannot be confidently generated; when automatic reading-order variants disagree, it uses a disclosed provisional candidate and flags intensive review. It never invents facts and never labels the output compliant. Rehearsal is optional after the workflow is established.

### Manual Windows Sources

For Windows users or IT staff who prefer official installers, use these sources. After installing, return to TritonAI and ask the skill to verify the setup:

| Tool | Official starting point |
|---|---|
| Python 3 | <https://www.python.org/downloads/windows/> |
| Java 21 | <https://adoptium.net> |
| veraPDF | <https://verapdf.org> |
| Ghostscript | <https://www.ghostscript.com/download.html> |
| qpdf | <https://github.com/qpdf/qpdf/releases> |
| Tesseract OCR | <https://github.com/UB-Mannheim/tesseract/wiki> |

The skill uses Python for PDF structure analysis, Java for automatic tagging, veraPDF for conformance checks, Ghostscript for page renders, qpdf for damaged-file inspection, and Tesseract for scanned-document OCR.

### Manual macOS Commands

Use the chat prompt above for the tested automated path. The commands below are for local troubleshooting or IT review.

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

For beginner setup and first-run steps, see [Getting Started](#getting-started). In an existing TritonAI session, invoke the skill with a PDF and a goal, for example:

> Use $pdf-accessibility-assistant to analyze this article PDF and produce a review manifest.

Asking to improve a PDF starts the full cycle automatically: analysis, automatic fixes, structure tagging, and proposed fixes for your approval. Asking to analyze or check produces findings only. Every applied change is logged and revertible; the original file is never modified.

To install or check the technical dependencies, ask:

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
