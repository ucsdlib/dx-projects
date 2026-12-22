# Primo VE Search API Recipe

General recipe for calling the Primo VE Search API. For now it covers one thing: how to build the query argument (`q`). Other parameters (limit, paging, authentication, tabs, scopes) are out of scope here. Read this file before building any query with more than one concept or more than one field.

## Query Syntax

```
q=<field>,<precision>,<value>
```

Multiple field clauses are separated by semicolons. Everything the skill can express about a search (fields, match precision, synonyms, exclusions) lives in this one string.

| Component | Values | Example |
|---|---|---|
| Field (documented) | `any`, `title`, `creator`, `sub`, `usertag` | `title,contains,home` |
| Field (UCSD-verified extension) | `isbn` | `isbn,contains,9780135188743` |
| Local holdings field (UCSD-verified extension) | `holding_call_number` | `holding_call_number,begins_with,PT1021` |
| Precision | `exact`, `begins_with`, `contains`, `equals` | `title,exact,"AI ethics"` |
| Boolean operator within a value | `AND`, `OR`, `NOT`; group with parentheses | `any,contains,("AI ethics" OR "machine learning")` |
| Field-clause operator | `AND`, `OR`, `NOT`; defaults to `AND` | `title,contains,pop music,AND;sub,contains,korean` |

### Rules

- Quote phrases that must remain together. Parenthesize `OR` groups.
- A semicolon separates field clauses, so it must never occur inside a clause value.
- Use uppercase for every boolean operator.
- ISBN values are matched after dash normalization; send the digits only.

## Build Recipe

1. **List the core concepts** of the working question (usually two to four), and for each decide which field it belongs in: `any` for general keywords, `title`, `creator`, `sub` (subject), `isbn`, or `holding_call_number`.
2. **Choose the precision per field.**
   - `contains`: default for keyword and subject concepts.
   - `exact`: a known title or fixed phrase.
   - `equals`: the whole field value must match the given value. Use it for identifiers and controlled values (for example an ISBN or a full call number) where partial matches are unwanted. Tested in Primo VE.
   - `begins_with`: call-number prefixes and other left-anchored values.
3. **Build each value.** Join synonyms with `OR` inside parentheses, quote multi-word phrases, and use `AND`/`NOT` inside a value only when the same field must satisfy several terms.
4. **Assemble clauses.** Write each as `field,precision,value`. Join clauses with `;`. To use an operator other than the default `AND`, append `,OR` or `,NOT` to the clause that precedes the semicolon.

### Shapes and Examples

The examples below are illustrative query shapes unless marked verified.

| Shape | Example | Use when |
|---|---|---|
| Single keyword clause | `any,contains,"social media"` | Exploring vocabulary |
| Multi-concept value (one field) | `any,contains,("social media" OR "social networking") AND (adolescen* OR teenager*)` | Concepts all belong in general keywords |
| Multi-field chain | `title,contains,pop music,AND;sub,contains,korean` | A concept is best matched in a specific field |
| OR between clauses | `title,contains,"machine learning",OR;sub,contains,"machine learning"` | A term may sit in either field |
| Exclusion | `any,contains,"social media" NOT advertising` | Removing one clearly named off-topic term |
| Exact title | `title,exact,"AI ethics"` | Looking up a known title |
| Whole-value match | `isbn,equals,9780135188743` | Value must match the entire field |
| ISBN lookup | `isbn,contains,9780135188743` | Matching one edition; digits only |
| Call-number prefix | `holding_call_number,begins_with,PT1021` | Local holdings by call-number prefix |

Prefer adding a more specific `AND` clause over `NOT`, and screen returned records to confirm an exclusion did what you meant.

## Zoom-Out and Component Ladder

Use these query shapes to adjust a search instead of relying on paging.

| Shape | Build | Use when |
|---|---|---|
| Focused | All concept clauses joined by `AND` | First call |
| Zoom out | Drop the least central clause, or relax `exact` to `contains` | Focused call returns few or no records |
| Single concept | One clause alone | Checking vocabulary or finding overviews |
| Component | One concept clause `AND` the base clause | Decomposing the question; one call per component |
| Zoom in | Add a clause, narrow a field, or tighten precision | More than about 25% of a call is adjacent or noise |

## Verified Local Call-Number Field

Verified 2026-12-17: the Search API accepts `holding_call_number,begins_with,<prefix>` and returns records whose UCSD holdings begin with that call-number prefix. A `PT` probe returned the same result count on the Library Catalog and Everything tabs and identified local Alma results, so it is suitable for local holdings pilots.

Limits:

- It is not a general title or keyword search.
- It does not expose circulation history.
- It has been used successfully for `PT` holdings retrieval. Test other prefixes before treating one as a registered report.

## Constraints Without Filters

The query argument has no date, format, or peer-review filter. Add a constraint to the string only when it is a real topic word. Otherwise run the query and screen on the returned `date` and `resource_type`, then log that you did so. A date or type that is `null` stays unknown.

## Troubleshooting

- **Zero results:** relax `exact` to `contains`, remove the narrowest clause or any truncation, check that quotes and parentheses are balanced and no semicolon sits inside a value, then retry once.
- **Very large `total_found`:** add a clause or a more specific phrase. The count is a weak signal; screen the records.
- **"Primo is having problems":** this occurred on valid queries and cleared on an identical retry. Retry the same string once before suspecting syntax; if it fails again, simplify the query, and after that record a documented skip.
- **Results ignore a clause:** check the `;` separator, the field name spelling, and that operators are uppercase.

## Logging

Record the exact query string, the clauses and concepts it came from, `limit`, `total_found`, and records returned. Keep the string out of user-facing text unless the user asks for the search log.
