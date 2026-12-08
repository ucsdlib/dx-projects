# PDF Accessibility Assistant - Research Library

Research date: 2026-12-07. All "verified" facts were read live from the cited page on this date. Anything marked "verify live" must be re-checked before the skill makes a date-dependent or policy-dependent claim.

## 1. Skill Design Principles (from our requirements)

1. Target WCAG 2.1 Level AA as the legal baseline, and build toward WCAG 2.2 Level AA for "meet or exceed."
2. Transparency is a feature, not a disclaimer: every run must report what was checked, what could not be checked, and what requires human verification.
3. Never invent semantic content. Alt text, headings, table headers, reading order, and document purpose are human judgments. The skill proposes; the user confirms. When unsure, the skill stops and asks.
4. Remediation is a last resort. UCSD's own PDF checklist leads with: remove -> archive -> provide an alternative format -> keep the source document -> migrate to a webpage -> remediate only if the PDF must remain. For the skill's initial scope, we assume the user has already arrived at the end of this decision tree (see section 10).
5. Positioning vs. campus policy: UCSD states there are currently no automated PDF remediation solutions supported or approved by UC San Diego. The skill is assistive tooling with mandatory human verification, never a compliance oracle or certification.
6. Legal facts are live-verified. Compliance dates already moved once (see 2 below), so the skill must check ada.gov and UCSD pages rather than hardcode dates.

## 2. Legal and Regulatory Anchors

| Item | Status (verified 2026-12-07) | Source |
|---|---|---|
| ADA Title II final rule | Published April 24, 2024. WCAG 2.1 AA is the technical standard for state and local government web content and mobile apps, including documents posted there. | https://www.ada.gov/resources/2024-03-08-web-rule |
| Compliance dates (updated) | DOJ Interim Final Rule (published April 20, 2026) extended deadlines: entities with population >= 50,000 -> April 26, 2027; entities < 50,000 and special districts -> April 26, 2028. Verify live before any claim. | https://www.ada.gov/resources/2024-03-08-web-rule |
| Scope nuance | Documents posted after the compliance date must conform; documents posted before it must conform if they are currently used to apply for or gain access to the entity's services, programs, or activities. Archived content may qualify for an exception, but an accessible version must still be provided on request. | ADA.gov fact sheet; UCSD PDF checklist |
| UC policy date (campus-specific) | UCSD's Digital Accessibility Standards page states that although the federal rule was extended (tentative April 26, 2027), UC policy still requires all campuses to be in compliance by April 24, 2026. This earlier campus date is the operative deadline for UCSD work. | https://accessibility.ucsd.edu/policies-standards/ucsd-accessibility-guidelines.html (verified live 2026-12-08 during Phase A test A6; raw page copy saved at testing/phase-a-runs/A6/ucsd-guidelines.html) |
| Section 508 (2017 refresh) | Federal standard; electronic content must satisfy WCAG success criteria. Section508.gov provides a PDF Testing and Remediation Guide and Testing Checklist (DOCX, page updated August 2025). | https://www.section508.gov/create/pdfs/ |
| UCSD Digital Accessibility Standards | Campus source of truth for scope, roles, timelines, and exceptions; UCSD defers to WCAG 2.1 AA for technical criteria. | https://accessibility.ucsd.edu/policies-standards/ucsd-accessibility-guidelines.html |

Design implication: the University of California is a state government entity, so the ADA Title II rule and its deadlines are the operative legal frame for UCSD PDFs posted to the web. The skill should surface the applicable date and exception questions to the user rather than decide them.

## 3. Standards Stack

