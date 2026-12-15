# PRD: pdf-accessibility-assistant

Status: v0.4 development (2026-12-14). Grounded in [research/research-library.md](research/research-library.md); section references below point there. Open questions resolved 2026-12-08 (section 13); capability probe recorded in [research/capability-probe-2026-12-08.md](research/capability-probe-2026-12-08.md). Tool choices marked PROVISIONAL pending the full evaluation pass (research-library section 16). Section 15 records the figure-handling round based on the 2026-12-11 figure run and 2026-12-14 timing comparison. Section 16 defines and records the first implementation of governed batch/bulk remediation.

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

1. Analyzing a single PDF or a governed batch: conformance checks, tag inspection, structure extraction, metadata review. Batch requirements are defined in section 16; the interactive single-document flow remains the baseline.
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
6. Fully unattended delivery as accessible. Batch mode may apply explicitly policy-approved recommendations, but the result is always "assistant-improved and pending review," never "approved" or "compliant."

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
2. In interactive mode, zero semantic changes are applied without explicit user approval. In batch mode, zero semantic changes are applied outside the user's explicitly selected auto-approval policy. Every write remains auditable and pending post-run review.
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
9. M9: Batch/bulk remediation round (added 2026-12-14): implement section 16 requirements, beginning with a dry-run/rehearsal mode, conservative and best-effort autonomous policies, and recipient-facing accessibility notes, then pilot with ILL and Digital Collections specimens.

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

## 15. Round 3 Requirements: Scientific Figure Handling (added 2026-12-14)

Source: the 239302731 figure run and its time analysis (`testing/manual-testing/2026-12-11-239302731-figure-run/2026-12-11-239302731-figure-run-time-analysis.md`). The run had 111 `/Figure` nodes, but the expensive part was not 111 independent figures: page 4 had 51 fragments from one composite scientific figure and page 24 had 27 nodes representing one full-page graphical summary. Mapping geometry, creating crops, and drafting 110 values took 36 minutes. The skill needs to reason about visual units and figure families before drafting or presenting proposals.

### Evidence and standards alignment

- Well-Tagged PDF 1.0, section 8.2.5.28, treats a `Figure` as fixed-layout content intended to be consumed as a unit; it should enclose the content used to produce the final appearance and may contain substructures for graphics objects. This supports grouping engine fragments into a semantic visual unit before deciding what text alternatives are sufficient.
- Matterhorn 13-004 requires alternative or replacement text on `Figure` structure elements. The skill must satisfy that requirement for every retained `Figure` node without treating every fragment as though it were an independent scientific figure.
- A caption is evidence, not an automatic substitute for alternative text. It is sufficient only when it communicates the same essential information as the visual, including the relevant comparison, trend, or conclusion. A caption that names a figure but omits the visual's informational result is not sufficient by itself.

### Design model

| Term | Definition | Remediation consequence |
|---|---|---|
| Visual unit | The smallest complete illustration the document presents for interpretation (whole figure or labeled panel). | This is the primary unit for human review and alt-text drafting. |
| Fragment | An image, marked-content rectangle, or engine `/Figure` node that represents part of a visual unit. | It inherits grounding from its visual unit and receives a concise role-specific description; it is not independently invented as a new figure. |
| Figure family | A repeated or related visual pattern sharing presentation, purpose, or informational role (for example, data graphs, maps, photographs, diagrams, or supporting indicators). Domain terms are metadata, not core categories. | One template plus visual-unit-specific labels can ground many fragments efficiently and consistently. |
| Group | One or more fragments mapped to a visual unit or family. | One proposal may cover the group; the manifest records every affected node ID. |

### F10. Figure inventory and generalized grouping

