# Interaction Model Reference

Use this reference when planning an invocation, asking clarifications, moving between modes, preserving state, refining scope, creating a test manifest, or rendering an audit.

## Run State

Maintain lightweight in-conversation state for every run. It need not be written to disk in the MVP, but it must be stable enough to render follow-ups and audit summaries.

| Field | Purpose |
|---|---|
| `run_id` | Distinguishes one run from another in the same session. |
| `working_question` | The concise question or topic actually being addressed. |
| `intake_mode` | Clarify, plan-confirm, or plan-proceed, with the basis for the classification (scope clarity, depth signals). |
| `context` | Clarifications, audience, discipline, time frame, source-type constraints, and other scope inputs. |
| `breadth_tier` | Focused, comprehensive, or exhaustive, with its selection basis. |
| `output_mode` | Landscape, reading list, full bibliography, search log, refinement, or undefined. |
| `queries` | Query text, tool, `limit`, records returned, purpose, fidelity, and decisions. |
| `sources` | Stable source ID, citation, primary link and source, library link when available, access level, source type, study design, evidence base, credibility, confidence, and connection type. |
| `themes` | Stable theme ID, plain-language name, descriptive summary, related source IDs, and support confidence. |
| `questions` | Stable question ID, question text, related theme IDs, supporting source IDs, and confidence. |
| `selected_paths` | Follow-up actions the user has chosen. |
| `limitations` | Access, coverage, fallback, pruning, and evidence limitations. |
| `stage_log` | Ordered record of major workflow transitions. |
| `reference_log` | Model-reported record of reference files consulted and the decisions they informed. |

Retain stable source IDs across stages so later output can connect sources to queries, themes, questions, and follow-up work.

## Run Manifests

| Approach | Benefits | Costs | Role |
|---|---|---|---|
| In-conversation state | No filesystem side effects; low overhead; fast; keeps user-facing responses clean | Can be lost through context compression; hard to inspect or replay; long runs consume context | Always use as active state |
| Run manifest | Durable, inspectable, replayable, useful for provenance review and comparisons | Adds file management, schema maintenance, cleanup, and privacy considerations | Required in test mode; optional by user request or for deep runs |

A manifest is canonical machine-readable state, not a second source of truth. In test mode, create `annotated-bibliography-runs/<run_id>/bibliography-run.json` and optionally `search-log.md` in the same directory. If no output directory is supplied, use the current working directory and tell the user where files were written.

Manifest maintenance is bookkeeping. Do not narrate it in user-facing responses ("manifest updated and still valid" is internal status, not user information). When outputs were written to files, mention locations once at the end in plain terms.

Minimum manifest content:

1. `schema_version`, `run_id`, creation and update timestamps.
2. Working question, scope brief, breadth-tier decision, intake mode and its basis.
3. Query records with tool, text, purpose, records returned, fidelity estimates, and adaptive decisions.
4. Source records with stable IDs, full citations, primary link and source, library link when available, access level, source type, study design, evidence base, credibility, confidence, connection type, and linked queries.
5. Theme and question records with stable IDs, provenance, supporting source IDs, and support type.
6. Selection, exclusion, and pruning decisions.
7. Coverage, access, fallback, skip, and evidence limitations.
8. `stage_log` entries for intake, landscape, selection, deep work, refinement, and audit.
9. `reference_log` entries for reference files that informed workflow, templates, search, annotation, or tool-use decisions.

Serialize at checkpoints when needed. Do not let manifest maintenance delay or displace fidelity, verification, or user-facing work.

### Stage and Reference Logs

Use `scripts/update_run_log.py` to create and update a manifest in test mode. Each stage event should include the stage name, status, and a concise note about the decision or artifact produced. Each reference event should include the reference path, purpose, and a short evidence note naming the rule, template, schema, or tool-use guidance that informed the response.

```json
{
  "stage_log": [
    {
      "stage": "landscape",
      "status": "completed",
      "note": "Focused catalogue landscape produced six themes and five source-backed questions.",
      "timestamp": "2026-10-21T12:00:00Z"
    }
  ],
  "reference_log": [
    {
      "reference": "references/interaction-model.md",
      "purpose": "Initialize run state and landscape stage",
      "evidence": "Used stage definitions and landscape-sufficiency signals before search.",
      "timestamp": "2026-10-21T11:58:00Z"
    }
  ]
}
```

The reference log is a fidelity aid, not proof of file access. Treat it as model-reported provenance and inspect it alongside the output and manifest.

Serialize at checkpoints when needed. Do not let manifest maintenance delay or displace fidelity, verification, or user-facing work.

## Intake Policy

Classify every request into one of three intake modes from its scope clarity and depth signals. Record `intake_mode` and its basis in run state and the manifest.

### Clarify (vague scope)

Use when the prompt is too thin to search responsibly ("I want readings on cats").

- Ask two to four concise questions in one turn and end the turn. Search nothing; searching a guessed scope wastes the user's time and the effort budget.
- Ask only for material information: refined question, discipline, time frame, perspective, research output, intended audience, source-type constraints, or breadth.
- Offer concrete defaults when possible. Do not ask about tier and clarification separately unless necessary.
- If the user declines to answer, proceed with the recommended default and record the basis.
- Useful questions: "Do you want a quick overview, an annotated reading list, or an exhaustive survey?"; "Should the search prioritize recent work, historical work, empirical studies, theory, policy, or a mix?"; "Should it include practitioner and policy sources, or focus primarily on scholarly work?"; "Is there a discipline, population, geography, or time period that must be included or excluded?"

### Plan + confirm (ambiguous depth or deep-work markers)

