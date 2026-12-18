# Reading List (`annotated-bibliography`)

Research skill for the TritonAI harness (Codex-based) that prepares human reading through focused landscapes, curated reading lists, and comprehensive annotated bibliographies. The working product name is **Reading List**; the technical and compatibility name remains `annotated-bibliography`. The skill represents what sources actually claim and classifies connections as direct evidence, reasonable inference, or interpretive connection.

## Start Here: What It's For

Ask this skill for a reading list, an annotated bibliography, a literature review, comprehensive research on a topic, or sources for or against a claim, and it will build one for you from UC Library Search and scholarly databases, with every source verified before it is annotated.

Three principles shape how it behaves with you:

- **Faithful over helpful.** The skill represents what retrieved sources actually say. It labels inference as inference, reports consensus and controversy only when the sources support them, and drops its confidence rating whenever access is limited or a connection requires interpretation. If a source is abstract-only or a coverage gap exists, you hear about it as a limitation with a next action.
- **You stay in control.** The agent screens results, verifies citations, and organizes evidence so you can decide what to read next with confidence. You choose the scope, the depth, and the interpretation. The skill prepares and supports human reading so you can engage the sources yourself.
- **Everything carries provenance.** Every theme, question, and selected source traces back to an actual search and retrieved record, or to something you provided. The skill tells you what it searched and what it skipped, at the level of detail you ask for.

## How a Conversation Works

The skill routes your request into one of three intake modes based on how clear it is:

1. **Clarify** (vague scope): it asks you two to four material questions with concrete options and stated defaults, and waits for your answers before searching. Example: "I need sources for a project" → it narrows the topic with you first.
2. **Plan + confirm** (clear scope, ambiguous depth): it runs one broad search probe, presents a probe-informed plan with a stated default, and proceeds unless you redirect. Example: "Find sources on generative AI in higher ed" → it probes, proposes a breadth level, and goes.
3. **Plan + proceed** (clear scope, ordinary depth): it states its plan in a line or two and starts. Example: "Pull a reading list on co-design methods for library makerspaces" → it goes.

From there, the typical flow is:

1. **Landscape.** A focused UC Library Search pass maps the terrain: descriptive themes and source-backed questions, so you can see what the research area actually looks like before committing to deep work.
2. **Selection.** You get a scannable overview and one clear offer: a curated reading list, a full annotated bibliography, a refinement, or your own path. Deep bibliography work starts only after you have seen the landscape or explicitly bypassed it.
3. **Deep work.** The skill reuses landscape sources before searching again, curates candidates against your chosen breadth level, and verifies each one. Reading lists are curated for quality; an exhaustive run happens when you ask for and support it.
4. **Refinement.** When your scope changes, valid prior work is preserved and unchanged queries carry over untouched; new and existing candidates are curated together under the same rules.
5. **Audit.** The search log stays out of ordinary output. If you want to see what was queried, what was skipped, and why, just ask; the audit trail is available on request.

## What to Expect in Responses

- Every substantive response opens by restating the working question and how the skill will proceed, so you always know what is being answered before the answer arrives.
- The skill speaks plain language, translating internal pipeline vocabulary into terms you can act on. Technical and bookkeeping detail lives in the search log.
- Limitations are stated as consequences for you with a next action, for example: "this source is abstract-only, so here is the retrieval path to get the full text."
- Themes and questions in the landscape carry their source provenance; generated research directions are labeled separately from what the evidence directly supports.
- Full bibliographies close with a **Human Next Steps** section: a priority reading list, verification targets, open questions, and targeted follow-up searches. The deliverable is a springboard for your own reading and verification, grounded in information-literacy practice: the bibliography orients; you investigate.

## What It Is and How It Works

The skill uses a landscape-first interaction model for most ordinary requests. Intake builds a working question and scope brief; a focused UC Library Search landscape maps descriptive themes and source-backed questions; and the user chooses a follow-up path such as a curated reading list, full annotated bibliography, refinement, or search log. Clarification is limited to material scope questions. Run state tracks the working question, sources, themes, questions, selected paths, and limitations. In test mode, a JSON manifest records query, source, stage, and reference provenance.

The search pipeline begins with UC Library Search, using the keyed Primo Search API when `PRIMO_KEY` is available (the keyless PNX REST fallback was deprecated 2026-12-17; a missing or rejected key produces a documented skip). It then widens to scholarly APIs in a fixed reliability order (OpenAlex, ERIC, Crossref, arXiv, Semantic Scholar) and finally to open-web retrieval for practitioner and policy sources. Screening is adaptive: each query's results are classified by fidelity (on-topic, adjacent, noise), and paging continues, stops, or triggers query refinement based on that classification. After a high-fidelity search, the question is decomposed into conceptual components (authorship, workflow, policy, and so on), each getting its own ranked query so sources buried deep in broad results surface. Every candidate is verified against citation registries before annotation; books follow a verification ladder that can stop at the Primo record's own description, table of contents, or abstract.