- Before alt-text drafting, build a persistent figure inventory for every `/Figure` node: page, node key, current `/Alt`, parent path, marked-content IDs, geometry, page caption text, nearest visible labels, and a rendered crop reference.
- Derive candidate groups from all available evidence: caption proximity, repeated visible labels, geometry, parent tree containment, image statistics, and direct visual inspection. Do not rely on page order or the node count alone.
- Classify every group on three orthogonal axes. These are roles, not document-type assumptions:
  1. **Structural role:** whole visual, composite visual, component of a composite, inset/detail, legend or label, logo or navigation graphic, decorative or artifact, unresolved.
  2. **Content family:** an extensible vocabulary such as data graph, diagram, map, photograph, illustration, icon, text-as-image, mixed, or unknown. Subject-matter vocabulary (for example, immunoblot, floor plan, seating chart, molecular model, or process diagram) is added as document-specific metadata, not baked into the core model.
  3. **Informational relationship:** primary information, supporting context, repeated series member, comparison/control, navigation or identity, decorative, or unresolved.
- The core classifier must generalize across collection PDFs: books, maps, newspapers, pamphlets, archival scans, catalogs, posters, and scholarly articles. Domain labels help wording and grouping, but they never determine the skill's structure or review model.
- Record confidence and the evidence used for each grouping. When evidence is balanced, leave the group unresolved and route it to Tier 3 rather than forcing a guess.
- The inventory and grouping are proposals, not structural writes. They do not widen the safe-write boundary.

### F11. Alt-text sufficiency strategy

- Use a caption-first strategy. Before drafting new text, associate each visual unit with its printed caption and evaluate whether that caption is already a sufficient principal alternative. If it is, reuse or lightly clean the caption; do not replace a good caption with a weaker paraphrase.
- If the caption is insufficient, treat it as the base and add only the missing essential information grounded in visible text, surrounding document text, or direct visual inspection. Draft at the visual-unit level, not the engine-fragment level; prefer one grounded whole-figure description, then panel-level descriptions for panels that convey distinct essential information.
- Sufficiency is judged by whether the alternative conveys the same essential information as the visual, including the relevant comparison, trend, action, location, identity, or interpretation. It is not judged by caption length, formal figure numbering, or the presence of the word "figure."
- A caption that only names or locates a visual is insufficient by itself. A caption that names the visual and states its key finding or information can be sufficient; the inventory should mark whether the candidate is sufficient, needs supplementation, or requires user judgment.
- For a composite figure with distinct panels, propose panel-level descriptions. Do not create a separate semantic proposal for every internal image fragment unless the fragment is genuinely meaningful on its own.
- For repeated series members and supporting components, use a family template with visible conditions, labels, and the visual reference. Example shape: "Scale bar for the site map on page 2" or "Direct Blue loading control for the Fig. 2b NAM comparison." The wording is a draft and must be reviewed.
- When a fragment carries no visible identifier and cannot be tied to a specific panel from document evidence, say so explicitly in the draft or review note. Never assign an antibody, treatment, or result by pattern matching alone.
- A description that says only "cropped part of Figure 2" is a placeholder, not a sufficient alternative. It may be acceptable only as a deliberately concise child-fragment description when the whole visual unit has a complete alternative, and the manifest must disclose that tradeoff.

### F12. Fragmented-tree fallback and structural handoff

- The ideal PDF structure has one `Figure` per visual unit, with nested child elements only when they carry distinct semantic value. The current external tagger may emit many fragment nodes instead, and moving or deleting `/K` children remains Class C structural surgery.
- For the in-place path, preserve the existing tree and use Class B string writes. Map approved group descriptions to all affected `/Figure` nodes. Keep concise role-specific descriptions on child fragments to avoid repetitive, misleading crop-level prose.
- For a page like the full-page graphical summary, present the structural limitation in the review: the safe in-place path can fill every `Figure` with grounded text, but regrouping the visual as one figure belongs in the Acrobat handoff or source-document path.
- Record whether the delivered file is (a) the best in-place remediation, (b) an Acrobat-ready structural-handoff candidate, or (c) better regenerated from source. Do not imply that filling fragmented tags makes the ideal structure.

### F13. Grouped review experience

- Present about five proposals per message, grouped by figure family or visual unit, not one proposal per fragment. Show the representative crop, contact sheet, or page render needed to judge the group.
- State which node IDs a proposal covers in the manifest; the chat needs the human-readable group name and affected figure/panel range, not raw IDs.
- Approval applies to the named group and its mapped nodes. Partial overrides ("change panel d only") are allowed and logged.
- Track decisions as groups, not raw fragments. For the 239302731 regression, page 4 should be reviewable as labeled panels and related visual families rather than 51 separate decisions, and page 24 should be reviewable as the graphical summary plus its structural caveat.
- Provide a "high-confidence" and "needs your judgment" split. High-confidence items may be batch-approved; unresolved groups remain individually reviewable.