Use when scope is clear but depth, effort, or deliverable is ambiguous, or the request carries deep-work markers ("literature review," "publication-grade," "thorough").

- Run one broad UC Library Search probe through `library-research-toolkit` (optionally one component probe) before presenting the plan. Keep the probe's results as landscape state so confirming the plan costs nothing — the full overview continues from where the probe started.
- Present a probe-informed plan using the Intake Plan template in `response-templates.md`: working interpretation, what the probe found so far (every claim traceable to probe results), proposed approach, plain-language time expectation, one-line deliverable description, and the stated default.
- Soft gate: state the default and proceed with it. The user can redirect in one line, including mid-run through harness steering. Never block on an unanswered question here.

### Plan + proceed (clear scope, ordinary depth)

Use when the prompt already contains enough scope to search responsibly and the request is ordinary depth.

- Proceed directly. Make the plan explicit in one or two lines at the top of the response: how the request is being interpreted and what was searched. No gate; the user can redirect at any point.

### Messaging mechanics

The skill reaches the user through five channels: end-of-turn questions (hard gate), interim text messages mid-turn, mid-run user steering, staged file artifacts, and the final response. There is no native progress bar. Use the lightest channel that keeps the user in control: Clarify ends the turn; Plan + confirm and long runs use interim messages (required when a turn is expected to exceed roughly two minutes); Plan + proceed waits for the response.

## Stages

| Stage | Input | Responsibility | Output |
|---|---|---|---|
| Intake | User prompt and context | Classify into clarify / plan-confirm / plan-proceed; build working question, scope brief, and breadth decision | Intake mode, working question, and scope brief |
| Landscape | Scope brief and UC Library Search strategy | Screen a focused result set and map themes and questions | Landscape response and run state |
| Selection | Landscape response | Offer reusable follow-up paths | User-selected path |
| Deep work | Selected path and existing source set | Produce reading list, bibliography, or targeted expansion | Requested output with provenance |
| Refinement | Scope change | Preserve valid state and search incrementally | Updated landscape, reading list, or bibliography |
| Audit | User request or test mode | Reconstruct the full pipeline | Search log |

The default depth path is a focused landscape followed by user-selected deep work at comprehensive or exhaustive breadth. Prompt markers such as "quick," "brief," "literature review," "thorough," "publication-grade," or "research paper" may override it. Skip the landscape when the question is already narrowly scoped to research-paper level, when the user explicitly requests a full bibliography without a landscape, or when a re-run provides a complete scope brief.

"Landscape" is internal vocabulary. In user-facing text, call this stage an "overview of the research" or "initial overview," and describe search effort in plain words ("a quick pass," "a comprehensive search"). Never use landscape, manifest, breadth tier, fidelity, or MCP in user-facing responses; see the Plain-Language Rules in response-templates.md.

Record whether the landscape was selected, skipped by scope judgment, skipped by user instruction, or bypassed by an explicit full-run request.

During the landscape:

- Identify major themes in on-topic and adjacent results.
- Identify questions sources explicitly ask or clearly imply.
- Identify strong overviews, reviews, meta-analyses, scoping reviews, or bibliometric analyses when present.
- Record provenance and search decisions.
- Stop when the landscape has enough coverage to describe major themes and questions, not when every relevant source has been found.
- Do not produce the full annotated bibliography unless the user explicitly asks for it.

## Landscape Sufficiency

Use purpose-aware saturation signals rather than a fixed query budget:

1. **Concept coverage:** every core concept has at least one on-topic source or a documented absence.
2. **Perspective coverage:** major intended perspectives have a source or documented gap.
3. **Theme saturation:** recent searches and component searches are mostly mapping sources into known themes rather than revealing new themes.
4. **Question novelty:** recent sources mostly answer or refine existing questions rather than producing a stream of unseen source-backed questions.
5. **Candidate stability:** additional high-confidence candidates strengthen known themes rather than create a competing landscape.
6. **Fidelity:** adaptive screening permits stopping and the query is not materially biased toward one concept or source type.
7. **Purpose fit:** a quick overview can stop earlier than a comprehensive survey.

As a practical signal, if two consecutive high-fidelity searches or component searches introduce no new theme or source-backed question, treat the landscape as saturated for the current purpose. If more than about one third of a recent search's results support a new theme or question, continue searching or run a targeted component query. Log these heuristics; do not treat them as proof of complete coverage.

## Follow-Up Paths

After the landscape, offer:

1. **Reading list:** select one or more themes or questions.
2. **Full annotated bibliography:** produce the complete fidelity-first bibliography.
3. **Refine scope:** narrow, broaden, reframe, add constraints, or redirect.
4. **Search log:** show the full pipeline and audit details.
5. **User-defined path:** another theme, question, comparison, output, or source set.

Use ordinary prose or a short list. Accept any reasonable follow-up, but map it internally to a supported mode. Ask one primary next-step question; do not repeat confirmation after the user names a path.

If a selected path remains at landscape level, reuse the landscape source set. If it narrows to a theme or question, reuse relevant landscape sources first, then run targeted searches at the selected breadth tier. A broad reading list may be a curated subset of the landscape; never present it as exhaustive unless the user explicitly requests exhaustive work and the search supports that claim.

## Refinement

When scope changes:

1. Restate the changed scope in one line.
2. Say what remains valid from the prior run.
3. Say what will be newly searched or discarded.
4. Say whether the breadth tier changed.
5. Produce a short result summary; use the landscape format if the landscape materially changes.
6. Ask one next-step question.

Avoid rerunning unchanged queries. New results compete with existing sources under the same tier and curation rules.
