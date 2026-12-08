# Boolean Keyword Search Recipe

`search_catalogue` accepts one keyword string in its `query` argument. Everything this skill can express about a search (concepts, synonyms, exclusions) has to live in that string. Read this file before building any query with more than one concept.

Operator behavior below was checked against the live server on 2026-12-08. Re-check with a small `limit` if results look unfiltered.

## Syntax

The `query` is one plain string, 2–200 characters. Keywords only: no field prefixes, no filter parameters, no URL-encoding.

| Element | Syntax | Example |
|---|---|---|
| Phrase | Double quotes | `"social media"` |
| AND | Uppercase `AND` | `"social media" AND adolescents` |
| OR | Uppercase `OR` | `"social media" OR "social networking"` |
| NOT | Uppercase `NOT` | `"social media" NOT advertising` |
| Grouping | Parentheses | `("social media" OR "social networking") AND adolescents` |
| Truncation | Trailing `*` on a word stem | `adolescen*` |

Use uppercase operators. Lowercase `and` appeared to act as AND but gave slightly different counts, so do not rely on it. Quote every multi-word phrase, because unquoted words are matched as separate keywords.

## Build Recipe

1. List the core concepts of the working question (usually two to four).
2. For each concept, gather synonyms and variant terms, quoting phrases and truncating stems where useful.
3. Join each concept's terms with `OR` inside parentheses to make a block.
4. Join blocks with `AND`.

```
(A1 OR "A two") AND (B1 OR B2*) AND "C phrase"
```

Worked example (89 characters):

```
("social media" OR "social networking") AND (adolescen* OR teenager*) AND "mental health"
```

Verified 2026-12-08: returned on-topic records and 13,369 total hits, against 34,973 for the looser `"social media" AND adolescents`.

## Zoom-Out and Component Ladder

Use these query shapes in place of paging, since the catalogue cannot return a second page:

| Shape | Build | Use when |
|---|---|---|
| Focused | All blocks joined by `AND` | First call |
| Zoom out | Drop the least central block | Focused call returns few or no records |
| Single concept | One block alone | Checking vocabulary or finding overviews |
| Component | One block `AND` the base term | Decomposing the question; one call per component |
| Zoom in | Add a block or a narrower phrase | More than about 25% of a call is adjacent or noise |

## Using NOT

`NOT` is accepted and lowers the hit count, but its exact scope in the catalogue is not fully verified. Use it sparingly to remove one clearly named off-topic term, and screen the returned records to confirm the exclusion did what you meant. Prefer adding a more specific AND block over a NOT.

## Constraints Without Filters

The server has no date, format, or peer-review filter. Add a constraint to the string only when it is a real topic word. Otherwise run the query and screen on the returned `date` and `resource_type`, then log that you did so. A date or type that is `null` stays unknown.

## Not Supported

Do not send any of these:

- Field syntax such as `title,contains,...` or `creator,...`. The server rewrites it and results are unreliable (a creator search for a known author returned zero records).
- Facet or filter strings, `|,|` separators, semicolon-separated clauses, `qInclude`-style values.
- URL-encoded text or any URL.
- Strings over 200 characters. Shorten by trimming synonyms, never by dropping parentheses.

## Troubleshooting

- **Zero results:** remove the narrowest block or any truncation, check that quotes and parentheses are balanced, then retry once.
- **Very large `total_found`:** add an AND block or a more specific phrase. The count is a weak signal; screen the records.
- **"Primo is having problems":** this occurred on valid queries and cleared on an identical retry. Retry the same string once before suspecting syntax; if it fails again, simplify the query, and after that record a documented skip.
- **Results ignore a block:** quote its phrases and confirm the `AND` is uppercase.

## Logging

Record the exact query string, the concept blocks it came from, `limit`, `total_found`, and records returned. Keep the string out of user-facing text unless the user asks for the search log.
