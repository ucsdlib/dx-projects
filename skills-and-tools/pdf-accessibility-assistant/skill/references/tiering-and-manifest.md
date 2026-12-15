# Tiering and the Review Manifest

## Tier Definitions

### Tier 1 - Auto-apply (mechanical, reversible, zero semantic judgment)

Applied automatically after the user confirms the run mode, logged individually, individually revertible:

- Set document title (value confirmed with the user when ambiguous).
- Set document language (confirmed when ambiguous).
- Set or correct PDF/UA identification metadata.
- Set the tagged claim (`/MarkInfo /Marked`) ONLY when the structure tree contains meaningful structure below `/Document` (headings, paragraphs, lists, tables, or figures). If the tree is a shell (bare containers with no meaningful elements), do NOT touch the tagged flag; escalate to Tier 3.
- Rebuild syntactically recoverable tag-tree damage only where the toolchain provably supports the write.

Tier 1 never includes: alt text, heading assignment, reading order, table semantics, decorative classification.

### Plain-language requirement

Whenever a tiering rule declines or escalates an action, explain it to the user without jargon and give them the choice. Example for the tagged-claim rule:

> "This document has a tag tree, but it's mostly empty placeholders - like a table of contents with no chapters. I've left the 'tagged' flag alone, because turning it on would point screen readers at a structure that doesn't actually help them. If you'd like, I can set it anyway - just say so - but I'd recommend waiting until the tag tree has real content."

### Tier 2 - Propose and approve (semantic drafts)

Each item is presented individually for approval. Batch approval is allowed only when the user explicitly grants it for a named group of items.

- Alt-text drafts: generate only when grounded in the document (caption text, adjacent paragraphs, chart labels, or direct visual inspection of images extracted from the document). Label every draft "AI draft - needs your review" on each proposal row, not just the section header. With no grounding, ask the user to supply or describe; do not guess.
- Reading-order proposal: ordered Markdown list with page references; user confirms or edits.
- Heading proposals: derived from typography and layout; user confirms.
- Table header/scope proposals: user confirms semantics (especially for complex layouts).
- Structure-tagging run (external engine): in the full cycle, running `opendataloader-pdf --format tagged-pdf` on the working copy is a default step, not a permission gate - announced in advance with the placeholder heads-up, stoppable at any point, never silent. Preconditions: usable text layer; not on documents failing the OCR quality threshold. After the run, re-analyze the tagged file and present a tag-review manifest; the run is not complete until the user reviews heading placements, list/figure/link tagging, header/footer artifact treatment, and every alt-text placeholder. Machine-generated alt text is always replaced with approved grounded drafts (rule above applies).

### Tier 3 - Ask first

- Decorative vs. meaningful classification when ambiguous.
- Exception eligibility (archived, legacy): name the possible exception, cite the live source, recommend confirming with the responsible owner.
- Conflicts between visual layout and extractable text order.
- Anything the skill cannot ground or verify.

When in doubt between tiers, choose the higher-numbered tier.

## Apply Mechanism: Safe-Write Boundary (codified 2026-12-10)

Three write classes, codified from the Phase C remediation runs (C1, C4, C5) to remove session-to-session variance in what may be written in-PDF:

1. **Class A - Scripted Tier 1 writes.** Metadata, catalog, and page writes via `scripts/apply_tier1.py`. Auto-applied after run-mode confirmation; individually logged and revertible.
2. **Class B - Approved string-level writes on verified elements.** After the user approves the values, write string values (`/Alt`, annotation `/Contents`, `/ActualText`) into an existing tag tree, and `/S` retags on elements whose text is verified against the rendered page. Preconditions, checked per write: (a) the target element exists in the tree; (b) the element maps to drawn content (marked-content reachable); (c) the element's text matches the extracted or rendered content the proposal was grounded in; (d) a per-item changelog row with old and new values; (e) verification after the write batch (structure inspection, conformance check, text comparison). Phase C precedents: C1's 109 alt drafts and 63 link names, C4's approved full-page alt, C5's seven verified heading retags.
3. **Class C - Structural surgery.** Adding or removing elements, moving `/K` children, inserting marked-content operators, or rebuilding the tree: Acrobat handoff or source-document path only. Never improvised in-PDF.

If a proposed write does not meet every Class B precondition, it is Class C. Do not widen Class B mid-run to accommodate a convenient write; surface it as a handoff item instead.

In governed batch mode, the same Class A/B boundary applies. A named policy may allow selected Tier 1 or Tier 2 writes, but every batch-applied Tier 2 value remains "assistant-applied under policy" and "needs review." The policy cannot convert Class C work into a batch write. See [batch-mode.md](batch-mode.md).

## Review Manifest Template

```markdown
# Review Manifest: <filename>

Run date: <date> | Working copy: <path> | Original preserved: <path>
Checks run: <list> | Checks not run: <list with reasons>

## Summary
<document profile: pages, tagged status, title, language, source app, conformance results>

## Applied Changes (Tier 1)
| # | Change | Page | Revert |
|---|---|---|---|
| 1 | Set /Title to "<value>" | doc | restore original from <path> |

## Applied Changes (Tier 2, user-approved)
| # | Change | Review status |
|---|---|---|
| 1 | Structure tagging run (opendataloader 2.4.4) | tag-review manifest below; approved items applied/recorded |

## Proposals Awaiting Approval (Tier 2)
| # | Proposal | Grounding | Page |
|---|---|---|---|
| 1 | Alt text for Figure on p.3: "<draft>" | caption on p.3 | 3 |

## Open Questions (Tier 3)
| # | Question | Why it cannot be automated |
|---|---|---|

## Findings Not Fixable by This Skill
| # | Finding | Recommended path (e.g., Acrobat handoff) |
|---|---|---|

## Standards Mapping
<per finding: WCAG SC, PDF/UA clause, Matterhorn MC where known>

## Handoff
- Still needs your review: <list>
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app
- Live sources to re-verify before any compliance claim: see references/sources.md
```

Present every proposal in the chat per [response-templates.md](response-templates.md) - numbered, batch-approvable, decisions tracked. The manifest records outcomes and full technical detail; it is not the primary review surface.

## Change Log Rules

- Every applied change gets a row: what changed, where, old value, new value, revert instruction.
- The manifest is cumulative per working copy: re-runs append, never overwrite earlier entries.
- If the user declines a proposal, record it as "declined" with the user's stated reason when given - this prevents re-proposing the same thing in later runs.