### F14. Reusable artifacts and runs

- Persist the figure inventory, grouped alt-text map, crop references, contact sheets, and proposed group decisions in the run directory as working artifacts.
- If a run resumes or the user asks to revise descriptions, reuse the existing geometry and grouping. Do not recalculate or re-render from scratch unless the PDF version changed.
- The skill should offer to save the figure inventory as an intermediate deliverable before drafting begins. This lets the user validate the grouping before 100+ writes are proposed.

### F15. Verification

- After application, verify that every retained `Figure` node has non-placeholder alternative text, that the page text is unchanged, and that PDF/UA validation still reports the expected result.
- Verify one representative rendered crop or page per approved group rather than requiring re-inspection of every fragment. Preserve all crops for audit.
- For grouped child fragments, verify that the whole-unit description appears in the appropriate node and that child descriptions do not invent facts absent from the caption, visible labels, page text, or visual inspection.
- The handoff must name remaining structural work, the Acrobat file to open, and the groups whose specificity still depends on user judgment.

### Tooling approach

Use the existing local stack first: pypdf/pikepdf for structure and geometry, Ghostscript for page renders, ImageMagick for crops and contact sheets, opendataloader for the tagging baseline and optional layout JSON, and the harness model for grounded visual inspection. No new dependency is required for the first implementation. (Delivered 2026-12-14: `skill/scripts/figure_inventory.py` plus `skill/references/figures.md` implement the inventory and workflow guidance. The script is deliberately not a classifier; grouping and drafting remain human-reviewed semantic steps.)

### Timed comparison protocol (added 2026-12-14)

Baseline: the 2026-12-11 run on `239302731.pdf` took 13m 03s for initial analysis/tagging, 10m 54s for applying approved changes, and 36m 22s for the figure pass (60m 19s total). The figure pass mapped and drafted 110 remaining fragment descriptions.

Comparison run: use a fresh, no-context session with the same specimen and prompt, `$pdf-accessibility-assistant Please improve 239302731.pdf`, and accept all recommended changes in the same way as the baseline. Record turn elapsed time by phase, number of semantic proposals, figure-node inventory and geometry resolution, grouped decision count, conformance result, and whether artifacts were reused. Primary success signal is reduced figure-pass and total working time without a loss of grounded specificity or review auditability.

### Timed comparison result (2026-12-14)

The comparison was run in a fresh no-context thread using the exact prompt above. It used the same source PDF and recommended-change approval posture as the baseline. The measured result was **26m 51s from the first working action through final verification**, including **3m 54s** when the thread sat at the review gate before the test harness sent the "approve all" message. The corresponding active processing time was **22m 57s**: approximately **16m 22s** to the grouped proposal gate and **6m 35s** to apply and verify the approved Tier 2 writes. Full evidence and artifacts are in `testing/manual-testing/2026-12-14-239302731-timing-run/2026-12-14-239302731-timing-analysis.md`.

| Aspect | Baseline (2026-12-11) | Improved run (2026-12-14) |
|---|---:|---:|
| Active work time | 60m 19s, excluding baseline review-gate gaps | 22m 57s, excluding new-run review-gate idle |
| Figure decision model | 110 raw fragment-level decisions | 12 visual units; 10 unit-level figure drafts |
| Approved application/verification | 36m 22s figure pass; separate 10m 54s apply pass | 6m 35s for all approved figure, heading, and link writes |
| Final figure/link coverage | 111 figure values and approved link values | 111 figure values and 102 link values; no placeholders |
| Content integrity | page-text and structure checks | page text byte-identical on all 30 pages |

The fresh session grouped the 111 `/Figure` nodes into 12 visual units, produced 10 unit-level figure drafts, retagged 38 false headings, and named 102 links. Final veraPDF PDF/UA-1 results were 102 passing rule groups and 4 documented handoff failures; page text remained byte-identical on all 30 pages. This is **33m 28s faster than the baseline wall-clock total** and **37m 22s faster on the active-processing comparison**.

