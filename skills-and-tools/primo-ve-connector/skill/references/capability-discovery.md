# Capability Discovery

Use this reference when the user asks what the connector can do, what it is,
or what the catalog can tell them. Capability discovery does not call the
catalog API and does not create files. Its job is to give the user an accurate
map so they can choose a useful next request.

Use the short template for "What can you do?" Use the detailed template only
after the user asks for more information. Do not dump the detailed template
unless asked.

Keep examples current with the report registry. Replace "currently registered"
with the exact report names rather than promising a format that does not yet
exist.

## Short Overview Template

```text
UC Library Search connector can help you turn catalog data into a report. It
works three ways:

1. **Registered reports.** These are vetted formats with defined inputs and
   outputs. Currently registered:
   **ISBN availability report.** Give me ISBNs and I will create a CSV showing
   whether UC San Diego has each title, whether it is held elsewhere in the UC
   system, and whether there are records beyond UC. Example: "Here are 40
   ISBNs. Which do we have at UCSD, elsewhere in UC, or through non-UC
   libraries? Give me a CSV."

2. **Exploratory catalog work.** If your request does not fit a registered
   report, we design a method together. I explain what the catalog can answer,
   propose the queries and output, wait for your approval, then run it with a
   query log and method notes. Examples: "What UCSD books do we hold in the PT
   call-number range?" or "Pull UCSD's water-policy e-books from 2015-2025
   into a CSV." The catalog can also sort newest-first, so requests like
   "give me the 10 most recently published items on a subject" work as
   exploratory pulls.

3. **Report request packages.** If an exploratory run proves useful, I can
   package its method, sample output, and query log for the skill developers
   (Library IT) so the workflow can become a registered report. Example: "This
   worked. Turn it into a report request for the IT team."

Two important boundaries: I can report what the catalog shows, but I cannot
provide circulation history or last checked-out dates from UC Library Search.
For electronic materials, simultaneous-user seat limits and vendor licensing
usually require a closer look at the full record or vendor platform.

Want the deeper capability map? Ask me to "tell me more about what data and
searches are possible."
```

## Detailed Capability Template

The detailed reply should be a guided map, not an API schema dump. Translate
API terms into library questions, and omit sections that do not apply to the
current registry.

```text
Here is the deeper map of what the connector can do today.

**What I can search**

- A keyword or phrase across the catalog.
- Known fields such as title, creator/author, subject, ISBN, and local holding
  call number. Other identifier fields may be possible, but they should be
  tested as a small pilot before being treated as registered support.
- One exact item, or a batch of items, to compare holdings across UC San Diego,
  the UC system, and libraries beyond UC.
- A topical slice: a subject, date range, format, language, or combination.
- A collection segment, such as a call-number range, with chunking if it is
  larger than the catalog allows in one query.

**What the catalog can provide**

Catalog-sourced fields can include:

- Title, creator or contributor, publication year, publisher, place of
  publication, edition, series, language, physical description, ISBN, OCLC and
  LCCN numbers, DOI, and material type.
- Subjects, genre/form terms, abstracts, publisher descriptions, and tables of
  contents - enough to assess a title's content before ordering or reviewing it.
- UC San Diego holdings: library, location, call number, and an availability
  marker. In plain terms the marker means one of: a copy is attached and
  available, an electronic version is present with no access restriction,
  a copy is attached but unavailable (for example, checked out), or no copies
  are attached to the record.
- Other UC campuses that hold a title, with each campus named and its
  availability status shown.
- Records beyond UC. These may show that the title exists in a wider shared
  catalog, but they are often metadata-only and do not prove a lending holding.
- Peer-institution records (for example, CSU campuses) when the catalog
  surfaces them, reported separately from UC holdings.
- Record IDs and catalog permalinks for local Alma records.

**What kinds of reports can be built**

- A one-page answer for one ISBN, title, or catalog record.
- A batch availability CSV for a list of ISBNs.
- A topical or date-filtered inventory, with one row per title or holding.
- A holdings or call-number-range list for collection review.
- A new-titles or changed-scope pull, when a method for detecting that slice
  is approved.
- A report request package for any recurring exploratory workflow.

Output can be a simple CSV, a workbook with method and query-log sheets, or a
small summary table in the chat. Exploratory runs include a query log and
method notes. I will not mix judgment into catalog data unless you ask for it;
any assessed relevance, priority, or screening column will be clearly named.

**What needs a different source or closer look**

- Last checked-out dates and circulation history live in ILS/circulation data,
  not UC Library Search.
- Simultaneous-user seat limits and vendor license terms usually live at the
  electronic-collection or vendor-platform level.
- An availability marker is a snapshot, not a live shelf status.
- Beyond-UC records may be metadata-only.
- Special-collections materials may show "available" while still following
  library-use or request rules.

**A good starting prompt**

Tell me the decision you are supporting and the rough scope. For example:

> I need a small pilot for a course-adoption review. Search UCSD holdings for
> water-policy e-books published 2015-2025. I want a CSV with title, year,
> publisher, ISBNs, subjects, location or collection information if available,
> and a catalog link. Please show me your method before you run it.

I can also start with a tiny pilot and expand it once you like the output.
```

## Adaptation Rules

- Do not call the API for this answer.
- Stay concrete: say what is registered now and what enters exploratory mode.
- Use plain language. Do not lead with tabs, scopes, zones, PNX, CDI, or API
  parameter names.
- If the user asks about a specific workflow, move into Mode B and ask what
  decision the output supports.
- If the user asks whether a capability exists that is not documented, say what
  is closest today, offer to test a small pilot, and note the request as a
  candidate report if it succeeds.
