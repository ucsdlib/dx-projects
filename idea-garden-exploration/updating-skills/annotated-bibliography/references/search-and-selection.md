# Search and Selection Reference

Use this reference when building or executing search strategies, screening results, deciding source breadth, curating themes and questions, or producing a search log.

## Search via library-research-toolkit

Every search runs through the `library-research-toolkit` MCP server. Read [library-research-toolkit.md](library-research-toolkit.md) for the tools, record fields, limits, and failure handling. If the `uc-library-search` skill is available, use it only to design the focused query, zoom-out ladder, and component queries; run them with `search_catalogue`. Build every multi-concept query with the recipe in [primo-search-api-recipe.md](primo-search-api-recipe.md).

1. Use `search_catalogue` for all library searches, with `limit` set by the tier budget below.
2. If a call fails, retry once, then record a **documented skip — never silent.** State what could not be searched and what that means for the user's conclusions.
3. If the server is unavailable, stop and tell the user that searching is not possible right now. Do not fall back to other retrieval or to memory.

Result counts are unreliable. Judge relevance by what is in the returned records, never by `total_found`.

## Source Link Resolution

Use a verified DOI as the primary user-facing link when one exists because it is stable, portable, and not dependent on campus authentication. Retain the UC Library Search record link separately for library stakeholders, holdings, resolver access, and provenance review. If no DOI exists, use the library record link as the primary link.

Maintain these fields in source state:

| Field | Purpose |
|---|---|
| `primary_link` | Best general-purpose link shown to the reader. |
| `primary_link_source` | Origin and rule used: `doi`, `library_record`, `native_record`, or `metadata_search`. |
| `library_link` | UC Library Search catalogue record link, when available. |
| `library_link_type` | `catalogue_record`, `permalink`, or `search_link`. |

Use this fallback order for the primary link:

1. **DOI:** normalize `https://doi.org/<DOI>` only when the DOI came from a verified source, such as text the user supplied.
2. **Library record:** use the catalogue record `link` when no verified DOI exists. This is the normal case for toolkit results.
3. **Native record:** use a canonical native URL the user supplied when no DOI or library record exists. The toolkit does not return native URLs.
4. **Metadata search:** use a title-author search link only when no stable identifier is available, and label the access level as metadata-only.

For a catalogue record:

1. Use the record's `link` as the library link, and as the primary link when no verified DOI exists.
2. A DOI visible inside `record_id` is a clue, not a verified DOI. Do not promote it to the primary link or the citation unless the user supplies or confirms it; you may point to it as "possible DOI, unverified."
3. Never construct a permalink, DOI URL, or search URL and present it as a record link.

## Adaptive Screening

The catalogue has no paging, so screen each call and then vary the query. Start with one call at the tier's `limit`. Classify every returned record as on-topic, adjacent, or noise using title, creators, resource type, and any date or description present. Say when a judgment rests on the title alone.

- At fidelity of 50% or higher, run a zoom-in, synonym, or component query to reach records the first call missed.
- At 25–49%, refine the query once, then stop and reassess.
- Below 25%, stop immediately and refine the query instead of dredging.
- Stop early when a new call yields nothing new.
- Log fidelity and every triggered decision.

Per-call `limit` guidance (a ceiling, not a target; the server caps `limit` at 50):

| Tier | `limit` per call |
|---|---|
| Focused | about 20 |
| Comprehensive | about 30–50 |
| Exhaustive | 50 |

## Component Decomposition

After a high-fidelity search, run a separate `search_catalogue` call for each conceptual component using the base query plus component synonyms. This gives each subtopic its own relevance ranking and can surface items buried in a broad query. Date, format, or subject slicing cannot be sent to the server; slice by rewording the query.

- Focused landscape: skip unless low fidelity or concept gaps require it.
- Comprehensive deep work: use two or three components.
- Exhaustive deep work: use full decomposition.

## Breadth and Curation

Tier guidance:

| Tier | Typical deep-work profile |
|---|---|
| Focused | approximately four to eight catalogue searches, eight to ten sources; quick exploratory work |
| Comprehensive | ten to fifteen catalogue searches, twelve to eighteen sources, plus database recommendations; literature reviews and strategic work |
| Exhaustive | fifteen or more catalogue searches, eighteen or more sources, full component decomposition, and database recommendations; publication-grade or contested topics |

The tier governs the final curated set, not search effort. All candidates compete for the same slots. If new finds exceed the tier limit, prune the weakest sources by relevance and confidence, with rationale, or ask once whether to upgrade the tier. A stronger find may supersede a weaker source on the same theme.

