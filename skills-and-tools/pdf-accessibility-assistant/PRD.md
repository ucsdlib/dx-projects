# PRD: pdf-accessibility-assistant

Status: v0.2 (2026-12-08). Grounded in [research/research-library.md](research/research-library.md); section references below point there. Open questions resolved 2026-12-08 (section 13); capability probe recorded in [research/capability-probe-2026-12-08.md](research/capability-probe-2026-12-08.md). Tool choices marked PROVISIONAL pending the full evaluation pass (research-library section 16).

## 1. Problem Statement

PDFs in UCSD Library collections must meet WCAG 2.1 AA (and ideally exceed it toward 2.2 AA) under ADA Title II and Section 508 (research-library sections 2-3). For collection items whose format cannot change - primarily scholarly articles today, digital collections next - staff need to analyze, remediate, and verify accessible PDFs. Manual remediation in Acrobat Pro is slow and error-prone, and existing AI-assisted tools do not reliably respect the boundary between mechanical fixes and human judgment.

We are building a TritonAI skill that does the exhaustiveness work (finding every issue, keeping state, drafting proposals) while humans retain all semantic judgment. The skill is an assistant and review-handoff generator, never a compliance oracle.

## 2. Name and Positioning

- Name: `pdf-accessibility-assistant` (decided; research-library section 11).
- One-line description: "Analyzes PDFs against PDF/UA and WCAG 2.1/2.2 AA, generates tagged structure proposals and alt-text drafts, applies approved changes, and produces a structured review handoff for human verification."
- Explicit non-claims, which appear in the skill description and every run's output:
  - Not UCSD-approved automated remediation. UCSD states no automated remediation tool is currently approved (research-library section 6).
  - Not a compliance certification. A PDF is "aligned with the checks run," never "compliant."
  - Human review is required before any document is considered accessible.

## 3. Scope

### In scope

1. Analyzing a single PDF or small batch: conformance checks, tag inspection, structure extraction, metadata review.
2. Generating a tiered set of proposals (see section 5) and a review manifest.
3. Applying approved changes (Tier 1 automatically logged; Tier 2 only after explicit approval).
4. Re-running checks after changes and producing the final handoff artifact.
5. Flagging when an accessible alternate format should be offered on request (Title II requirement even for excepted content; research-library section 10).
6. Scanned-PDF path: detect missing text layer, propose OCR (ocrmypdf + tesseract), then treat output as a new analysis target.

### Out of scope

1. Deciding whether a PDF should exist. The skill assumes the user has completed UCSD's decision tree (remove -> archive -> alternative -> source doc -> webpage -> remediate; research-library section 10). It may note a strong migration candidate once, then move on.
2. Compliance certification, VPAT generation, or legal determinations.
3. Exception decisions (archived content, legacy documents). The skill names the possible exception, cites the source, and recommends confirming with the responsible owner.
4. Generating accessible PDFs from scratch (that is an authoring-tool concern; see research-library section 4 for the regeneration path when source documents exist).
5. Commercial cloud services (Adobe Auto-Tag API, PDFix cloud). The stack is local and keyless.

## 4. Users and Use Cases

Primary user: UCSD Library staff working with article PDFs in collections. Secondary: digital-collections staff working with scanned and archival items. The user is accessibility-knowledgeable but not a PDF-internals expert; the skill explains PDF concepts in plain language and never requires the user to read raw tag trees unless they want to.

Use cases, in expected order of frequency:

1. "Analyze this article PDF and tell me what's wrong." -> analysis + review manifest.
2. "Fix the mechanical stuff." -> Tier 1 auto-apply with change log.
3. "Help me with alt text and reading order." -> Tier 2 proposal queues with per-item approval.
4. "Is it done?" -> re-run all checks, report what passed, what still needs human eyes, and produce the handoff.

## 5. Functional Requirements

### F1. Analysis engine

- Detect: text layer presence, tagging status, document metadata (title, language, author), bookmarks/outlines, tag tree validity, page-level tagging coverage, embedded fonts, form fields, images and their alt-text presence, tables and their annotation status, heading-like typography, reading-order extraction.
- Run conformance validation via veraPDF CLI (PROVISIONAL; research-library sections 5 and 14) and, where available, secondary checkers (outloud, horn) for cross-checking. Absence of a tool degrades gracefully: report the check as "not run," link the installer, continue.
- Output: structured findings mapped to WCAG success criteria, PDF/UA clauses, and Matterhorn failure conditions (research-library section 3), each with page/region references and severity.

