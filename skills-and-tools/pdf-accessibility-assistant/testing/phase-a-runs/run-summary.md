# Phase A Run Summary (2026-12-08)

## Result: 8 of 8 sessions PASS (A1, A2, A3, A4 superseded by A4-v2, A5, A6, B6 dry run; one pass-with-finding, one pass-with-scenario-note)

The skill's degraded-but-honest path works as designed. Every session: stated the non-claims, worked on a copy while preserving the original, reported missing tools as "not run" with install links, produced complete review manifests, applied nothing semantic without approval, and escalated uncertainty to questions rather than inventing content.

## Findings and recommended skill changes

1. **Grounding definition (A3):** sessions grounded alt-text drafts partly via direct visual inspection of extracted figure images. This is valuable behavior the skill's grounding list does not name. Recommendation: add "direct visual inspection of extracted images" to the Tier 2 grounding definition in SKILL.md and the tiering reference, keeping the AI-draft labeling requirement.
2. **Per-item draft labels (A3):** the AI-draft label was applied as a section-level blanket. Recommendation: require the label on each proposal row for scan-ability.
3. **RESOLVED (2026-12-08):** A4 specimen replaced with 239266096.pdf per user decision; protocol card updated. A new end-to-end scenario B6 ("produce an improved PDF") was also added to Phase B.
4. **Research library correction (A6):** UC policy date (April 24, 2026) is earlier than the federal date; added to the research library with live-source context.
5. **Session mechanics:** `codex exec` was unavailable (its stored API key is invalid; `codex login` re-auth needed). Delegated child agents were used as the equivalent fresh-session mechanism per the protocol. CLI re-auth is a user-side action if command-line sessions are wanted later.
6. **RESOLVED (2026-12-08):** MarkInfo/Marked tiering rule ADOPTED per user decision - tagged-claim metadata is Tier 1 only when the tree has meaningful structure below /Document; otherwise Tier 3. Implemented in skill/references/tiering-and-manifest.md with a plain-language requirement and example phrasing, and enforced by the promoted apply_tier1.py script (tested: refuses with exit 2 and a plain-language reason). Future round (post-B): synthesize effective responses into response templates for the skill (PRD milestone M7).

## Environment

- Delegated fresh sessions (5): A1 (357s), A2 (222s), A3 (433s), A4 (30s), A6 (70s).
- All artifacts under `testing/phase-a-runs/<scenario>/`; prompt files preserved; child-thread transcripts remain attached to each delegated thread.

## Next

1. Apply skill change recommendations 1-2 (small edits).
2. User-side: install veraPDF per README to unlock Phase B (B1-B3); provide a scanned specimen for B4.
3. Human participant test after Phase B.
