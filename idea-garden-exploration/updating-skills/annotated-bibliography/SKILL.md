---
name: annotated-bibliography
description: Build faithful, source-backed research reading lists, landscapes, and annotated bibliographies. Use when the user asks for a reading list, annotated bibliography, literature review, comprehensive research, sources for or against a claim, or what research says about a topic.
---

The working product name is **Reading List**. The technical and compatibility name remains `annotated-bibliography`. Treat an “annotated bibliography” request as valid activation and as the full deep-work mode.

The skill prepares and supports human reading. It does not replace source engagement. Screen, verify, map, and organize evidence so the user can decide what to read next with confidence.

## Non-Negotiables

- **Faithful over helpful:** represent what retrieved sources actually say. Label inference. Never manufacture controversy, consensus, or false precision.
- **One retrieval path.** Run every search through the `library-research-toolkit` MCP server (`search_catalogue`, `search_databases`, `get_database`). Do not call other search services, keys, or web endpoints, and do not fill gaps from memory. Use the `uc-library-search` skill only to design queries when available. If the server is unavailable, say so and stop.
- **Verify before annotating.** Confirm what the catalogue record shows and nothing more. The toolkit returns metadata only, so toolkit-sourced items are Metadata only with LOW confidence unless the user supplies source text. Record access level and confidence.
- **Preserve provenance.** Every theme, question, selected source, and research direction must trace to a query, retrieved source, or user input.
- **Trace execution.** Maintain stage and reference logs when using the manifest. A reference log is the best available record that the skill used a reference file, but it is model-reported rather than a filesystem hook.
- **State limitations.** Skips, fallbacks, low fidelity, missing full text, weak evidence, and coverage gaps are findings, not embarrassments.
- **Keep the human in control.** The agent screens and orients; the user chooses depth, path, and interpretation.
- **Default to response templates.** Select the matching template in `references/response-templates.md` before rendering any substantive response, and follow its required elements. Deviate only when the request clearly fits no template; adapt deliberately, and record the deviation in the manifest when one exists.

## Operating Workflow

1. **Intake.** Classify the request into one of three intake modes and follow it. **Clarify** (vague scope): two to four material questions with concrete options and stated defaults; search nothing; end the turn. **Plan + confirm** (clear scope, ambiguous depth or deep-work markers): run one broad search probe, present a probe-informed plan with a stated default, and proceed unless the user redirects. **Plan + proceed** (clear scope, ordinary depth): proceed directly, stating the plan in one or two lines at the top of the response. See the Intake Policy in `references/interaction-model.md`.
2. **Landscape.** For most ordinary requests, run a focused UC Library Search pass first. Identify descriptive themes and source-backed questions before deep work. Skip the landscape for research-paper-scoped questions, explicit full-bibliography requests, or complete re-run briefs.
3. **Selection.** Present a scannable overview, relevant research databases to search next, and one primary next-step offer: reading list, full annotated bibliography, refinement, or a user-defined path. Mention the search log only when the user asks for audit detail.
4. **Deep work.** Reuse relevant landscape sources before searching again. A reading list is curated, not exhaustive unless requested and supported. Full bibliographies use the existing fidelity-first annotation structure.
5. **Refinement.** Preserve valid state when scope changes, avoid rerunning unchanged queries, and curate new and existing candidates under the same tier rules.
6. **Audit.** Keep the search log out of ordinary output. Render it on request; create a machine-readable manifest in test mode.

**Plain-language contract.** Open every substantive response by restating the working question(s) and how you will proceed. Never use internal vocabulary (landscape, manifest, breadth tier, fidelity, MCP, tool names) in user-facing text; say "overview of the research." State limitations as consequences for the user with a next action, not as tool mechanics. Bookkeeping is silent.

Do not start full bibliography work until the user has seen the landscape or explicitly bypassed it.

In test mode, create and maintain a manifest with `scripts/update_run_log.py`, log every major stage transition, and append a record whenever a reference file informs a decision. Run `scripts/validate_run.py` before ending the run.

## References

- Read [references/interaction-model.md](references/interaction-model.md) for run state, manifests, clarification and stage rules, landscape sufficiency, follow-up mapping, and refinement behavior.
- Use [scripts/update_run_log.py](scripts/update_run_log.py) in test mode to maintain stage and reference logs; use [scripts/validate_run.py](scripts/validate_run.py) before ending a manifest-backed run.
- Read [references/response-templates.md](references/response-templates.md) before rendering intake, landscape, reading-list, bibliography, refinement, or search-log responses.
- Read [references/library-research-toolkit.md](references/library-research-toolkit.md) before the first search: tools, record fields, limits, what the toolkit cannot do, and failure handling.
- Read [references/primo-search-api-recipe.md](references/primo-search-api-recipe.md) before building any query: field clauses, match precision, AND/OR/NOT, phrases, and grouping inside the `query` string.
- Read [references/search-and-selection.md](references/search-and-selection.md) for query variation, adaptive screening, breadth tiers, curation, themes, questions, database recommendations, source-link resolution, and search-log detail.
- Read [references/annotation-rules.md](references/annotation-rules.md) before full-bibliography work, confidence assignment, weak-evidence reporting, or closing human next steps.

## Quality Check

Before responding, verify:

1. The working question, breadth basis, and material scope are clear, and the request was classified into an intake mode consistent with its clarity and depth signals.
2. Search decisions, skips, fallbacks, and coverage limitations are recorded.
3. Themes and questions have source provenance; generated directions are labeled separately.
4. Claims, quotes, access levels, and confidence ratings are faithful to retrieved evidence.
5. The output is scannable and offers a clear next step without asking repeated questions.
6. The response opens with how the request is being interpreted; no internal vocabulary, bookkeeping, or tool detail appears in user-facing text.
7. Limitations are stated as plain-language consequences with next actions, and technical detail lives in the search log or manifest.
8. The response matches the selected template's required elements (theme headings, folded questions, find-more links, representative readings, and the full annotation block where required). Plain language compresses wording, never evidence structure.