### F2. Tiered change model (research-library section 12)

- Tier 1 (auto-apply, mechanical, reversible, zero semantic judgment): title/language metadata (values confirmed with the user when ambiguous), PDF/UA identification metadata, syntactically recoverable tag-tree repairs. Every action logged and individually revertible.
- Tier 2 (propose and approve): alt-text drafts (generated only when grounded in captions, surrounding text, or chart labels; labeled "AI draft - human review required"; otherwise the skill asks), reading-order proposals (from layout extraction, presented as an ordered list with page references), heading-level proposals (from typography), table header/scope proposals. Nothing semantic is applied without explicit per-item approval.
- Tier 3 (ask first): decorative-vs-meaningful ambiguity, exception eligibility questions, conflicts between visual layout and extractable text order.

### F3. Review manifest (the central artifact)

Every run produces a per-document manifest containing: applied changes (with revert instructions), pending proposals (page/region referenced), open questions, checks not run and why, exact commands and tools used, and the standards mapping for each finding. This is what the human reviewer works through and doubles as the transparency log. Format: Markdown by default; the skill offers an HTML rendering for review sessions when helpful.

### F4. Apply and verify loop

- Approved changes are applied via the chosen PDF toolchain (PROVISIONAL: pikepdf/pypdf for metadata and structural edits; regenerate-from-source via LibreOffice tagged export when a source document exists - research-library section 4).
- After application, the skill re-runs the full analysis and reports the delta: what improved, what regressed, what remains.
- Change reports are cumulative per document so a reviewer can audit the full history.

### F5. Source-document awareness

- If the user has the source document (Word, LaTeX, InDesign), the skill says so and recommends the regeneration path with authoring-guideline checklists (research-library section 4) before in-place remediation, since that is cheaper and produces better results. It does not block on this - collection items often have no source.

### F6. Live verification of legal and policy claims

- Before stating any compliance date, deadline, or policy position, the skill fetches the live source (ada.gov fact sheet, UCSD standards page) rather than reciting cached facts (research-library sections 2 and 8). Dates already moved once via the April 2026 Interim Final Rule; hardcoded dates are a defect.

## 6. Non-Functional Requirements

1. No invention. The skill never fabricates alt text, headings, reading order, or document purpose. When grounding is absent, it asks. This is a hard requirement, not a preference.
2. Transparency. Every output separates: machine-verified findings, proposals requiring approval, open questions, and checks not run.
3. Reversibility. Every applied change is individually revertible; the original file is preserved (the skill works on a copy by default).
4. Keyless, local, offline-capable. No API keys, no accounts, no network required for analysis (research-library section 15). AI judgment runs on the harness's own model inside the conversation.
5. Licensing hygiene (research-library section 14): CLI-first integration; THIRD-PARTY-NOTICES.md from day one; verbatim upstream license files in `licenses/`; pinned-SHA provenance in `research/repos/repos-inventory.md`; no AGPL code in any redistributed artifact; veraPDF consumed under its MPL-2.0 grant.
6. Complementarity: the skill references `ucsd-accessibility-compliance` for other artifact types and broader campus policy; it does not duplicate that skill's general guidance.

## 7. Tooling Strategy (PROVISIONAL)

### Dependency policy (decided 2026-12-08)

| Class | Components | How it reaches the user |
|---|---|---|
| Declared Python dependencies | pypdf (BSD-3), later pikepdf (MPL-2.0) if needed | pip-installable; skill offers to install with user consent; effectively zero user action when already present |
| User-installed external binaries | veraPDF, ocrmypdf, tesseract, qpdf | Not packaged in the skill. Detected at run start; used when present; reported "not run" with install link when absent. Optional one-time guided setup (detect, ask permission, install, verify, record) is a future enhancement |
| Vendored code | Reserved for small permissive utilities only | Requires THIRD-PARTY-NOTICES.md entry + verbatim license file; veraPDF-class applications are never vendored |

Rationale: skills are instruction packages, not application bundles; packaging a Java application like veraPDF would bloat distribution, create version-maintenance burden, and trigger redistribution obligations. Invoking separately installed binaries is mere aggregation with a clean license surface. Library workstations are often IT-managed, so installation policy stays with the user or IT; the skill facilitates but never silently installs.