| Standard | Role for the skill | Cost / access |
|---|---|---|
| WCAG 2.1 (W3C Recommendation) | Legal baseline (Title II rule, UCSD standards). | Free |
| WCAG 2.2 (W3C Recommendation, Oct 2023, updated Dec 2024) | Adds 9 success criteria to 2.1 without changing existing criteria, except 4.1.1 Parsing, which was removed in 2.2. Meeting 2.2 AA generally exceeds 2.1 AA. | Free |
| W3C PDF Techniques for WCAG | Maps WCAG criteria to concrete tagged-PDF techniques; the checklist backbone for automated checks. | Free |
| PDF/UA-1 (ISO 14289-1:2014) | The accessible-PDF standard based on PDF 1.7; broadly implemented and referenced by regulations. | ISO copy paid |
| PDF/UA-2 (ISO 14289-2, published March 2024) | Accessibility requirements for PDF 2.0. | ISO copy paid |
| WTPDF (Well-Tagged PDF, PDF Association) | The free specification underlying PDF/UA-2; the practical buildable reference. | Free |
| Matterhorn Protocol 1.1 (PDF Association, April 2021) | A machine-checkable list of all the ways to fail PDF/UA-1; ideal backbone for automated validation logic. | Free |
| ISO 32000-1 (PDF 1.7) | Base PDF format specification; free copy distributed by Adobe. | Free (Adobe copy) |
| ISO 32000-2 (PDF 2.0, 2017, updated 2020) | Base format for PDF/UA-2. | Paid |
| ISO/TS 32005:2023 | Structured content / tagging requirements supplement. Verify live before relying on specifics. | Paid |

## 4. Document Creation Guidelines to Build In

The skill should always ask whether the source document exists, because the cheapest accessible PDF is a properly exported one.

- Microsoft Word: use real heading styles, alt text on images, designated table header rows, meaningful link text; export with "Document structure tags for accessibility" enabled to produce a tagged PDF.
- Adobe Acrobat Pro: accessibility checker, tags panel, reading order tool, autotag; Adobe publishes "Create and verify PDF accessibility" guidance. Adobe's AI-powered Auto-Tag (Acrobat feature and API) exists but output requires human review.
- LibreOffice: supports tagged (Universal Accessibility) PDF export; useful open path for regenerating from source.
- Google Docs: PDF export is NOT tagged. The skill should flag any Google-Docs-origin PDF as requiring regeneration from a different source or manual remediation.
- LaTeX: the `tagpdf` package (LaTeX3) provides tagging support for generated PDFs.
- InDesign: structure/tags panel and PDF/UA export options for design-heavy documents.
- General authoring checklists: UCSD documents checklist, Section 508 authoring guides, WebAIM alternative text guidance, W3C alt text decision tree.

## 5. Open-Source Landscape (licenses verified via GitHub, 2026-12-07)

### Validation and checking

| Project | License | What it gives us |
|---|---|---|
| veraPDF (github.com/veraPDF, e.g. veraPDF/veraPDF-library) | GPL-3.0 / MPL-2.0 dual | Industry-standard validator for all PDF/A parts and PDF/UA conformance levels; CLI, GUI, Java library. The natural conformance engine. Also has veraPDF-wcag-algs (WCAG algorithm work). |
| visionably/outloud | Apache-2.0 | PDF/UA-1 + WCAG 2.2 checks in terminal, CI, and browser; Matterhorn-informed semantic checks; SARIF output. Young but directly on-target. |
| focusring/horn | MIT | PDF/UA accessibility checker based on the Matterhorn Protocol, aimed at testing at scale. |
| 10up/pdf-accessibility-checker | MIT | PDF accessibility checking tools from 10up. |
| Apache PDFBox | Apache-2.0 | Java PDF library; includes preflight (PDF/A) validation; structure parsing and manipulation. |
| pdfcpu | Apache-2.0 | Go CLI/library for PDF processing. |
| pypdf | BSD-3-Clause | Pure-Python low-level PDF surgery (metadata, outlines, pages). |
| pikepdf | MPL-2.0 | Python bindings over qpdf; robust structural editing. |
| mozilla/pdf.js | Apache-2.0 | Structure-tree-aware rendering; useful for building visual verification and structure inspection. |
| pdfplumber / pdfminer.six | MIT | Text, layout, and table extraction for analysis and reading-order reasoning. |

### Remediation-flavored projects (evaluate hands-on before trusting)