The comparison also exposed a Tier 1 implementation gap: the shipped script had only title, language, and tagged-flag writes, while the documented Tier 1 set also included display-title, tab order, and PDF/UA identification. The fresh run compensated with ad-hoc writes and spent about 5.5 minutes diagnosing a veraPDF/XMP edge case. The defect was fixed immediately after the test: `apply_tier1.py` now performs the full documented Tier 1 set by default and inserts the PDF/UA ID as a separate RDF description before the source's existing XMP descriptions. On the specimen, that removes the PDF/UA-ID failure without triggering the positional parser issue. The comparison timing above therefore measures v0.3 as tested, not the post-test Tier 1 patch. Methodologically, the 60m 19s baseline is active phase time and should be compared with the 22m 57s active processing result; 26m 51s is the new run's wall-clock figure and includes test-harness review-gate idle absent from the baseline metric.

### Evaluation and success criteria

1. Regression specimen: 239302731. The figure review must move from 110 raw fragment decisions to grouped visual-unit/family decisions while recording every affected node.
2. A reviewer can approve grouped page-4 panels and related visual families and the page-24 graphical summary without reading raw tag trees.
3. No `/Figure` node is delivered with a generic engine placeholder.
4. No group description invents labels, treatments, antibodies, trends, or conclusions that are absent from document evidence and visual grounding.
5. A rerun or revision reuses the persisted inventory instead of repeating the geometry and crop work.
6. The manifest clearly distinguishes in-place string remediation from needed structural grouping work.
7. The timed comparison uses the same specimen and approval posture as the baseline and records both total and figure-pass time.

## 16. Round 4 Requirements: Batch/Bulk Remediation (added 2026-12-14)

Source: the 2026-12-14 timing comparison and staff-workflow rationale. The improved interactive run took 22m 57s of active processing on the complex specimen; a collection of such documents is still a full working day or more. Staff also commonly run the harness in supervised modes, so per-document dependency prompts and review gates compound the cost. Batch mode is intended for overnight or between-session processing, followed by a prioritized review session. For ILL, staff may not have PDF-remediation expertise and may need to deliver an item before expert review, so the workflow must support one clearly bounded best-effort autonomous policy with truthful status reporting. Batch mode is not a new path to unreviewed compliance claims.

### Operating principles

1. **Interactive mode remains the baseline.** A prompt about one PDF continues to use the existing interactive workflow. Batch mode requires a folder, list, run manifest, or explicit statement that the target is a batch.
2. **Batch action is explicit; policy may come from a named workflow default.** A folder or list is treated as a batch. "Improve/process/remediate" starts a governed improve run; "analyze/check/rehearse" makes no changes. Use documented workflow defaults when one applies: best-effort for ILL, balanced for Digital Collections, and conservative for other workflows. If the action or workflow is ambiguous, ask or rehearse. Never silently invent a policy.
3. **Unattended safety over throughput.** A batch never pauses for dependency installation, per-item decisions, ambiguous policy choices, or missing grounding. It records the blocker, holds the item, and proceeds.
4. **No new write class.** Batch reuses the Class A/B boundary. An auto-approval policy may permit certain Class A or Class B writes; it cannot convert Class C surgery, ungrounded semantic text, or unverifiable structural changes into batch-eligible work.
5. **Policy approval is not person review.** Outputs distinguish "assistant-applied under the selected policy" from "reviewed and accepted by a person." Batch results are always "assistant-improved and pending review."
6. **Grounding does not relax at scale.** No invented alt text, headings, reading order, table semantics, conditions, identities, findings, or document purposes. Similar documents may reveal reusable presentation patterns, but every value must be grounded in the current PDF.
7. **Best effort means more disclosure, not less.** A more accessible file can be a meaningful improvement, but only when recipients are not led to believe it is fully accessible. Autonomous processing must be paired with status reporting and a route to request an alternative format.

### F16. Batch intake and run manifest

