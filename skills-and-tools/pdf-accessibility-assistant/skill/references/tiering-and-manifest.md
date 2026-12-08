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

- Alt-text drafts: generate only when grounded in the document (caption text, adjacent paragraphs, chart labels, or direct visual inspection of images extracted from the document). Label every draft "AI draft - human review required" on each proposal row, not just the section header. With no grounding, ask the user to supply or describe; do not guess.
- Reading-order proposal: ordered Markdown list with page references; user confirms or edits.
- Heading proposals: derived from typography and layout; user confirms.
- Table header/scope proposals: user confirms semantics (especially for complex layouts).

### Tier 3 - Ask first

- Decorative vs. meaningful classification when ambiguous.
- Exception eligibility (archived, legacy): name the possible exception, cite the live source, recommend confirming with the responsible owner.
- Conflicts between visual layout and extractable text order.
- Anything the skill cannot ground or verify.

When in doubt between tiers, choose the higher-numbered tier.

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
- Human review still required for: <list>
- Screen-reader spot checks: NVDA (Windows), VoiceOver (macOS); never certify from Preview.app
- Live sources to re-verify before any compliance claim: see references/sources.md
```

## Change Log Rules

- Every applied change gets a row: what changed, where, old value, new value, revert instruction.
- The manifest is cumulative per working copy: re-runs append, never overwrite earlier entries.
- If the user declines a proposal, record it as "declined" with the user's stated reason when given - this prevents re-proposing the same thing in later runs.