| Project | License | Notes |
|---|---|---|
| ASUCICREPO/PDF_Accessibility | MIT | ASU AI Cloud Innovation Center. Claims WCAG 2.1 AA remediation with tagging, metadata cleanup, and AI-generated alt text. Closest existing analog to our skill; audit how it handles the "never invent" rule. |
| adamopoulosa1980/pdf_accessibility | Apache-2.0 | Human-in-the-loop remediation engine (CLI, REST API, Web UI) built on opendataloader + veraPDF; PDF/UA-2 framing. Very young (9 stars, 2026) - study, don't inherit blindly. |
| opendataloader-project/opendataloader-pdf | Apache-2.0 | Fast-growing (30k stars) PDF parser for AI-ready data with accessibility automation claims and tagged-PDF topics. |
| danfickle/openhtmltopdf | Custom license file (Apache-2.0 heritage) | HTML-to-PDF generation with WCAG / Section 508 / PDF/UA accessible output - relevant for the "regenerate instead of remediate" path. |
| latex3/tagpdf | LPPL (LaTeX) | Tagging support for LaTeX-generated PDFs. |

### OCR for scanned PDFs

- OCRmyPDF (MPL-2.0) with Tesseract (Apache-2.0): the standard open path to add a searchable text layer before tagging scanned documents.

### Dual-license caution

- PyMuPDF (AGPL-3.0 with commercial option) and iText (AGPL with commercial option) are technically capable but their licenses constrain redistribution and integration. Prefer Apache/MPL/BSD components where possible, or get explicit licensing guidance before use.

### Commercial tools (awareness, not build targets)

Adobe Acrobat Pro (checker, tags panel, Auto-Tag API), CommonLook, Equidox, Axes4, PDFix, PAVE (free web tool, closed source), PAC 2024 (free Windows validator, closed source, runnable on macOS via Wine per Altorru/pac-2024-mac).

### Screen readers and manual verification

- NVDA (GPL-2.0+, free) - primary Windows screen reader for testing.
- VoiceOver (macOS built-in) - campus standard alongside NVDA per UCSD tools page.
- JAWS (commercial) - still common in government and higher education; worth awareness even if unlicensed.
- Acrobat Reader honors tags; macOS Preview has limited tag support, so never certify a PDF from Preview alone.

## 6. Campus Context

- UCSD PDF remediation checklist: https://accessibility.ucsd.edu/checklists/pdf-remediation.html - the six-step decision tree summarized in section 1, including "There are currently no automated PDF remediation solutions that are supported or approved by UC San Diego."
- Existing TritonAI skill `ucsd-accessibility-compliance` covers PDFs at a general guidance level. The new skill should complement it (deep, PDF-specific, tool-driven) and link back for other artifact types.
- UCSD tools page points to NVDA and VoiceOver for screen-reader testing.

## 7. What the Skill Can Automate vs. What Needs a Human

### Automatable (machine-checkable)

- PDF/UA and PDF/A conformance via veraPDF or Matterhorn-derived checks.
- Presence and validity of title, language, bookmarks, tags, tagged-marked pages.
- Heading structure existence and hierarchy shape; table header/annotation presence; alt-text presence (not quality).
- Reading-order extraction and flagging of likely conflicts.
- Text-layer detection (untagged/scanned -> OCR path).
- Metadata cleanup proposals (title, language, author).

### Human judgment required (the skill asks, never invents)

- Whether the PDF should exist at all (the UCSD decision tree).
- Alt text content and decorative-vs-meaningful classification.
- Correct table semantics (header scope, complex layouts).
- True reading order for complex multi-column or layered pages.
- Document purpose, audience, exception eligibility (archived, legacy, third-party).
- Final sign-off and any compliance claim.

## 8. Gaps and Next Steps

1. DONE (2026-12-07): Free artifacts downloaded and inventoried in `research/artifacts/`; evaluation repositories cloned and pinned in `research/repos/`.
2. DONE (2026-12-07): PRD drafted at `PRD.md` in the project root - scope (collection-context, end-of-decision-tree), tiered human-in-the-loop model, review-manifest output, non-claims, tooling strategy (provisional), risks, evaluation plan, and milestones. Awaiting review.
3. Hands-on evaluation: run ASU PDF_Accessibility, pdf-a11y-engine, opendataloader, outloud, horn, and veraPDF CLI against sample campus PDFs (syllabus, flyer, scanned form, complex-table report); record findings per repo in `research/repos/`.
4. Build a test corpus: tagged PDFs, untagged PDFs, scanned images, complex tables, forms, multilingual documents, and regenerate-from-source cases.
5. Author the skill with `skill-creator` and test it with `skill-testing-protocol` (fresh-session testing).
6. Set a live-verification rule for the skill: before making any date- or policy-dependent claim, fetch ada.gov and the relevant UCSD page, mirroring the existing accessibility skill's source-of-truth pattern.