The output layer is built around faithfulness: annotations stay close to what each source explicitly states, every connection to the research question is classified as direct evidence, reasonable inference, or interpretive connection, and confidence ratings drop whenever access is limited or inference is required. Response templates keep clarification, landscape, reading-list, bibliography, refinement, and search-log outputs scannable while requiring provenance, access level, and confidence. A breadth-tier dialog (Focused, Comprehensive, Exhaustive) governs search effort and the *final* source count: candidates compete for slots, and pruning decisions carry documented rationale. Source links prefer a DOI for the reader while retaining a UC Library Search or Primo record link separately for library access and holdings. During the run, the human chooses scope, depth, and interpretation; the agent performs bulk screening and verification. Every bibliography must close with a "Human Next Steps" section (priority reading list, verification targets, open questions, targeted follow-up searches, and reading-and-verification guidance) that frames the deliverable as a springboard for human-led reading, verification, and interpretation, grounded in information-literacy practice: the bibliography orients; the human investigates.

## Origins

- **Author**: Doug Worsham, Digital Experience Manager, UC San Diego Library; developed with AI assistance.
- **First version**: 2026-02-12 (package metadata). No standalone creation record exists for this skill.
- **Motivation**: counter the "helpful but unfaithful" failure mode in which AI bibliographies distort or exaggerate sources to fit a hypothesis. Shares its three-level evidence classification with the companion skill `claim-evaluation-skill`.
- **Domain signals**: worked examples reference design and UX research (e.g., Cross 2004; Wiltschnig et al., 2013), consistent with the author's digital experience role at UC San Diego Library.

## Development History

Full change log: [CHANGELOG.md](CHANGELOG.md). Product requirements and the phase 3 roadmap: [PRD.md](PRD.md).

- **2026-02-12**: Initial version, distributed as a Claude-style `.skill` ZIP archive (`annotated-bibliography.skill`).
- **2026-09-15**: Brought into `dx-tools` (commit `128176c`) as a plain skill directory; the `.skill` ZIP was removed and this directory became the source of truth.
- **2026-09-15**: Adapted for the TritonAI/Codex harness: the `web_fetch` instruction was replaced with the collaborative browser (`preview_navigate` / `preview_snapshot` / `preview_evaluate`) and `exec_command` guidance for reading sources.
- **2026-09-26**: Major pipeline update: Stage 0 executes UC Library Search via the documented Primo PNX REST API (historical behavior now in `references/primo-pnx-api.md`); adaptive fidelity-based screening; component decomposition; mode-aware breadth dialog; curation rule binding the final set to the tier; book verification ladder; documented-skip rule.
- **2026-09-26**: Human-in-the-loop closing added: a required "Human Next Steps" section (priority reading list, verification targets, open questions, follow-up searches, reading guidance) reframes the bibliography as a springboard for human-led research, operationalizing information-literacy principles.
- **2026-10-02**: Primo execution order clarified: try the documented Primo Search API first when `PRIMO_KEY` is present; use the Primo PNX REST API only as the activation/authentication fallback (see `references/primo-search-api.md` and `references/primo-pnx-api.md`).
- **2026-10-21**: Interaction-phase update: added the Reading List product name, default focused landscape, modular run state and manifest guidance, follow-up paths, response templates, adaptive landscape-sufficiency rules, and focused reference files. The directory and compatibility name remain `annotated-bibliography`.
- **2026-10-22**: Phase 2 update: added the landscape-first interaction model, response templates, run-state and manifest guidance, stage/reference logging, and a social-media mental-health forward test. Also added DOI-first source-link resolution with a separate UC Library Search / Primo record link for library access and holdings, plus fallback rules for library records, native scholarly records, and metadata-only search links.
- **2026-11-14**: DOI-first source-link resolution added to the dev copy (`references/search-and-selection.md` and related run-state fields); not yet synced to the installed harness skill.
- **2026-11-24**: Documentation consolidation: merged the phase 2 and naming-migration PRDs into a single [PRD.md](PRD.md), moved change history into [CHANGELOG.md](CHANGELOG.md), and defined phase 3 directions (purpose-adaptive reading lists, guided human inquiry, and effort right-sizing).

