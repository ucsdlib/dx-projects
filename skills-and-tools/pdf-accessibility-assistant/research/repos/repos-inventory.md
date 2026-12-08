# Cloned Repository Inventory

All clones are shallow (`--depth 1`), pinned to the commit SHA listed, cloned on 2026-12-07 for local evaluation. Re-clone or deepen as needed; always update this file when a pin changes.

| Local dir | Upstream | Pinned commit | Commit date | License | Why we have it |
|---|---|---|---|---|---|
| `veraPDF-library/` | https://github.com/veraPDF/veraPDF-library | `95be963` | 2026-12-03 | GPL-3.0 / MPL-2.0 dual | Conformance validation engine candidate (PDF/A + PDF/UA). Prefer the MPL-2.0 grant for integration. |
| `veraPDF-apps/` | https://github.com/veraPDF/veraPDF-apps | `bc899c2` | 2026-11-27 | GPL-3.0 / MPL-2.0 dual | CLI/GUI distribution; evaluate CLI invocation as a separate process. |
| `outloud/` | https://github.com/visionably/outloud | `f3fc62e` | 2026-10-06 | Apache-2.0 | PDF/UA-1 + WCAG 2.2 checker with SARIF output; Matterhorn-informed semantic checks. |
| `horn/` | https://github.com/focusring/horn | `5edbbfe` | 2026-09-13 | MIT | Matterhorn-Protocol-based PDF/UA checker; evaluate coverage vs. outloud. |
| `pdf-accessibility-checker/` | https://github.com/10up/pdf-accessibility-checker | `66d887e` | 2025-05-13 | MIT | Additional checker patterns and heuristics. |
| `PDF_Accessibility/` | https://github.com/ASUCICREPO/PDF_Accessibility | `f4ce18d` | 2026-10-14 | MIT | ASU AI Cloud Innovation Center remediation tool; closest existing analog. Audit alt-text generation against the no-invention rule. |
| `pdf-a11y-engine/` | https://github.com/adamopoulosa1980/pdf_accessibility | `732e7f8` | 2026-05-26 | Apache-2.0 | Human-in-the-loop remediation engine (CLI/REST/Web UI) built on opendataloader + veraPDF; study architecture. Local clone named `pdf-a11y-engine` to avoid case-insensitive collision with the ASU clone. |
| `opendataloader-pdf/` | https://github.com/opendataloader-project/opendataloader-pdf | `0888878` | 2026-12-07 | Apache-2.0 | PDF parsing for AI-ready data; structure/layout extraction candidate. |

## House rules

1. These clones are for review and evaluation. Nothing here ships inside the skill unless it passes the licensing workflow in research-library.md section 14.
2. Do not modify files inside these clones. If we need to experiment with a patch, copy the file out or fork properly.
3. When a repo graduates from evaluation to a build dependency, record the exact version, license, upstream URL, and modification notes in the skill's `THIRD-PARTY-NOTICES.md`.