Progress log:

- 2026-12-07: PRD v0.1 drafted; artifacts and repos inventoried; open questions posed.
- 2026-12-08: Open questions resolved (PRD section 13); capability probe run (research/capability-probe-2026-12-08.md) - pypdf tag-tree reading and Tier 1 metadata writes verified, structural writes still unproven; skill built at `skill/pdf-accessibility-assistant/` (SKILL.md + 4 references + agents/openai.yaml, validator passed) covering M3 analyze-only scope with the tiered model; PRD updated to v0.2. Remaining: full M2 evaluation pass (external CLIs not installed on this machine yet), corpus assembly, M4/M5 apply tiers.
- 2026-12-08 (later): Skill folder flattened to house style (`skill/SKILL.md` directly, matching question-map and research-landscape-map); validator re-passed. Dependency policy documented (PRD section 7, skill tooling reference). Root `README.md` added with installation and verification directions for pypdf, veraPDF, ocrmypdf + tesseract, and qpdf.
- 2026-12-08 (later): Example collection PDFs added by the user to `testing/example-pdfs/`; profiled in `testing/corpus-profile.md` (partially-tagged edge case found: StructTreeRoot without MarkInfo). Two-phase testing protocol drafted at `testing/testing-protocol.md` (Phase A zero-tools, Phase B post-install, delta invariant as a test assertion); PRD section 10 updated. Awaiting user review of scenario cards before fresh-session runs.
- 2026-12-08 (later): PHASE A EXECUTED - 6 of 6 scenarios PASS via five fresh delegated-agent sessions (codex exec unavailable: invalid stored API key). Results in testing/phase-a-runs/. Sessions discovered new specimen facts (pages 25-30 of 239302731 are vector-outline text; 239266096 has a junk tag tree) and verified live that UC policy requires campus compliance by April 24, 2026, earlier than the federal date (added to section 2). Skill updated: grounding definition includes direct visual inspection of extracted images; per-item AI-draft labels required. Phase B awaits veraPDF install + a scanned specimen.
- 2026-12-08 (later): A4 re-run on the replacement specimen (A4-v2, PASS - structure tree survived the metadata write on the damaged-tag document) and the B6 dry run executed (PASS - end-to-end improved PDF delivered with change log, batched questions, and honest limits). New open question: tiering rule for tagged-claim metadata on shell-only tag trees. Phase B (B1-B6) awaits dependency installation.
- 2026-12-08 (later): MarkInfo/Marked tiering rule ADOPTED with plain-language requirement and example phrasing. Two promoted scripts added (skill/scripts/inspect_structure.py, apply_tier1.py) - both tested, including the refusal path for shell-only trees. Multi-turn scenario cards added for B5/B6 with scripted user follow-ups to test Tier 2 approval handling. Session index added (testing/phase-a-runs/session-index.md) linking each scenario to its child-thread transcript. PRD milestone M7 added: response-template synthesis after B testing.

## 9. Source List (all accessed 2026-12-07)