- **2026-12-17**: Primo field documentation updated in the keyed Search API reference (record-field inventory, availability vocabulary, electronic-evidence rule); the keyless PNX REST fallback was deprecated and archived (keyed Search API is the only Primo pathway, with documented skips when it cannot activate).
- **2026-12-18**: Search API reference cross-checked against the official Ex Libris Search Output page and OpenAPI parameter list; response-envelope reference added (`info`, response-level facets, highlights), the cited/citing retrieval contract documented (unverified live), and the institution-facet caveat corrected (numeric facet values are directly usable; full code tables live in `primo-ve-connector`).

## Testing and Development

Three controlled runs exercised successive versions of the pipeline against one research question: *"What are current best practices for developing ethical AI ways of working for creative teams in higher education?"* Full run artifacts and comparison memos live in the development workspace (`dx-strategy/dx-ai-strategy/`).

The first phase 2 forward test used a new social-sciences topic, social media and college-student mental health, and exercised intake, landscape, selection, reading-list deep work, search-log audit, manifest creation, and DOI-first link resolution. Artifacts live in [testing/2026-10-22-social-media-mental-health/](testing/2026-10-22-social-media-mental-health/).

Automated multi-turn testing (2026-11-24) reran the social-media scenario as a live three-turn interaction with a scripted student persona, following the skill-testing-protocol approach. Round 1 ([testing/2026-11-24-automated-round1/](testing/2026-11-24-automated-round1/)) validated the interaction model end to end and surfaced plain-language gaps; round 2 ([testing/2026-11-24-automated-round2-clarity/](testing/2026-11-24-automated-round2-clarity/)) confirmed the Plain-Language Rules fixed those gaps but revealed a new failure: required template elements were compressed out of user-facing output; round 3 ([testing/2026-11-24-automated-round3-template-safeguard/](testing/2026-11-24-automated-round3-template-safeguard/)) verified that the template-defaulting safeguard restored full template structure while preserving the clarity gains. Routing (natural activation versus explicit invocation) is deliberately deferred to a later round; all automated runs use explicit invocation.

| Version | Changes Made | Demonstrated Strengths | Weaknesses / Gaps |
|---|---|---|---|
| **v1**: original API-first pipeline (initial release; test run 2026-09-25) | 14 searches across OpenAlex, ERIC, Crossref, and open web. No UC Library Search (assumed un-extractable). 17 sources. | Reproducible programmatic searching; honest gap reporting; found the core creative-professional and design-education evidence; faithful annotation discipline held throughout. | Zero books; library-science venues underweighted; the creative-teams-in-higher-ed intersection remained thin because formats and venues the article APIs underweight were never searched. |
| **v2**: Stage 0 added (2026-09-26) | UC Library Search executed via the Primo `pnxs` API; 4 zoom-out ladder searches; +9 sources (26 accumulated). | Proved the campus discovery layer is harvestable; surfaced a Routledge book, two IFLA Journal studies, a JMLA editorial, and the corpus's strongest experimental source (Jang 2026); closed the library-context gap. | Fixed `limit=20` missed sources buried deeper; date filter silently lost in API translation (2010/2018 records leaked in); book verification initially misread as impossible (later shown to be a screening artifact: PNX enrichment fields were unread); final set ballooned to 26, eight above the Comprehensive tier. |
| **v3**: updated skill (2026-09-26) | Adaptive fidelity paging; component decomposition (authorship, workflow, library); working bracket-syntax date filter; curation rule; mode-aware tier selection. 11 searches, 220 records screened, 18 curated sources (10 new). | Caught a 0%-fidelity query and auto-refined (initial "artificial intelligence" query → 11,435 irrelevant results → narrowed and recovered); component searches surfaced 10 new sources incl. co-design collectives, human-AI collaboration studies, and library makerspaces; zero out-of-range date records; tier-consistent output with documented pruning rationale. | Abstract-only access persists across all sources; one article (JILA) required PNX + DOAJ verification when its DOI failed in Crossref/OpenAlex; curation genuinely drops useful policy anchors (UNESCO, EDUCAUSE, UC Principles) that a user might want; result counts remain unpredictable. |
| **Phase 2 forward test** (2026-10-22) | Landscape-first interaction model, response templates, run-state/manifest logging, DOI-first source-link resolution, and reading-list continuation. 3 UC Library Search / Primo PNX queries, 53 unique records screened, 12 selected, 6 themes, 6 questions, and a 9-source reading list. | Manifest passed validation; all reading-list quotes matched retrieved abstract text; themes and questions retained source provenance; the 2016 source was explicitly labeled as a date-range exception; DOI links were separated from Primo library-access links. | Annotations remain abstract-level; PNX result totals are useful but not complete field coverage; the narrowing context was simulated from the assignment prompt; a live follow-up turn remains untested; the manifest's breadth field is descriptive and unnormalized. |

