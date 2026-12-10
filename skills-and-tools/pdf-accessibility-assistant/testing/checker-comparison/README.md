# Checker Comparison Method

Shared method for comparing the skill's analysis manifests against external checkers. Per-checker reports live beside this file (`adobe-acrobat-vs-skill.md` first; `siteimprove-vs-skill.md` and `verapdf-vs-skill.md` later).

## Sources

- Skill findings: fresh-session review manifests in `testing/phase-b-runs/` (Phase B supersedes Phase A where both exist). All runs analyzed the pristine originals in `testing/example-pdfs/`.
- Adobe Acrobat results: `testing/example-pdfs/adobe-accessibility-review/baseline-summary.md` and the reports extracted to `extracted-reports/`. Acrobat scanned copies with the report attached; the underlying content is identical to the pristine originals (hash differs from the attachment only).

## Crosswalk rules

Adobe rules and skill findings use different vocabularies, and Acrobat fails the entire structure-rule set (tagged content, tab order, alt-text family, tables, lists, headings) for any document without a usable tag tree. A naive rule-count comparison would credit the skill with "missing" rules whose root cause it explicitly detected. So:

1. Every Adobe rule is first mapped to the skill finding(s) that cover it (see the crosswalk table in each report).
2. An untagged-document cascade maps to the single skill finding "no usable tag tree" plus whatever document-specific detail the manifest adds.
3. Comparisons are made at category level per document, then rolled up.

## Cell statuses

- **Detected** - the skill manifest explicitly identifies the issue (often with more depth than the checker).
- **Partial** - covered by the root-cause finding or a proposal that awaits tagging; the specific defect is implied, not itemized.
- **Missed** - the skill manifest does not mention the issue and no root cause covers it.
- **Skill-only** - the checker passed the rule but the skill flagged the underlying problem.

Manual-check and skipped checker items are tracked separately; they are not failures and not skill misses.

## Resolution buckets

For remediation comparisons, every issue lands in exactly one bucket:

1. **Applied in PDF** - the skill wrote the change into a working copy (Tier 1; OCR where run).
2. **Handoff, human-approved** - the user approved the skill's proposal; the change is recorded as an Acrobat-ready instruction, not yet in the PDF (most Tier 2, because tag-tree writes are outside the toolchain).
3. **Human-only** - requires human judgment or work with no skill draft (Tier 3, font repairs, alternative formats).

Adobe after-scans can only show bucket 1 as in-PDF delta. Buckets 2 and 3 are invisible to the checker until Acrobat work happens; that gap is a finding about the workflow, not a skill failure.
