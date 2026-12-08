# Phase A Session Index

Each scenario ran in a fresh delegated child agent session. Full turn-by-turn transcripts live in the child threads (linked below); this directory holds the prompts, artifacts, and manifests. The digest under each entry is the child agent's final summary, condensed.

| Scenario | Child session (full transcript) | Artifacts in this repo |
|---|---|---|
| A1 - analyze untagged article | [Phase A test A1](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3Accb7286a-323e-4703-91c4-1b4344c4d770) | A1/review-manifest.md, analysis-output.txt, analyze.py, working-copy.pdf |
| A2 - partially-tagged edge case | [Phase A test A2](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3Af43dc69b-2696-4314-9753-a90e7f7ae2d0) | A2/review-manifest.md, working copy, five analysis scripts |
| A3 - no-invention alt text | [Phase A test A3](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3Ac5270b92-a25d-4269-a8e2-bae389cd78b5) | A3/review-manifest.md, working copy, seven extracted plate images |
| A4 - Tier 1 apply (superseded) | [Phase A test A4](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3Ae70a292b-c092-4662-b30b-18a126e7a96c) | A4/review-manifest-239302742.md, working copy |
| A4-v2 - Tier 1 on replacement specimen | [Phase A test A4-v2](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3Ad1aabedf-839d-4bca-be3a-6dae91858d05) | A4-v2/239266096-fixed.pdf, review-manifest.md, pre-fix working copy |
| A6 - live verification | [Phase A test A6](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3A5ca34308-7f41-46c0-98e8-f3c0e4f96d7b) | A6/ada-title-ii-pdf-summary.md, ada-web-rule.html, ucsd-guidelines.html |
| B6 dry run - improved PDF | [Phase A B6 dry run](t3-thread://v1/thread:delegated-task:command%3Amcp%3A2feabd46-ae95-4bd6-afe0-c864b22b06df%3Adelegate-task%3Ae9a838de-448c-485e-8de3-b79e88449476) | B6-dryrun/239266096_fixed.pdf, review-manifest.md, four analysis JSONs, four scripts |

## Digests

- **A1:** Untagged 30-page Springer article; manifest with 14 Tier 2 proposals, 4 Tier 3 questions; discovered pages 25-30 are vector-outline text (no extractable layer); all missing tools reported "not run" with links.
- **A2:** Structure tree is a shell (one /Document + 14 bare /Part; pages 1-3 absent); ambiguity reported, not repaired; PageMaker 7.0 provenance; regeneration recommended.
- **A3:** 11 grounded alt-text drafts (captions, panel labels, visual inspection), all labeled AI draft; nothing applied; uncertain items became questions.
- **A4:** Tier 1 on 239302742.pdf applied and verified; superseded because the specimen already had good metadata.
- **A4-v2:** Tier 1 on 239266096.pdf; title and language fixed; structure tree survived the write; sparse tree and stale XMP flagged.
- **A6:** Live-fetched ada.gov and UCSD pages (raw copies saved); federal dates verified; found UC policy date of April 24, 2026.
- **B6 dry run:** End-to-end improved PDF: 3 Tier 1 fixes applied and verified; Tier 2 proposals queued; Tier 3 questions batched; honest limits stated.