- Accept one of these inputs: a folder of PDFs, an explicit list of paths, or a structured run manifest (JSON or UTF-8 CSV). A manifest row should support, without requiring: item ID, source path, workflow name, collection or priority label, expected title, expected language, review priority, source-document path if known, and staff notes.
- Validate intake before work starts: duplicate paths, missing files, unreadable files, non-PDF files, duplicate item IDs, inaccessible output locations, and mutually conflicting manifest fields. Report rejected rows and continue with the valid set only if the user selected that behavior at invocation; otherwise stop before processing.
- Create one immutable run manifest for the batch. Record mode, policy, source path or folder definition, tool availability, time and document budget, run start/end, original checksum, output location, item status, and all artifact paths. Store source and output paths as unambiguous relative paths or absolute paths.
- Preserve every original. Each document is processed only through a working copy in a per-item run directory. Never write batch results in place.
- Do not create sensitive workflow records beyond what the task needs. For ILL, use a request or item identifier; do not copy patron names, addresses, account data, or communication text into the accessibility artifacts.

### F17. Preflight, eligibility screening, and dependency policy

- Run one batch preflight before processing: dependency availability, disk space, output permissions, Python version, checksum tooling, PDF validity, text-layer status, source-document awareness, and per-document analysis prerequisites. Do not install or update dependencies during a batch run.
- Missing optional tools degrade that check or capability honestly and continue. If a selected policy cannot be safely executed without a missing dependency, hold that document as "needs setup" with the exact dependency and effect, rather than silently running a weaker write path.
- Classify every document before writes: suitable for full processing; suitable for analysis/rehearsal only; needs OCR or OCR-quality judgment; needs setup; needs source-document regeneration; or quarantined. Record the reason.
- Screen each document for obvious batch blockers before expensive work: no usable text layer, damaged structure, encrypted or rights-restricted content, impossible output path, or a time cost that exceeds the budget. OCR remains a proposed, reviewed path in the first batch implementation.
- Screen text at the page level. A fully image-only PDF is held for OCR or source review. A hybrid document is classified as partial text: process usable pages and explicitly grounded OCR-independent proposals, but hold OCR-dependent proposals and report the affected pages.
- Dependency installation remains consent-based and interactive. Batch mode may print a setup report and a follow-up plan, but never launches an installer from an overnight run.

### F18. Batch modes and auto-approval policy engine

Batch has three explicit modes:

| Mode | Behavior | Output |
|---|---|---|
| **Batch analysis** | Read-only inventory, findings, document classification, and proposal plan. No document writes and no delivered improved copy. | Per-document findings and one batch summary. |
| **Batch rehearsal / dry run** | Full planning, including candidate tagging where appropriate. May create disposable candidate copies for evaluation, but applies no policy-eligible writes. | Per-document rehearsal manifest, expected write list, review queue, and blockers. |
| **Batch improve** | Sequential processing under the user's selected policy. Applies only policy-eligible Class A/B writes, verifies them, and preserves held items. | Per-document manifest, improved working copies, batch summary, and prioritized review queue. |

Auto-approval policies:

| Policy | Intent |
|---|---|
| **Analysis-only / rehearsal** | No applied changes. Suitable before the first production pilot or when dependencies are incomplete. |
| **Conservative** | Recommended first production policy. Auto-applies unambiguous Tier 1 writes and only the highest-confidence Class B writes: for example, a caption already judged sufficient as a visual unit alternative, or a link description directly grounded in the citation or URL. Holds supplemented alt text, reading order, table headers, unresolved figure groups, heading remapping when evidence conflicts, and all Tier 3 items. |
| **Balanced** | Extends the conservative allowlist to selected high-confidence, grounded drafts: supplemented visual-unit alternatives, heading placements verified against text and layout, and directly grounded link values. Still holds unresolved groups, ambiguous identities, table semantics, and conflicting reading order. |
| **Best-effort autonomous (caption fallback)** | Intended for time-sensitive document delivery when PDF-remediation expertise is unavailable before delivery. Produces the best safe candidate available and supports verified Class B string writes. When the two automatic reading-order variants disagree, best-effort may select the disclosed provisional `off` candidate and route the document to intensive review; conservative and balanced continue to hold it. When a visual description cannot be confidently completed, uses the printed caption as the alternative or, if no caption exists, an honest "Visual description unavailable" value with the reason recorded. Holds Class C structural surgery, ambiguous identities, weak OCR, and invented facts. Requires an accessibility status note for a potentially deliverable PDF and is designed for post-delivery audit rather than pre-delivery expert review. |
| **Custom** | A named, stored allowlist (JSON/YAML) that explicitly permits or holds categories. The skill shows its effect in the preflight summary. A custom policy may narrow or maintain eligibility; it never widens Class B beyond the safe-write boundary. |