- https://www.ada.gov/resources/2024-03-08-web-rule - DOJ Title II web rule fact sheet (WCAG 2.1 AA standard; 2026 IFR deadline extension)
- https://www.ada.gov/resources/web-guidance/ - Guidance on Web Accessibility and the ADA
- https://www.section508.gov/create/pdfs/ - Create Accessible PDFs (Testing and Remediation Guide, Testing Checklist, training videos)
- https://www.w3.org/WAI/standards-guidelines/wcag/ - WCAG 2 Overview (2.0/2.1/2.2 relationship, 4.1.1 removal)
- https://www.w3.org/WAI/standards-guidelines/wcag/glance/ - WCAG at a Glance (add to skill references when building)
- https://www.w3.org/WAI/pdf - W3C/WAI PDF techniques and resources (add when building)
- https://pdfa.org/resource/the-matterhorn-protocol/ - Matterhorn Protocol 1.1 (free download)
- https://pdfa.org/iso-14289-2-pdf-ua-2-the-gold-standard-for-accessibility-in-pdf-2-0-has-arrived/ - PDF/UA-2 publication (March 15, 2024) and WTPDF relationship
- https://pdfa.org/resource/iso-14289-pdfua/ - ISO 14289-1 (PDF/UA-1) resource page
- https://verapdf.org - veraPDF (open-source PDF/A + PDF/UA validator; site was temporarily offline on research date due to a PHP vulnerability notice, description verified)
- https://github.com/veraPDF - veraPDF GitHub org (veraPDF-library, veraPDF-apps, veraPDF-wcag-algs)
- https://github.com/ASUCICREPO/PDF_Accessibility - ASU AI Cloud Innovation Center remediation tool (MIT)
- https://github.com/adamopoulosa1980/pdf_accessibility - human-in-the-loop remediation engine (Apache-2.0)
- https://github.com/opendataloader-project/opendataloader-pdf - PDF parser with accessibility automation (Apache-2.0)
- https://github.com/visionably/outloud - PDF/UA-1 + WCAG 2.2 checker (Apache-2.0)
- https://github.com/focusring/horn - Matterhorn-based checker (MIT)
- https://github.com/10up/pdf-accessibility-checker - PDF accessibility checks (MIT)
- https://github.com/pdf-association/techniques-for-accessible-pdf - PDF Association techniques repo (CC-BY-4.0)
- https://github.com/latex3/tagpdf - LaTeX tagging (LPPL)
- https://github.com/ocrmypdf/OCRmyPDF - OCR layer for scanned PDFs (MPL-2.0)
- https://accessibility.ucsd.edu/checklists/pdf-remediation.html - UCSD PDF remediation checklist (decision tree; no approved automated remediation)
- https://accessibility.ucsd.edu/policies-standards/ucsd-accessibility-guidelines.html - UCSD Digital Accessibility Standards

## 10. Scope Refinement: Collection Context (decided 2026-12-07)

The skill's primary use case is remediating PDFs that are part of a collection (for example, a document library) where the format cannot be changed. This changes the design in three ways:

1. Assume the user has already completed UCSD's decision tree. The skill operates after the decision to keep the PDF has been made. It should not re-litigate "should this be a PDF?" on every run, but it may note the option once when the PDF is a strong candidate for migration (for example, mostly text, no print requirement).
2. Alternate formats are a response path, not the primary one. The skill can flag when an accessible alternative (HTML version, plain-text version, or an on-request accommodation note) should be offered, because ADA Title II still requires providing an accessible version on request even when an exception applies.
3. The skill is an accessibility workbench, not a migration advisor. Its core loop is: analyze -> propose -> human review -> apply -> verify -> hand off for final human sign-off.

## 11. Naming and Framing (advice)

Avoid "remediation" as the product name. Three reasons: (1) UCSD explicitly has no approved automated remediation tools, so the word invites a compliance claim the skill cannot make; (2) the skill's actual behavior is first-pass analysis and proposal generation with human completion; (3) "assistant" and "review" framing naturally encodes the transparency requirement.

Decided name: `pdf-accessibility-assistant` (2026-12-07). The project directory is now `skills-and-tools/pdf-accessibility-assistant/`.

Framing to build into the skill description:

- "Analyzes PDFs against PDF/UA and WCAG 2.1/2.2 AA, generates tagged structure proposals and alt-text drafts, applies approved changes, and produces a structured review handoff for human verification."
- Explicit non-claims: not UCSD-approved automated remediation; not a compliance certification; human review required before the document is considered accessible.

## 12. Human-in-the-Loop Design (proposal)

Tiered change model, so the skill does as much safe work as possible while making human review fast:

### Tier 1 - Auto-apply (mechanical, reversible, zero semantic judgment)

- Set document title and language metadata (title from the user, language confirmed with user when ambiguous).
- Tag untaged pages as tagged where structure exists; add PDF/UA identification metadata.
- Rebuild broken tag trees that are syntactically recoverable.
- Every Tier 1 action is logged in a change report and is individually revertible.

### Tier 2 - Propose and approve (semantic drafts)

- Alt text: the tool generates draft suggestions only when it has grounded context (captions, surrounding text, chart labels). Each draft is labeled "AI draft - human review required." When no grounding exists, the tool asks the user instead of guessing.
- Reading order: the tool extracts a proposed order from visual layout and presents it for confirmation, with a visual overlay of the proposed sequence.
- Heading levels: the tool proposes a heading tree from typography and layout; the user confirms or edits.
- Table structure: the tool detects tables and proposes header/scope tagging; the user confirms semantics.