**Recommended next tests:** S02 and S03 regression runs under the round 3 protocol (the other scenarios already scripted in round 1); a full annotated-bibliography continuation; a scope-refinement test; a failure-path test for missing keys, weak results, or inaccessible sources; and skill-routing (natural activation) once behavior is stable under explicit invocation. See [PRD.md](PRD.md) for the full phase 3 testing plan.

## What We've Learned

**1. The campus discovery layer is programmatically harvestable.** The v1 assumption that UC Library Search was JavaScript-only and un-extractable was wrong. Ex Libris documents Primo REST search pathways, including the Search API and PNX REST API fallback. This reframed Stage 0 from "generate links for a human" to "extract and screen directly."

**2. Screen by fidelity, never by count.** Result totals varied from 222 to 115,417 depending on query structure, and a one-word change ("artificial intelligence" → "generative artificial intelligence") cut one query from 11,435 to 2,198. The adaptive protocol (≥50% keep paging; 25–50% one more page then refine; <25% stop and refine) classifies each page of records and lets fidelity drive the paging decision, which converted a dead query into a course correction in the v3 run.

**3. Filter translation fails silently.** The UI's date-filter deep-link format returns zero results via the API without erroring. The documented bracket syntax (`facet_searchcreationdate,exact,[YYYY TO YYYY]`) works. Any filter that can't be translated must be applied at screening time and logged, or coverage quietly degrades.

**4. Read the full PNX record.** Books carry publisher descriptions, tables of contents, and often full abstracts in PNX enrichment fields. A screening script that reads only title/creator/year discards the most valuable verification data and produces false "books can't be verified" conclusions.

**5. Decomposing the question is the highest-yield search technique.** Component queries ("search within" by concept) give each sub-topic its own relevance ranking. In the v3 run, this surfaced ten sources invisible to the zoom-out ladder, including the sources closest to the actual research question. Facet slicing counts as decomposition too.

**6. Curation must be explicit, or source sets balloon.** When no rule binds the final set to the breadth tier, pipelines accumulate: v2 reached 26 sources against an 18-source ceiling. Pruning by relevance and confidence, with rationale documented, produces a defensible working set, at the acknowledged cost of dropping sources some users will want.

**7. The human's role is narrow by design.** Tier choice, optional query input, and end-of-run retrieval of inaccessible items. Bulk screening is the agent's job; asking a human to review result lists forfeits the core value of AI assistance.

**8. Access is the persistent ceiling.** Every completed run to date has verified sources at abstract level. The single highest-value investment for bibliography quality is full-text retrieval paths for the six or so highest-value sources each run identifies.

**9. Reader links and library links serve different jobs.** A DOI is usually the best primary link for the reader because it is stable, portable, and works independently of campus authentication. A UC Library Search or Primo record link remains valuable for holdings, resolver access, and stakeholder review. The skill now separates those concerns, giving each link type its own job.

## Status

**Experimental, undergoing active testing.** The skill has been exercised through three controlled baseline runs, one phase 2 forward test, and three rounds of automated multi-turn testing. The installed harness skill is synced with the dev copy as of 2026-11-24. Live narrowing turns and template-structure behavior are now validated; annotations remain abstract-level, and the skill is **not sufficiently vetted for production use**. Still needing validation: S02/S03 regression runs, full-bibliography continuation, refinement under scope constraints, failure-path behavior, and live user testing. Phase 3 (purpose-adaptive reading lists, guided human inquiry, and effort right-sizing) is planned in [PRD.md](PRD.md). See Testing and Development above.

## Creation Note

*Draft, in progress, shared for collaborative feedback and testing.* This skill's September 2026 pipeline update and October 2026 interaction-phase update, including the `SKILL.md` revision, the Primo Search and PNX API references, the interaction and response templates, the phase 2 forward test, and this README, were developed iteratively with AI assistance across multiple TritonAI Harness sessions, where AI executed the literature searches, drafted skill and documentation changes, and ran controlled tests, directed throughout by Doug Worsham (Digital Experience Manager, UC San Diego Library), who supplied domain expertise, corrected errors, and made the design decisions. The work is experimental and has not been approved for production use. Doug Worsham is responsible for the work in its current state and is sharing it for testing and exploration.
