# Installing Dependencies (added 2026-12-10)

Use this reference when the user asks to install or check dependencies, or when a run reports missing tools and the user asks to set them up. Scope: macOS (Apple Silicon first, Intel noted). Windows is untested; say so plainly rather than improvising.

## Flow

1. **Detect.** Run `scripts/install-dependencies.sh --check`. It prints a plain-language status line per component.
2. **Present.** Show the user the table with two additions the script does not print: what still works without each missing component (degraded mode), and, on IT-managed workstations, a note that installation may need IT approval.
3. **Get one approval.** "Install the missing ones?" - then run `scripts/install-dependencies.sh --install`. Never install without it; never modify PATH or shell profiles silently (the script only prints PATH instructions it will not apply itself).
4. **Verify.** Run `scripts/install-dependencies.sh --verify`. "Installed" means verified: each component answers a real command, and the tagging engine passes a smoke test (tagging a blank page). Report anything that fails with its manual fallback.
5. **Manual fallback.** For any component the script cannot install (no Homebrew, Gatekeeper blocks, no network), walk the user through the official source:

| Component | What it does | Official source |
|---|---|---|
| python3 + pypdf/pikepdf/fontTools | Reads tag trees, applies the mechanical fixes | <https://www.python.org>; libraries via pip |
| veraPDF | Checks the file against the PDF/UA accessibility standard | <https://verapdf.org> (installer may need the browser; Gatekeeper: right-click Open) |
| ocrmypdf + tesseract | Adds a text layer to scanned PDFs | <https://ocrmypdf.readthedocs.io> |
| opendataloader-pdf + Java | Builds the tag tree automatically | pip package 2.4.4; Java from <https://adoptium.net> or `brew install openjdk@21` |
| qpdf | Inspects and repairs damaged PDF structure | <https://qpdf.sourceforge.io> |
| ghostscript | Renders pages for before/after visual verification | <https://www.ghostscript.com> |

6. **Report.** After verification, state what is now unlocked, what remains missing (if anything), and remind the user that the skill never certifies accessibility - the tools change what can be checked and fixed, not the need for their review.

## Notes and pinning

- Pinned versions: opendataloader-pdf 2.4.4 (validated on the seven-specimen corpus, 2026-12-09), openjdk@21 (validated with the engine), veraPDF 1.30.x, pypdf 7.x. Do not upgrade pins casually; record any change in the PRD.
- The script is idempotent: safe to re-run; `--check` installs nothing.
- Apple Silicon under Rosetta: the script detects it and runs Homebrew under `arch -arm64`; Intel Macs use the x86 prefix automatically.
- The opendataloader CLI installs into a dedicated venv at `~/.local/share/pdf-accessibility-assistant/venv` and is symlinked onto PATH, so every session finds it with the standard `command -v` check.
- Uninstall: remove the venv folder, the two symlinks (java, opendataloader-pdf) from the Homebrew bin or `~/.local/bin`, and `brew uninstall` the formulas. State this if the user asks how to undo the setup.