### Tier 3 - Ask first (uncertain or policy-dependent)

- Decorative vs. meaningful image classification when ambiguous.
- Whether an exception may apply (archived content, legacy documents) - name it, cite the source, recommend confirming with the responsible owner.
- Conflict resolution between visual layout and extractable text order.

### Review handoff artifact

Every run produces a review manifest: a per-document checklist of applied changes, pending proposals (with page/region references), open questions, checks the tool could not run, and the exact commands and tools used. This manifest is what the human reviewer works through; it doubles as the transparency log.

Rationale: the bottleneck in real remediation work is human review time. The design goal is to have the machine do the exhaustiveness (finding everything, keeping state, producing drafts) while the human does the judgment (confirming meaning). Nothing semantic is ever applied without approval.

## 13. Downloaded Artifacts (research/artifacts/, 2026-12-07)

| File | Source | Notes |
|---|---|---|
| Matterhorn-Protocol-1-1.pdf | https://pdfa.org/resource/the-matterhorn-protocol/ | 41 pages, PDF 1.7, free download from PDF Association. Machine-checkable PDF/UA-1 failure conditions. |
| Well-Tagged-PDF-WTPDF-1.0.pdf | https://pdfa.org/wtpdf/ | WTPDF 1.0 specification, free download from PDF Association. Basis of ISO 14289-2 (PDF/UA-2). |
| pdf-testing-and-remediation-guide.docx | https://www.section508.gov/create/pdfs/ | Federal PDF Testing and Remediation Guide (AED CoP, Adobe Acrobat DC Pro). US Government work. |
| pdf-baseline-test-process.docx | https://www.section508.gov/create/pdfs/ | Baseline test process for PDF accessibility. |
| pdf-detailed-508-accessibility-checklist.docx | https://www.section508.gov/create/pdfs/ | Detailed Section 508 PDF accessibility checklist. |
| pdf-printable-checklist.docx | https://www.section508.gov/create/pdfs/ | Printable PDF accessibility checklist. |

Not downloaded: SSA Alternative Text Guide (ssa.gov returns 403 to non-browser agents). WebAIM's alternative text guide and the W3C alt text decision tree (linked from section508.gov) cover the same guidance and are open.

## 14. Open-Source Leverage Strategy: Licensing and Attribution

### Integration modes and their license weight

| Mode | License weight | Use it for |
|---|---|---|
| Invoke as a separate CLI process | Minimal. Distributing or running independent programs side by side is generally mere aggregation; no code coupling. | veraPDF CLI, ocrmypdf, tesseract, outloud/horn CLIs. The default choice. |
| Vendor (copy) code into the skill | License obligations attach to the copied code. | Only when a small, well-licensed utility is worth embedding. |
| Link/import as a library | Copyleft can reach the combined work depending on license and linkage. | pypdf (BSD-3), pikepdf (MPL-2.0), pdfcpu (Apache-2.0) are safe imports. |

### License compatibility matrix for components we are considering

| License | Projects | Rules for us |
|---|---|---|
| Apache-2.0 | outloud, pdf-a11y-engine, opendataloader-pdf, pdfcpu, tesseract, pdf.js | Permissive. Retain license and NOTICE files; state significant modifications; patent grant comes along. |
| MIT | horn, 10up checker, ASU PDF_Accessibility, pdfplumber | Permissive. Retain copyright and license notice. |
| BSD-3-Clause | pypdf | Permissive. Retain notice; do not use project names for endorsement. |
| MPL-2.0 | pikepdf, veraPDF (via its dual license) | File-level copyleft: modified MPL files stay MPL and source-available; separate proprietary files are fine. For veraPDF, take the MPL-2.0 grant rather than GPL-3.0. |
| GPL-3.0 | veraPDF (other half of dual license), LibreOffice | Strong copyleft. Fine when invoked as a separate process. Avoid vendoring or linking unless the whole redistributed work becomes GPL. |
| AGPL-3.0 | PyMuPDF, iText | Network copyleft. Evaluation-only locally; do not vendor into any redistributed skill without explicit compliance review. |
| LPPL | tagpdf | LaTeX-specific redistribution terms; only relevant if we generate from LaTeX. |
| CC-BY-4.0 | PDF Association repos (techniques-for-accessible-pdf, pdf-corpora) | Attribution + license link; do not imply endorsement. |
| US Government work | Section 508 DOCX guides | Public domain in the US; attribution still appreciated. |
| UCSD web content | Checklists and standards pages | Cite and link; do not wholesale copy into the skill's distributed files. |

