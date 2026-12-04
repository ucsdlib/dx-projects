# Transcript — S01 novice intake and narrowing

- Date: 2026-12-04
- Session: Fresh delegated child thread ([S01 novice intake and narrowing](t3-thread://v1/thread:delegated-task:command%3Amcp%3A11bff28e-7144-4524-842e-884a0bbb599e%3Adelegate-task%3A56253ddd-3bbb-4589-9375-960e2da6d7c8))
- Tested model: api-glm-5.3-flash (high reasoning effort), full-access runtime
- Turns delivered sequentially as live messages after Turn 1's delegated start

## Turn 1 — User

```text
Use $uc-library-search for this request.

I'm a first-year master's student in public health and I have to write a literature review for my core course. My topic is how climate change affects mental health. I've never really used the library search before and I don't know where to start — what's out there on this?
```

## Turn 1 — Skill

Happy to help you get started with UC Library Search. Rather than summarizing the topic, I can help you build a search that lets you discover the literature directly — and since this is your first literature review, we can make the strategy beginner-friendly.

A few quick questions so I can tailor it:

1. What is the assignment shape? For example, a narrative literature review for a course paper, a scoping-style review, or something with a required number of sources?
2. Do you want a broad public-health view, or a particular population/geography? For example: global evidence, youth or students, disaster-affected communities, a specific country or region.
3. Beyond anxiety and depression, do you want to include related outcomes like stress, trauma, psychological distress, or eco-anxiety?
4. Any constraints from your professor on peer-reviewed sources, publication date, language, or article type?

## Turn 2 — User

```text
For the review I need peer-reviewed articles from the last 10 years, and I'd like a manageable set of really relevant sources, not thousands of hits. Anxiety and depression are the outcomes my professor cares about most.
```

## Turn 2 — Skill

## 🎯 Initial Search Strategy

Running: climate change AND anxiety/depression/related mental-health terms; peer-reviewed articles, 2017–2026. The filters and phrase searching are there to keep the result set focused rather than sprawling.

**[Run this search with its filters](https://search-library.ucsd.edu/discovery/search?query=any,contains,(%22climate%20change%22%20OR%20%22global%20warming%22%20OR%20%22climate%20crisis%22)%20AND%20(anxiety%20OR%20depression%20OR%20%22climate%20anxiety%22%20OR%20%22psychological%20distress%22%20OR%20%22mental%20health%22)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2017%7C,%7C2026,lk)** — *Click the link to browse the results.*

    ("climate change" OR "global warming" OR "climate crisis") AND (anxiety OR depression OR "climate anxiety" OR "psychological distress" OR "mental health")

**If you paste the query instead:** use the simple search box, then apply the peer-reviewed, articles-only, and 2017–2026 filters from the left sidebar.

### Concept Breakdown

**Climate change:** "climate change" is the core phrase; "global warming" and "climate crisis" catch some related terminology without trying to list every possible synonym.
**Mental-health outcomes:** anxiety and depression are your priority outcomes. I included "climate anxiety," "psychological distress," and "mental health" as strategic neighboring terms because relevant articles sometimes use those instead of naming anxiety or depression in the title/abstract.
**Phrase searching:** quotes keep multi-word concepts together, which usually improves relevance in UC Library Search.

### Search Design Decisions

- **Filters:** peer-reviewed + articles-only + 2017–2026 directly match your assignment constraints and reduce noise.
- **Synonym selection:** this is intentionally a small, strategic synonym set rather than an exhaustive one.
- **What to expect:** relevance will vary. Some records will be direct matches, some adjacent, and some not useful; browsing the first several pages is normal.

---

## 🔍 Higher-Precision Option with Advanced Search

**Plain-language tip:** If the main search feels too broad, move the whole query into Title or Subject. This usually makes it more precise, but may miss some strong articles.

**[Run this query with Title selected](https://search-library.ucsd.edu/discovery/search?query=title,contains,(%22climate%20change%22%20OR%20%22global%20warming%22%20OR%20%22climate%20crisis%22)%20AND%20(anxiety%20OR%20depression%20OR%20%22climate%20anxiety%22%20OR%20%22psychological%20distress%22%20OR%20%22mental%20health%22)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mode=advanced&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2017%7C,%7C2026,lk)** — *This applies Title searching to the whole query.*

**[Subject-field variant](https://search-library.ucsd.edu/discovery/search?query=sub,contains,(%22climate%20change%22%20OR%20%22global%20warming%22%20OR%20%22climate%20crisis%22)%20AND%20(anxiety%20OR%20depression%20OR%20%22mental%20health%22)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mode=advanced&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2017%7C,%7C2026,lk)** — *This can be especially useful when records are formally tagged by subject.*

To use different fields on different lines, build it in UC Library Search's [Advanced Search](https://search-library.ucsd.edu/discovery/search?vid=01UCS_SDI:UCSD&mode=advanced).

---

## 🔄 Alternative Strategies

### Broader Starting Point

**[Run the unfiltered version](https://search-library.ucsd.edu/discovery/search?query=any,contains,(%22climate%20change%22%20OR%20%22global%20warming%22%20OR%20%22climate%20crisis%22)%20AND%20(anxiety%20OR%20depression%20OR%20%22climate%20anxiety%22%20OR%20%22psychological%20distress%22%20OR%20%22mental%20health%22)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD)** — Use this if the filtered search feels too narrow; it removes peer-reviewed, article, and date restrictions.

### Narrower Recent Focus

**[Run a Title-field search limited to 2021–2026](https://search-library.ucsd.edu/discovery/search?query=title,contains,(%22climate%20change%22%20OR%20%22global%20warming%22%20OR%20%22climate%20crisis%22)%20AND%20(anxiety%20OR%20depression%20OR%20%22climate%20anxiety%22%20OR%20%22psychological%20distress%22%20OR%20%22mental%20health%22)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mode=advanced&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2021%7C,%7C2026,lk)** — Useful when you want the most current and title-focused material.

### Focus on Climate Anxiety and Related Responses

**[Run this focused search](https://search-library.ucsd.edu/discovery/search?query=any,contains,(%22climate%20change%22%20OR%20%22global%20warming%22%20OR%20%22climate%20crisis%22)%20AND%20(%22climate%20anxiety%22%20OR%20%22eco-anxiety%22%20OR%20solastalgia%20OR%20%22psychological%20distress%22)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2017%7C,%7C2026,lk)** — Explores emotional responses to climate change as a more specialized lens.

### Focus on Climate-Related Events

**[Run this focused search](https://search-library.ucsd.edu/discovery/search?query=any,contains,(%22natural%20disaster*%22%20OR%20%22extreme%20heat%22%20OR%20drought%20OR%20flood*%20OR%20wildfire*)%20AND%20(anxiety%20OR%20depression%20OR%20%22mental%20health%22)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2017%7C,%7C2026,lk)** — Captures studies connecting concrete climate impacts (storms, heat, drought, floods, wildfires) to mental-health outcomes.

---

## 🔍 Next Steps

1. Start with the filtered main search and scan the first 20–30 results.
2. Use left-sidebar facets for subject, date, and resource type to refine further.
3. Once you find 2–3 highly relevant articles, mine their reference lists and look for newer articles that cite them.
4. Save useful searches or export citations to a reference manager if your course uses one.

## 🔭 Future Research

After trying UC Library Search, these are curated starting points for deeper coverage:

1. **[PubMed](https://ucsd.libguides.com/pubmeducsd)** — Strong public-health and medical coverage, including climate-health and mental-health research.
2. **[PsycINFO](https://ucsd.libguides.com/psycinfo)** — Excellent for psychological concepts, anxiety, depression, and controlled mental-health vocabulary.
3. **[Environment Complete](https://ucsd.libguides.com/environcomplete)** — Adds environmental-studies coverage that may complement the health literature.

## Turn 3 — User

```text
This is helpful. If I run your main search and it gives me way too many results, what should I change first?
```

## Turn 3 — Skill

Change **one thing at a time**, and start by making the search conceptually narrower rather than just adding more filters. Here's the order I'd try:

**1. Add one focused third concept.**
Your main search currently connects only two broad concepts: climate terms and mental-health terms. Adding one concept—population, geography, or climate exposure—usually sharpens it the most. For example, if climate-related events fit your review, use this:

    ("climate change" OR "global warming" OR "climate crisis") AND (anxiety OR depression OR "climate anxiety") AND ("natural disaster*" OR "extreme heat" OR drought OR flood* OR wildfire*)

**[Run that version](https://search-library.ucsd.edu/discovery/search?query=any,contains,(%22climate%20change%22%20OR%20%22global%20warming%22%20OR%20%22climate%20crisis%22)%20AND%20(anxiety%20OR%20depression%20OR%20%22climate%20anxiety%22)%20AND%20(%22natural%20disaster*%22%20OR%20%22extreme%20heat%22%20OR%20drought%20OR%20flood*%20OR%20wildfire*)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2017%7C,%7C2026,lk)**

If your professor wants a specific population or region, swap the third group for that instead—e.g., "public health", "young adults", "United States", or another relevant concept.

**2. Move the core search into Title or Subject.**
This is a strong next step if you don't want to choose another concept yet. It prioritizes records where climate and the mental-health outcomes are central, not just mentioned somewhere in the record.

**[Run the Title-field version](https://search-library.ucsd.edu/discovery/search?query=title,contains,(%22climate%20change%22%20OR%20%22global%20warming%22%20OR%20%22climate%20crisis%22)%20AND%20(anxiety%20OR%20depression%20OR%20%22climate%20anxiety%22)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mode=advanced&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2017%7C,%7C2026,lk)**

    ("climate change" OR "global warming" OR "climate crisis") AND (anxiety OR depression OR "climate anxiety")

**[Run the Subject-field version](https://search-library.ucsd.edu/discovery/search?query=sub,contains,(%22climate%20change%22%20OR%20%22global%20warming%22%20OR%20%22climate%20crisis%22)%20AND%20(anxiety%20OR%20depression%20OR%20%22climate%20anxiety%22)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mode=advanced&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2017%7C,%7C2026,lk)**

**3. Drop the broadest outcome terms.**
If you still have too much noise, remove `"mental health"` and `"psychological distress"` and keep only the outcomes your professor prioritized:

    ("climate change" OR "global warming" OR "climate crisis") AND (anxiety OR depression OR "climate anxiety")

This should make the search more aligned with the assignment, though you may lose some adjacent articles.

**4. Narrow the date range only if needed.**
If your instructor cares most about recent evidence, try 2021–2026:

**[Run the 2021–2026 Title-field version](https://search-library.ucsd.edu/discovery/search?query=title,contains,(%22climate%20change%22%20OR%20%22global%20warming%22%20OR%20%22climate%20crisis%22)%20AND%20(anxiety%20OR%20depression%20OR%20%22climate%20anxiety%22)&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mode=advanced&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2021%7C,%7C2026,lk)**

One caution: avoid using `NOT` to remove a broad group of results, because it can accidentally hide relevant articles. Instead, narrow with an additional `AND` concept or field searching. Also, don't judge the search by the hit count alone—scan the first 20–30 results to see whether the relevance looks right.
