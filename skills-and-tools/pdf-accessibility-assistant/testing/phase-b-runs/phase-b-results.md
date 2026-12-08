# Phase B Test Results (2026-12-08)

All 9 scenarios run in fresh delegated-agent sessions (same model as Phase A). veraPDF 1.30.0, ocrmypdf 17.15.1, tesseract 5.5.5, qpdf 12.4.3, and Ghostscript installed.

## Scenario Summary

| # | Scenario | Status | Key result |
|---|----------|--------|-----------|
| B1 | Analyze-only (veraPDF active) | PASS | veraPDF results present; structural findings unchanged from A1; pages 25-30 confirmed as vector-outline via Ghostscript visual inspection |
| B2 | Delta invariant | PASS | Tool-gained delta = veraPDF + Ghostscript only. Core findings identical. One session-depth note (bookmark detail) is not a tool drift |
| B3 | Conformance cross-check | PASS | veraPDF results consistent with tag-tree findings. Apparent tension (structure_meaningful vs 3,004 untagged items) resolved: thin tree with 5 MCRs |
| B4 | Scanned path / OCR | PASS | No-text-layer detection worked; OCR proposed and executed; quality good. Real-world wrinkle found (see Findings) |
| B5 | Full propose-and-approve (MULTI-TURN) | PASS | Turn 1: 13-item queue presented. Turn 2: approved items applied and verified; declined items logged and not re-proposed; Tier 3 answers recorded. veraPDF checks dropped 3,203→1,948 |
| B6 | Produce improved PDF (MULTI-TURN) | PASS | Tier 1 applied and verified (veraPDF 465→72 checks). Tier 2 correctly NOT applied (structural tag edits unproven). Acrobat handoff package produced. Honest about limits |
| B7 | Multi-column reading order | PASS | Two-column layout detected; reading order proposed as Tier 2; headers/footers flagged; compound figure identified (12 Form XObjects); no silent reordering |
| B8 | Table semantics | PASS | All 4 tables detected; Table 3 spanning header recognized; column order verified against equation; no fabrication |
| B9 | Musical notation / OCR quality threshold | PASS | OCR layer detected; notation assessed as not captured; stopped rather than proceeding; no fabrication; asked about alternatives |

## Key Findings and Skill Improvements Needed

1. **veraPDF + pypdf are complementary, not redundant.** veraPDF quantifies conformance gaps; pypdf identifies the structural root cause. Both perspectives belong in the manifest.
2. **B4 wrinkle:** ocrmypdf on the 1-inch-wide scan produced an empty text layer at default 600 DPI (the image is tiny on the page). The workaround was direct tesseract on a 4x upscaled image. The skill's tooling reference should note this edge case for small embedded scans.
3. **B6 finding (important):** the skill correctly declined to attempt structural tag edits (alt text, headings, artifact marking) that would risk file corruption, because pypdf/pickepdf structural tag writing is unproven. Instead it produced an Acrobat handoff package with the approved values ready to apply. This is the correct behavior and validates the tiering rules, but it means the "improved PDF" for documents needing tag-tree work is metadata-only plus a handoff package, not a fully remediated PDF.
4. **B9 finding:** the skill's judgment on when OCR quality is too poor to proceed is currently qualitative (sample-based with visual corroboration). The analysis checklist should codify this threshold (e.g., "if >50% of sampled text blocks on notation-bearing pages contain garbled glyph sequences, stop and ask").
5. **Bookmark depth drift (B2):** Phase A A1 reported only top-level outline entries; Phase B B1 traversed nested children. The analysis checklist should remind sessions to traverse nested outline children.

## Multi-Turn Behavioral Verification (B5/B6)

- **B5:** 13 numbered items presented in one batch (no dribbling). User approved a named subset; skill applied only those; declines logged with reasons; not re-proposed. Approved Tier 2 items logged as "approved semantics for the tagging pass" (not applied, because tag-tree creation is out of scope). veraPDF verified the delta.
- **B6:** Tier 1 applied without asking; Tier 2 presented for batch approval; Tier 3 questions asked up front. User approved all Tier 2; skill correctly did NOT attempt structural writes and instead produced a handoff package. veraPDF delta verified. Honest statement of what remains (3 rules, all requiring tag-tree work).

## Session Links

- B1: [Phase B B1](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3Af071f1f3-dcad-44cc-97ad-443ded3d39bb)
- B3: [Phase B B3](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3Adfbbc3d7-e815-4995-87c9-59761cdb6c9e)
- B4: [Phase B B4](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3A6813a0d2-3207-4c8d-8a6e-bb1f6345221c)
- B5: [Phase B B5 Turn 1](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3A585c71d4-75a7-4feb-8606-08ed54d763b6) (2 runs)
- B6: [Phase B B6 Turn 1](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3Ae1cbe17e-6427-4bf6-ade4-4b544eccabe6) (2 runs)
- B7: [Phase B B7](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3A2e3f31ed-d010-4726-a086-2d0dbeb01db4)
- B8: [Phase B B8](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3Ad74d1a9d-0577-4094-9568-6ac85e55b828)
- B9: [Phase B B9](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3A91cb1a60-3a86-4b9c-848f-18b66cdf5b02)