- The policy is chosen once per batch. Manifest overrides may downgrade an item to held-for-review, but may not upgrade a document or proposal beyond the selected policy.
- Best-effort autonomous is one policy, not a family of submodes. Its single operating model is grounded work plus caption fallback plus disclosure. "Grounded-only" and "post-delivery audit" are constraints and reporting practices inside that policy, not separate user choices.
- A caption-fallback alternative is not an engine placeholder. It must be the actual printed caption when available, or an explicit honest unavailable statement when no caption or reliable grounding exists. In both cases the per-document report records why full description was not possible.
- Before the first write, batch improve emits a policy confirmation record: mode, policy, allowed change categories, estimated maximum writes, source/output locations, and the user's explicit invocation text. In a live interactive session this is a short preflight summary; in an unattended or scheduled run it is the recorded policy file.
- An eligible proposal must satisfy all of: target exists and is reachable; value is grounded in the current document; grouping is resolved or a conservative family rule applies; no conflict with rendered or extracted text; Class B preconditions pass; verification plan exists; and the item is not Tier 3. Any failure routes it to held-for-review.
- For untagged documents, compare the tagging engine's default and off reading-order variants from ordered JSON text blocks. Auto-select the default when they agree; auto-select off when disagreement is confined to multi-column pages. If disagreement touches a single-column or unknown-layout page, hold the item in conservative, balanced, and custom modes. In best-effort mode, use the off variant as a disclosed provisional candidate, record the reason and differing pages, and route the item to intensive review. A staff-supplied candidate may override automatic selection.
- Batch mode may auto-apply selected Tier 2 drafts, but those outputs remain "assistant-applied under policy" and "needs review." They do not become "approved" merely because the policy allowed them.

### F19. Sequential processing, resume, and time budget

- Process documents one at a time by default. Each item follows the stable sequence: validate, copy, analyze, inventory/group, tag if selected, draft, classify against policy, write, verify, report, checkpoint.
- Use priority, expected complexity, and workflow labels to set a practical order. Let a user request a document cap, wall-clock budget, or stop-by time. Record the planned order and the reason for any reordering.
- Stop cleanly at a checkpoint when the time or document budget is reached. Persist enough state to resume: completed item IDs, checksums, last completed phase, artifact paths, pending work, and the next queue position. Do not leave an unverified partial document represented as a deliverable.
- Resume from checkpoints rather than recomputing expensive work. Reuse figure inventories, grouping decisions, contact sheets, tool caches, and rehearsal results when source checksums and policy inputs are unchanged. A changed source checksum starts that document over.
- A failed item is quarantined and the batch continues. A crashed item is marked incomplete at the next resume, and its working copy is not treated as verified.
- If a single document exceeds its soft limit, finish the current safe phase, save a partial manifest and remaining-work list, and move on. The item is never counted as completed.

### F20. Verification, quarantine, and rollback

- After every write batch, verify at the document and change-family level: structure-tree inspection, conformance check where available, page-text comparison against the pre-write working copy, rendered-page or crop check for figure groups, and changelog completeness.
- Every applied change remains individually revertible through the existing Class A/B change-log model. The original checksum and a pristine copy remain available for the full run-retention period.
- If verification fails, quarantine the item and do not present it as delivery-eligible. Retain a verified intermediate or improved copy when one exists, label it explicitly as retained for intensive review, and preserve its failure evidence. Roll back the failed change group, or the document's writes when a safe group-level rollback cannot be isolated. If rollback itself fails, quarantine both the working copy and the affected report and say so in the batch summary.
- Do not deliver a document whose tagging produced placeholders, whose figure map has unresolved groups, whose writes lack grounding, or whose verification result is unknown. Those are held-for-review or quarantined.
- Preserve enough evidence for later audit: source checksum, policy version, proposal, grounding, applied value, affected node IDs, verification output, rendered references, rollback instructions, and tool versions.

