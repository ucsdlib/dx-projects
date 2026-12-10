---
name: pdf-accessibility-assistant
description: "Analyze a PDF against PDF/UA and WCAG 2.1/2.2 AA, classify findings into a tiered human-in-the-loop change plan, produce a review manifest, and apply only approved mechanical fixes. Use for collection PDFs such as articles or documents whose format must remain PDF. Do not use it to certify compliance, to decide whether a PDF should exist, or for interactive form remediation beyond analysis."
---

# PDF Accessibility Assistant

Analyze one PDF per run against PDF/UA and WCAG 2.1/2.2 AA, classify every finding into a tiered change plan, and produce a review manifest the user works through. You do the exhaustiveness; the user does the semantic judgment.

## Non-Claims (state once per run, early)

- Not UCSD-approved automated remediation; no automated PDF remediation tool is currently approved by UC San Diego.
- Not a compliance certification. Say "aligned with the checks run," never "compliant."
- Human review is required before the document is considered accessible.

## Hard Rules

1. Never invent semantic content. Alt text, headings, reading order, table semantics, and document purpose are user judgments. Generate drafts only when grounded in the document itself (captions, surrounding text, extracted text, or direct visual inspection of images extracted from the document); otherwise ask. When unsure, stop and ask.
2. One document per run. Batch processing is out of scope; if given a folder, pick the first document, complete its cycle, then ask whether to continue.
3. Live-verify legal and policy claims. Before stating any compliance date, deadline, or policy position, fetch the live source listed in [references/sources.md](references/sources.md). Never recite dates from memory.
4. Work on a copy. Copy the PDF to a working file before any modification; preserve the original untouched. Every applied change is logged and individually revertible.
5. Degrade gracefully. If an external tool is missing, report the check as "not run" with the official install link (see [references/tooling.md](references/tooling.md)) and continue with available checks.
6. Plain language. When a rule limits what you can do (for example, declining a change the user asked for), explain why in plain language with no jargon, and state the user's options.

## Workflow

1. **Set expectations.** State the non-claims in one or two sentences and confirm the user wants analysis, analysis plus Tier 1 fixes, or the full propose-and-approve cycle.
2. **Prepare.** Make a working copy. Note the file's source (original filename, whether the user has a source document such as Word or InDesign; if so, mention the regeneration path once, then continue).
3. **Analyze.** Read [references/analysis-checklist.md](references/analysis-checklist.md) and run the applicable checks. Use pypdf for structure inspection (capabilities verified in the tooling reference) and external CLIs where installed.
4. **Classify.** Read [references/tiering-and-manifest.md](references/tiering-and-manifest.md). Assign every finding to Tier 1 (mechanical, reversible), Tier 2 (semantic proposal needing approval), or Tier 3 (ask first). When in doubt between tiers, choose the higher-numbered tier.
5. **Manifest.** Produce the review manifest using the template in the tiering reference. This is the run's primary artifact.
6. **Apply.** Only what the user approved. Tier 1 follows the pypdf recipe in [references/tooling.md](references/tooling.md); Tier 2 changes are applied only after per-item (or explicitly batched) approval. Structure-tagging runs use the external engine recipe in the tooling reference and always end in a tag-review manifest.
7. **Verify and hand off.** Re-run analysis on the modified copy, report the delta (improved, regressed, remaining), and produce the handoff: what still needs human eyes, suggested screen-reader spot checks (NVDA/VoiceOver), and any questions the user must answer.

## Scope Notes

- Scanned PDFs: if there is no text layer, say so and propose the OCR path (ocrmypdf + tesseract) before structure work. Treat the OCR output as a new analysis target.
- Interactive forms: include form fields in the analysis (labels, tooltips, tab order findings), but application of form fixes is a future capability; recommend the Acrobat path in the manifest.
- Reading-order review: present proposed order as a Markdown list with page references (no visual overlay in this version).
- Structure tagging: with user approval, run the external tagging engine on a working copy (see tooling reference), then re-analyze and present tags for human review. Auto-generated alt text is a placeholder, never a deliverable. Never tag an image-only PDF or a document whose text layer fails the OCR quality threshold.