For a broad prompt, run a focused landscape first and let the user choose deep-work breadth. Prompt markers may override this. For a research-paper-scoped question, explicit full-bibliography request, or complete re-run brief, use the selected tier directly.

## Landscape Sufficiency

Use purpose-aware saturation rather than a fixed landscape query budget:

1. Concept coverage: every core concept has an on-topic source or documented absence.
2. Perspective coverage: intended empirical, theoretical, practitioner, policy, historical, or recent perspectives have a source or documented gap.
3. Theme saturation: recent searches map into known themes more than they reveal new themes.
4. Question novelty: recent sources refine existing questions more than they create a stream of new source-backed questions.
5. Candidate stability: additional high-confidence candidates strengthen known themes rather than create a competing landscape.
6. Fidelity: adaptive screening permits stopping and the query is not materially biased.
7. Purpose fit: a quick overview may stop earlier than a comprehensive survey.

If two consecutive high-fidelity searches or component searches introduce no new theme or source-backed question, treat the landscape as saturated for the current purpose. If more than about one third of a recent search's records support a new theme or question, continue searching or run a targeted component query. Log the decision; saturation is not proof of complete coverage.

## Where to Search Next (Databases)

Use `search_databases` (and `get_database` to confirm a record) to find subject-relevant UC A-Z research databases. Recommend two to four in the overview and in next-step offers as places the user can search for abstracts, full text, and filtered results the catalogue cannot give. Use the database's own name and library-written description, link its `url` as returned, and say nothing about content you did not retrieve. Do not harvest or screen results from databases, and do not recommend a database whose description does not match the topic.

For comprehensive work, consider four phases of catalogue searches: core concepts, contrasting views, different formats or source types, and gap filling. Count searches across all calls, including the probe.

## Source Selection

Select sources by:

1. Direct relevance to the selected theme or question.
2. Explicitness of evidence.
3. Source type, method, and perspective diversity.
4. Access level and verification basis.
5. Contribution to coverage of the selected path.
6. Confidence and credibility.
7. Value for the user’s next research step.

A strong new source may replace a weaker source on the same theme. Record pruning rationale.

## Themes and Questions

Themes are descriptive groupings of retrieved sources. They may include on-topic and adjacent evidence when adjacency is labeled. Do not treat a theme as consensus or a claim. Mark theme support as direct, inferred, or interpretive when the distinction matters.

Question origins:

| Origin | Rule |
|---|---|
| Source-backed | A source explicitly asks or clearly implies the question. |
| User-defined | The user asks the question during intake or follow-up. |
| Research-direction | The skill identifies a gap or productive next line, clearly labeled as generated rather than source-backed. |

Research directions may help the user narrow a broad theme, test a named limitation, or compare methods. Put them only in a labeled “Possible directions” section or closing offer. Never represent them as claims about what the literature asks or studies.

## Search Log

Record the full pipeline:

- Tools called, in order, with the number of calls and each call's `limit` and records returned.
- Whether catalogue searching ran through `library-research-toolkit` or was skipped, and any retries or errors.
- Per-query fidelity and adaptive screening or refinement decisions.
- Component decomposition and facet slices.
- Verification outcomes and metadata conflicts.
- Selected, excluded, and pruned sources with reasons.
- Access, coverage, fallback, skip, and evidence limitations.

During the experimental phase, err toward completeness. Include screened-record inventory, per-search classifications, and candidate-level decisions in the manifest or search log. Optimize verbosity later.

## Verification

The toolkit returns catalogue metadata only, so it cannot verify what a source claims. Never rely on memory to fill the gap.

- Every source known only through the toolkit has access level **Metadata only** and confidence **LOW**. Make no content claims about it; see Metadata only in [annotation-rules.md](annotation-rules.md).
- Confirm only what the record shows: title, creators, resource type, date when present, and the record link. Cite the version-of-record year only when a date is present; otherwise write "n.d." and flag "date not shown in catalogue record."
- Do not complete missing citation details (venue, volume, pages, DOI) from memory or inference. Mark them "not available from the catalogue record."
- Books are described by title, creators, and format only. The next step is human retrieval through the campus library.
- Text the user supplies (pasted abstracts, files, links they open) may be read directly and annotated at the access level it supports: abstract only, or full text reviewed. Quote only from that text.
- Close with the human next steps in [annotation-rules.md](annotation-rules.md), listing the sources that most need full-text reading first.