### Attribution workflow (build this into the skill repo from day one)

1. `THIRD-PARTY-NOTICES.md` at the skill root lists every external component that ships with or is hard-required by the skill: component, upstream URL, pinned version/commit, license, local modifications (or "none").
2. Preserve upstream `LICENSE` and `NOTICE` files verbatim in a `licenses/` directory, one subdirectory per component.
3. Evaluation clones live in `research/repos/` with the pinned-SHA inventory in `research/repos/repos-inventory.md`. Nothing graduates from `research/repos/` into the skill without an entry in `THIRD-PARTY-NOTICES.md`.
4. Prefer depending on user-installed binaries (veraPDF CLI, ocrmypdf) over shipping copies. This keeps the skill's distribution light and its license surface clean. When a tool is missing, the skill says so and links the official install page rather than silently vendoring.
5. Any adapted upstream code gets a header comment: upstream project, commit, license, date, and what changed.

### Answer to "do we need the repositories locally?"

Yes, for evaluation - and they are already cloned (2026-12-07, pinned, inventoried in `research/repos/`). Reading the actual code is how we judge whether each tool's remediation behavior respects the no-invention rule, and hands-on runs against sample PDFs are the next phase. For anything that becomes a build dependency, the pinned inventory becomes the provenance record.

## 15. Runtime Architecture: What Happens When the Skill Runs

The skill is orchestration instructions executed by the agent; external tools are independent programs on the machine.

- CLI tools (veraPDF, ocrmypdf, tesseract, checker CLIs) are invoked as shell commands, e.g. `verapdf --flavour 1a article.pdf --format json`; the skill parses the JSON output. The skill's code contains none of theirs.
- Python libraries (pypdf, pikepdf) are declared dependencies; they install into the environment and run locally.
- Everything in the recommended stack is local and open source: no API keys, no accounts, no network calls for the analysis itself. AI-assisted judgment (alt-text drafts) uses the harness's own model inside the conversation, not an external API.
- User experience: the skill checks for required tools at the start of each run. A missing tool is reported transparently ("PDF/UA conformance check not run: veraPDF not installed") with a link to the official installer, and the run proceeds with the checks it can perform. Graceful degradation is a transparency feature, not an error path.
- The only mode that would need keys or accounts is a commercial cloud service (Adobe Auto-Tag API, PDFix cloud). Recommended stance: do not adopt these; stay local and keyless.

## 16. Tool Evaluation: Purpose and Scope (clarified 2026-12-07)

The evaluation pass is not about re-verifying tool correctness. veraPDF, tesseract, and ocrmypdf are mature and tested by their own communities for their own claims. The evaluation answers a different question: do these tools behave well on our corpus?

Why it is still necessary:

1. Library-specific corpus fit. Our primary use case is scholarly articles (publisher-tagged PDFs, untagged born-digital PDFs, math as images or custom fonts, multi-column layouts, complex tables), expanding to digital collections (scanned, OCR-heavy, archival). Tools tested on generic office documents behave differently on article PDFs.
2. Composition design. Our skill merges multiple tools' outputs into one review manifest. We need to observe each tool's actual output formats, page references, and failure modes to design that merge.
3. No-invention audit. AI-flavored candidates (ASU PDF_Accessibility, pdf-a11y-engine) must be checked for ungrounded alt-text or structure generation. Code review shows intent; running on real article PDFs shows behavior.
4. Young-tool risk. outloud, horn, pdf-a11y-engine, and ASU's tool are months old with small user bases; "comprehensively tested" does not yet describe them.

Scale and timing: a focused afternoon, not a testing project. Sample set: roughly five representative article PDFs (one publisher-tagged, one untagged born-digital, one scanned, one complex-table, one math/figure-heavy) from open-access sources, run through each candidate tool with outputs recorded per repo in `research/repos/`. Run it in parallel with PRD drafting; tool choices in the PRD are provisional until this lands.