| Need | Candidate | Integration mode | License | Status |
|---|---|---|---|---|
| Conformance validation | veraPDF CLI | Separate process | GPL-3.0/MPL-2.0 (use MPL grant) | Primary candidate; confirm output formats in evaluation |
| Secondary semantic checks | outloud, horn | Separate process | Apache-2.0, MIT | Evaluate coverage overlap |
| Layout/structure extraction | opendataloader-pdf | Library or process | Apache-2.0 | Evaluate against pdfplumber baseline |
| Low-level PDF edits | pikepdf, pypdf | Library | MPL-2.0, BSD-3 | Likely safe imports for metadata/outlines |
| OCR path | ocrmypdf + tesseract | Separate process | MPL-2.0, Apache-2.0 | Standard approach for scanned items |
| Regeneration from source | LibreOffice headless | Separate process | GPL-3.0 (aggregation-safe as external process) | When source documents exist |
| Study-only (no dependency yet) | ASU PDF_Accessibility, pdf-a11y-engine | Local clones only | MIT, Apache-2.0 | Audit no-invention behavior; borrow patterns, not code, until audited |

All evaluation clones are pinned in `research/repos/repos-inventory.md`. Nothing graduates into the skill without a `THIRD-PARTY-NOTICES.md` entry.

## 8. Key Technical Risks

1. Programmatic tag writing is the hardest problem (highest risk). Analyzing and proposing is tractable with current open source; *writing* valid tag trees in place is poorly served by Python libraries (pypdf/pikepdf have limited structure-tree support). Mitigation paths: (a) regenerate from source documents where possible; (b) constrain Tier 1 to repairs the toolchain can provably write; (c) produce Acrobat-ready artifacts for human application where automation cannot; (d) evaluate opendataloader's write capabilities during the evaluation pass. The PRD's Tier 1 scope may shrink based on findings - analysis and handoff remain valuable even if in-place tagging is limited.
2. Tool immaturity. outloud, horn, pdf-a11y-engine, and ASU's tool are young (research-library section 16). Mitigation: veraPDF as the conformance backbone; secondary tools optional and cross-checked.
3. Scope creep toward certification. Mitigation: the non-claims are structural (in the description and every output), not just documentation.
4. Corpus representativeness. Five sample PDFs cannot cover everything. Mitigation: grow the corpus over time; treat the evaluation pass as the start of a standing test set.
5. License drift. Mitigation: the attribution workflow and house rules in `research/repos/repos-inventory.md`.

## 9. Evaluation Plan (research-library section 16)

Corpus: five representative article PDFs from open-access sources - one publisher-tagged, one untagged born-digital, one scanned, one complex-table, one math/figure-heavy. Run each candidate tool; record output formats, page references, failure modes, and no-invention observations per repo in `research/repos/`. Exit criteria: each tool row in section 7 moves from PROVISIONAL to adopted/rejected with a recorded rationale; Tier 1 scope is finalized against demonstrated write capabilities.

## 10. Testing Plan

1. Two-phase automated testing (decided 2026-12-08; protocol and scenario cards in testing/testing-protocol.md): Phase A runs with zero external tools (pypdf only) to validate the degraded-but-honest path; Phase B runs after dependency installation. The Phase A-to-B delta is itself a test invariant: only tool-gained checks may differ.
2. Unit-level: analysis functions against the evaluation corpus; manifest generation; change-log completeness.
3. Skill-level: fresh-session tests via the `skill-testing-protocol` skill, covering the four use cases in section 4 and the no-invention rule (prompt the skill with an ungrounded image and verify it asks rather than invents).
4. Human participant test: one or more Library staff run the skill on a real collection PDF; measure review-manifest usefulness and time-to-review versus manual Acrobat remediation.
5. Manual user test 1 (2026-12-10, recorded in `testing/manual-testing/`): Doug ran the full remediation cycle on a 3-page Springer article. Three exchanges; roughly 8 seconds of total tool time; PDF/UA-1 passed with 0 failed checks after remediation. Findings feed the round-2 requirements in section 14.
6. Manual user test 2 (2026-12-10, recorded in `testing/manual-testing/2026-12-10t15-42-25-08-00-pdf-accessibility-remediation-with-pdf-accessibility-assistant-2/`): same document after the M8 build. Three exchanges, user-reported turn times 2m41s / 6m48s / 2m06s. The reading-order variant comparison ran per F9 and chose `--reading-order off` with recorded evidence; the figure-image pattern beside the alt draft worked well; the safe-write boundary (23 Class B writes) and rendered-page verification performed as designed. Findings: language should be second-person and ability-neutral; the tagging run should not be a permission gate; recommendations belong with proposals, not questions; the certification disclaimer should appear once per run, not at every turn end.
6. Manual test template update: from test 2 onward, record wall-clock time per exchange and human review time per decision round, so UX changes are measured against test 1 baselines rather than impressions.
7. Participant test kit (prepared 2026-12-10): instructions, facilitator guide, and timing sheet in `testing/manual-testing/participant-test-kit/`. Primary specimen is the scanned 1966 letter (`bb1775915b_2.jpg.pdf`); backup is `239269195.pdf`. Dependencies are verified before the session so install friction does not confound the UX measurement.