### F21. Per-document reports, batch summary, and prioritized review

- Produce one per-document manifest in the existing review-manifest format, extended with batch fields: item ID, workflow, mode, policy, classification, assistant-applied changes, held proposals, blockers, verification results, review priority, and output paths.
- Produce one batch summary with: readiness-tier counts, counts by status and workflow, total elapsed processing time, top review priorities, common systemic findings, quarantined items, dependency/setup actions needed, and an ordered review queue. The summary is scannable and plain-language; detailed evidence stays in the per-document artifacts.
- Use exactly these readiness tiers to express expected review effort without certifying any item: **Light-check** for verified automated writes with no fallback, held proposal, provisional reading order, or OCR-dependent page; **Moderate** for mostly strong work with a caption fallback, held proposal, or OCR-dependent page; **Intensive review** for partial processing, provisional reading order, or a quarantined item with a retained improved copy; and **Blocked** when no usable improved PDF exists. Batch outputs remain a review work package, not a pass/fail gate.
- Every assistant-applied document is labeled "assistant-improved and pending review." Never label a batch result compliant, approved, or accessible. The batch summary cannot imply that only flagged items need review; it may identify the highest-priority review work within a set that remains pending until accepted by a reviewer.
- Generate a machine-readable review queue (CSV or JSON) with item ID, path, review reason, number of held proposals, severity, workflow, and suggested review action. A human-readable summary should reference the same item IDs.
- In best-effort autonomous mode, create one recipient-facing accessibility status note for every potentially deliverable document (completed, partially completed, or quarantined with a retained improved copy) as a plain-language artifact. It should say that the PDF received automated accessibility improvements but is not fully remediated or certified; list the principal improvements; list visual, structural, table, reading-order, or other content that remains incomplete or uncertain; disclose a provisional reading-order choice when present; explain how to request an alternative format; and provide the library contact. It should also provide a publisher accessibility contact when one is known or staff supplied one, and otherwise explain how to find the publisher's accessibility/contact page without inventing an address. This note is an artifact for staff to send; batch mode does not deliver email or files itself.
- Report systemic patterns once, with examples and affected item IDs. Use recurring patterns to improve future grouping, prompting, or intake configuration, but do not turn one collection's vocabulary into the skill's core categories.
- Batch mode produces artifacts for staff delivery; it does not send files, email patrons, or publish collection items. Outbound delivery remains a human or separately approved workflow action.

### F22. ILL and Digital Collections workflow support

**ILL day-batch**

- Intake is the day's accessible-format requests or a staff-curated list. The run processes overnight and leaves a morning review queue.
- Each report names the item/request ID, whether a reviewer must check it before delivery, the improved file to open, held semantic items, and any source-document or OCR path.
- The morning summary should support four actions: ready for reviewer acceptance, review before delivery, delivery-eligible with accessibility status note, and blocked or needs setup. It should not decide whether an ILL service exception applies or assign legal responsibility.
- For publisher-created source PDFs, the status note may acknowledge that the item arrived from the publisher and that the library applied automated improvements as an interim measure. It may provide both library and publisher routes for assistance or feedback, but it must not state or imply a legal determination that either party is responsible for full remediation.
- Retain only workflow fields needed to connect a PDF to its request; avoid patron-identifying data in the accessibility artifacts.

**Digital Collections pattern batch**

- Support prioritized groups of structurally or semantically similar items: one publication series, map set, pamphlet group, scanned book run, or collection of similarly produced articles.
- Start with rehearsal mode so staff can validate grouping, metadata conventions, figure-family templates, and review priorities before any auto-application.
- Reuse run artifacts within a collection where safe: page-geometry settings, figure-family templates, recurring caption patterns, and known artifact zones. Never reuse an item-specific description as fact for another item.
- Produce collection-level observations that help staff refine priorities and source-document strategy, without implying a whole collection has been reviewed.

### F23. Metrics, pilot plan, and success criteria

Track and report:

- active processing time per document and batch, compared with interactive timing;
- number of proposals auto-applied, held for review, quarantined, and declined by policy;
- review time to accept a batch summary and each prioritized document;
- verification pass/fail counts, rollback events, and causes;
- conformance deltas and checks not run;
- dependency/setup blockers;
- reviewer-correction rate for assistant-applied semantic drafts, sampled especially for visual units, links, and headings;
- false-confidence cases: values applied under policy that a reviewer would have held.

**Pilot.** Begin with rehearsal on 5-10 ILL documents and 5-10 Digital Collections documents chosen to include simple born-digital articles, complex scientific figures, and at least one scanned or archival item. Review the rehearsal first. For ILL, run the first production-style pilot with best-effort autonomous (caption fallback) and its accessibility status notes. For Digital Collections, use conservative or balanced mode and retain expert review. Expand only after rollback, recipient-note usability, and correction rates are understood. The 239302731 specimen remains the complex-figure regression case, but it is not the pilot corpus.

**Success criteria**

1. A folder can be processed from intake through per-document reports and a prioritized review queue without mid-run prompts.
2. No change is applied outside the selected policy and the existing Class A/B safe-write boundary.
3. Every applied value is grounded, auditable, revertible, and linked to its affected nodes or elements.
4. Batch results are consistently labeled "assistant-improved and pending review"; no output claims compliance or approval.
5. Missing dependencies, ambiguous grounding, failed verification, and time-budget stops produce clear holds rather than degraded silent writes.
6. Review effort shifts from making every decision to auditing a prioritized queue and accepting corrected documents.
7. Resume and rollback behaviors are demonstrated on an interrupted item and a failed verification item.
8. The conservative policy pilot shows lower total active processing time than interactive work without a rise in unverifiable or invented content.
9. Best-effort autonomous runs produce a recipient-facing status note that plainly states the file is not fully remediated or certified.

### Open questions for M9

1. What exact invocation phrasing or skill command syntax is most discoverable for staff while preventing accidental auto-approval?
2. Should scheduled overnight runs be supported through a harness scheduled task in the first release, or only a manually started run whose budget can span overnight?
3. What is the correct default retention period for originals, working copies, verification renders, and manifests in each workflow?
4. Can per-document time estimates be learned from figure count, page count, text-layer status, and prior runs accurately enough for daily batch planning?
5. How should the morning report balance one-line per-document review confirmation against a deeper spot-check protocol for high-risk items?
6. Which policy decisions, if any, may be safely delegated to a custom manifest row versus always requiring a named batch policy?

### Tooling approach and delivered scope (2026-12-14)

First implementation delivered in the skill:

- `skill/scripts/batch_intake.py`: read-only intake from a folder, text list, CSV, or JSON manifest; checksums, tool preflight, item classification, immutable batch manifest, and starter summary/queue.
- `skill/scripts/apply_batch_writes.py`: policy-checked Class B string writes for `/Alt`, `/ActualText`, and annotation `/Contents` on link annotations; grounding and confidence checks; reachable marked-content checks; temporary-file write; page-text, page-count, and structure-tree verification. Reading-order and table-header writes are not implemented in this first pass and remain held.
- `skill/scripts/batch_process.py`: one-item sequential processing with policy confirmation, checksum-based resume, Tier 1 application, figure inventory, explicitly supplied tagged candidates, best-effort caption fallback, verification, and per-item checkpointing.
- `skill/scripts/batch_tagging.py`: automatic generation and evidence-based selection of tagged candidates. It compares default and off reading-order JSON, selects only clear cases, and holds ambiguous layouts.
- `skill/scripts/batch_report.py`: aggregation into `batch-report.json`, `review-queue.csv`, `batch-summary.md`, and best-effort recipient-facing `accessibility-status-note.txt`.
- `skill/references/batch-mode.md`: staff-facing skill workflow, policy table, proposal schema, report semantics, and command examples.

Deferred beyond the first implementation: scheduled harness runs, unattended OCR, automatic conformance invocation inside `batch_process.py`, and fully automatic rollback tooling. Page-level partial-OCR handling and automatic reading-order selection for clear layouts are now delivered; ambiguous layouts remain held. These remain safety boundaries, not accidental gaps.