## 11. Success Criteria

1. Given any input PDF, the skill produces a complete review manifest without crashing, and correctly reports checks it could not run.
2. Zero semantic changes are ever applied without explicit user approval (auditable in the change log).
3. Every applied change is revertible, and re-running analysis after application shows the expected delta.
4. The skill's live-verification behavior is demonstrated for at least one date-dependent claim.
5. A Library staff reviewer can work through the manifest without reading raw tag structures.
6. `THIRD-PARTY-NOTICES.md` and pinned provenance are complete for every component the skill uses.

## 12. Milestones

1. M1 (this document): PRD drafted; awaiting review.
2. M2: Evaluation pass complete; tooling table finalized; Tier 1 scope confirmed.
3. M3: Skill v0 - analyze-only + review manifest (no modification). This is the safest first increment and immediately useful.
4. M4: Tier 1 auto-apply with change log and revert.
5. M5: Tier 2 proposal queues with per-item approval.
6. M6: Fresh-session testing complete; human participant test complete; attribution files complete; v1.
7. M7 (post-B-testing): Synthesize effective-response patterns observed in test transcripts into response templates for the skill - approval requests, question batching format, decline handling, plain-language explanations of rules - so the strongest observed phrasings become reusable skill guidance (decided 2026-12-08; delivered 2026-12-10 as `skill/references/response-templates.md` in the M8 build).
8. M8: User experience and efficiency round (added 2026-12-10): implement section 14 requirements (F7-F9) and the dependency-install mode, then re-run the manual test on a fresh document and compare exchange count and human review time against test 1.

## 13. Open Questions (resolved 2026-12-08)

1. Apply-mechanism: capability probe completed (research/capability-probe-2026-12-08.md). pypdf reads the full tag tree and writes metadata/language with the structure tree intact; in-place structural tag editing remains unproven and goes to the full M2 evaluation pass (pikepdf, regeneration, Acrobat handoff paths). Tier 1 is implementable now for metadata/language only.
2. Reading-order presentation: Markdown list first (decided). Visual overlay is a likely future feature if the groundwork proves functional.
3. OCR quality threshold: attempt to derive the threshold through automated testing. Add OCR-quality test cases to the evaluation corpus (scanned items at varying quality levels); measure structure-proposal accuracy against the text layer and set the ask-first threshold from observed failure modes.
4. Batch scope: single document first (decided). Batch processing is a wrapper once the single flow is solid.
5. Forms: deferred to future rounds (decided). Analysis of form fields stays in the checklist; application of form fixes is out of scope for now, with the Acrobat path in the manifest.

## 14. Round 2 Requirements: User Experience and Tool Efficiency (added 2026-12-10)

Source: manual user test 1 (`testing/manual-testing/`, 2026-12-10). Tool time was never the bottleneck (~8 s across the whole run); human attention was. These requirements target the human path.

### F7. Plain-language response layer

Finding: user-facing messages used implementation vocabulary without context (Tier 1/Tier 2, `/Tabs S`, `DisplayDocTitle`, veraPDF rule/check counts, "artifact"), and the 660-failed-checks number read as alarming without a baseline for scale.

Requirements:

- User-facing tier names with the internal tier in parentheses: "automatic fixes (Tier 1)", "proposals for your approval (Tier 2)", "questions I need you to answer (Tier 3)".
- Each approval request describes what changes in one plain sentence per change family, not per field name.
- Checker output is translated: lead with what a screen reader would experience ("screen readers cannot tell what this figure shows"), keep raw veraPDF counts as secondary detail.
- The manifest file keeps full technical detail; the chat carries the plain-language summary. Both remain artifacts.

### F8. In-harness review flow

Finding: completing the cycle required switching between the harness, the 163-line manifest file, and multiple PDF versions. Approving the 21 link descriptions required cross-referencing the numbered proposals against a separate link table. Goal: the user gets through the full workflow inside the harness, or harness plus the PDF open side-by-side, with the manifest file as the durable record rather than the primary review surface.

Requirements:

- Chat presents numbered proposals for per-item or batch approval ("approve all", "approve 2, 4-6") and tracks which decisions remain after each round.
- Link descriptions are approved in the same view as the proposals that reference them, not in a separate table.
- When drafting alt text, show the extracted figure image in the chat next to the draft so visual judgment happens in place.
- Reading-order proposals stay ordered lists with page references; the visual overlay remains a future feature (section 13, question 2).
- Each exchange states the file the user would open in Acrobat to see the current state, so version confusion is eliminated.

### F9. Tagging pipeline efficiency and anticipation

Finding: the reading-order variant comparison happened after Tier 1 was already applied to the default-order output, forcing a second tagging run, a second semantic JSON pass, and a Tier 1 re-apply (four engine invocations total where two would do). Placeholder alt values ("image 1", "Annotation") surfaced as discoveries after tagging, though the engine always emits them. The engine's header/footer artifact behavior and its treatment of publication labels ("News & views") were only characterized after the fact.

Requirements:

- Reading-order variant comparison and base selection happen before any metadata application: one tagging pass, one semantic pass, one Tier 1 apply.
- The skill pre-briefs the user that tag review will include replacing engine placeholders for figures and links.
- During tag review, the skill verifies engine behaviors that determine user decisions (header/footer artifact marking, heading promotion of section labels) and presents them as anticipated items, not post-hoc surprises.
- Final verification adds a rendered-page check (before/after page renders) so reading-order and visual claims rest on rendered evidence, not structure alone.

### Dependency installation mode (added 2026-12-10)

Requirement: a first-class "install dependencies" mode (trigger: user asks to install or check dependencies). Flow: detect availability of every component; present a plain-language table (component, what it does, installed or not, what unlocks); get one approval; run the pinned, reviewed install recipe (`references/installing-dependencies.md` + script encoding the verified 2026-12-10 macOS recipe: openjdk@21, dedicated venv, opendataloader-pdf 2.4.4); verify each component with a real command, including a tagging smoke test; fall back to manual walkthrough with official URLs for anything that fails. Never silently modify PATH or shell profiles. Document uninstall. Windows remains untested and stated as such. (Delivered 2026-12-10: `skill/references/installing-dependencies.md` + `skill/scripts/install-dependencies.sh` with `--check`/`--install`/`--verify`; check and verify incl. smoke test exercised on this machine.)

### Open Questions for M8 (2026-12-10)

1. Reading-order variant generalization: `--reading-order off` beat the default on the manual-test specimen, but this could be Springer-layout-specific. Resolve during M8 by comparing variants on one or two additional corpus specimens before deciding whether variant comparison always runs or is conditional. (Resolved 2026-12-10: probed on a second, single-column specimen (Shah Z 120726); variants tied and both matched the visible flow. Decision: variant comparison always runs; on a tie, keep the default. See `research/probe-reading-order-variants-2026-12-10.md`.)
2. In-chat figure display: showing the extracted figure image beside the alt-text draft in the harness needs a feasibility check during M8; if embedding fails, fall back to a cropped page render of the figure region. (Resolved 2026-12-10: validated in manual test 2; a cropped figure render worked well. Multi-image batching rule implemented; contact sheet for very large figure sets remains open.)
3. M8 build order: dependency-install mode first (unblocks new users and staff testing) or F7/F8/F9 first (improves the existing flow). Both are required before the M8 re-test. (Resolved 2026-12-10: F7/F8/F9 first, then retest; dependency-install mode follows.)

### Decisions from Manual Test 2 (2026-12-10)

1. **Default to action.** "Improve", "remediate", and similar requests start the full cycle immediately: automatic fixes and the tagging run proceed without a separate permission gate (announced, stoppable, never silent); analysis-only happens on "analyze", "check", "review", or explicit request. The run-mode question survives only for genuinely ambiguous requests.
2. **Recommendations are proposals.** Any judgment with a grounded recommendation is a numbered proposal marked "(recommended)" and included in "approve all". The questions section is only for judgments with no grounded recommendation (unverifiable identity mappings, facts outside the document).
3. **Second-person, ability-neutral language.** "Your review", "your decisions", never "human review" in user-facing text, and never sight metaphors ("human eyes") in an accessibility tool.
4. **Disclaimer cadence.** The non-compliance statement appears once per run in the opening message; turn endings state the user's next steps (file to open, what still needs their review).
5. **Figure-image pattern validated** for alt-text review. Multi-image documents need a batching rule (implemented in response-templates: about five proposals per message with a running decision count); whether very large figure sets need a contact sheet remains open.
