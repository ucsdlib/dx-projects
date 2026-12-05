# Transcript — S02 advanced complex query

- Date: 2026-12-04
- Session: Fresh delegated child thread ([S02 advanced complex query](t3-thread://v1/thread:delegated-task:command%3Amcp%3A11bff28e-7144-4524-842e-884a0bbb599e%3Adelegate-task%3Acf3354e0-479f-42c0-ba15-4859f915d6ba))
- Tested model: api-glm-5.3-flash (high reasoning effort), full-access runtime
- Turns delivered sequentially as live messages after Turn 1's delegated start

## Turn 1 — User

```text
Use $uc-library-search for this request.

I'm a PhD student in environmental science. I need a precise search on biological effects of microplastics in freshwater systems. The literature is messy about terminology — I've seen microplastic, microplastics, micro-plastic, "synthetic polymer particles", and sometimes just plastic particles. My ecosystems are lakes and rivers — I do NOT want marine studies, there are too many of those and they'd drown my results. Effects I care about: toxicity, reproduction, growth, behavior. I need peer-reviewed articles from 2015-2026, roughly 100-300 results to screen. Can you build this?
```

## Turn 1 — Skill

## 🎯 Initial Search Strategy

Running: microplastic terminology AND freshwater/lake/river terminology AND toxicity/reproduction/growth/behavior terminology, excluding marine vocabulary; peer-reviewed articles only, 2015–2026.

**[Run this search with its filters](https://search-library.ucsd.edu/discovery/search?query=any,contains,(((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22plastic%20particles%22)%20AND%20(freshwater%20OR%20freshwaters%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers%20OR%20lentic%20OR%20lotic%20OR%20%22inland%20water%22%20OR%20%22inland%20waters%22%20OR%20%22surface%20water%22%20OR%20%22surface%20waters%22)%20AND%20(toxic%20OR%20toxicity%20OR%20toxicological%20OR%20toxicology%20OR%20toxicant%20OR%20toxicants%20OR%20reproduction%20OR%20reproductive%20OR%20fecundity%20OR%20growth%20OR%20behavior%20OR%20behavioral%20OR%20behaviour%20OR%20behavioural))%20NOT%20(marine%20OR%20seawater%20OR%20ocean%20OR%20oceans%20OR%20estuarine%20OR%20estuary))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)** — *Click to browse the results.*

    (((microplastic OR microplastics OR "micro-plastic" OR "micro-plastics" OR "synthetic polymer particles" OR "plastic particles") AND (freshwater OR freshwaters OR lake OR lakes OR river OR rivers OR lentic OR lotic OR "inland water" OR "inland waters" OR "surface water" OR "surface waters") AND (toxic OR toxicity OR toxicological OR toxicology OR toxicant OR toxicants OR reproduction OR reproductive OR fecundity OR growth OR behavior OR behavioral OR behaviour OR behavioural)) NOT (marine OR seawater OR ocean OR oceans OR estuarine OR estuary))

**If you paste the query instead:** use the simple search box, then apply Peer-reviewed Journals, Articles, and 2015–2026 filters from the left sidebar.

### Concept Breakdown

**Microplastic terms:** captures singular/plural forms, hyphenated variants, and the phrases commonly used in environmental toxicology papers.
**Freshwater terms:** includes direct ecosystem words plus `lentic` and `lotic`, which can catch studies that describe lakes and rivers without using "freshwater" prominently.
**Biological effects:** includes your named outcomes plus close endpoint terms such as `fecundity` for reproduction and `toxicant` for toxicity.
**Marine exclusion:** the `NOT` group removes records using marine, seawater, ocean, estuarine, or estuary terminology. This can occasionally exclude a useful freshwater-marine comparison, so spot-check any surprising gaps.

### Search Design Decisions

- Phrases are quoted for multi-word terms because UC Library Search does not support proximity operators.
- Synonym groups are parenthesized because `AND` binds before `OR` in Primo VE.
- Filters pre-apply peer-reviewed status, articles only, and 2015–2026.
- Result counts fluctuate between loads; use the displayed number as an estimate and screen the actual results.

## 🔍 Higher-Precision Option

**[Run the same concept set in Title field / Advanced Search](https://search-library.ucsd.edu/discovery/search?query=title,contains,(((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22plastic%20particles%22)%20AND%20(freshwater%20OR%20freshwaters%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers%20OR%20lentic%20OR%20lotic%20OR%20%22inland%20water%22%20OR%20%22inland%20waters%22%20OR%20%22surface%20water%22%20OR%20%22surface%20waters%22)%20AND%20(toxic%20OR%20toxicity%20OR%20toxicological%20OR%20toxicology%20OR%20toxicant%20OR%20toxicants%20OR%20reproduction%20OR%20reproductive%20OR%20fecundity%20OR%20growth%20OR%20behavior%20OR%20behavioral%20OR%20behaviour%20OR%20behavioural))%20NOT%20(marine%20OR%20seawater%20OR%20ocean%20OR%20oceans%20OR%20estuarine%20OR%20estuary))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mode=advanced&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

- **Line 1, Title:** microplastic terminology group
- **Line 2, Title or Subject:** freshwater/lake/river terminology group
- **Line 3, Any field:** biological effects terminology group
- **Line 4:** `NOT (marine OR seawater OR ocean OR oceans OR estuarine OR estuary)`

For a mixed-field layout, build those lines manually in Advanced Search; a single generated URL reliably applies one field to the whole expression.

## 🔄 Alternative Strategies

**Broader version** — keeps peer-reviewed and date filters, removes articles-only, and adds `plastic debris`, `development`, `survival`, and `mortality`:
**[Run broader search](https://search-library.ucsd.edu/discovery/search?query=any,contains,(((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22plastic%20debris%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22plastic%20particles%22)%20AND%20(freshwater%20OR%20freshwaters%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers%20OR%20lentic%20OR%20lotic%20OR%20%22inland%20water%22%20OR%20%22inland%20waters%22%20OR%20%22surface%20water%22%20OR%20%22surface%20waters%22)%20AND%20(toxic%20OR%20toxicity%20OR%20toxicological%20OR%20toxicology%20OR%20toxicant%20OR%20toxicants%20OR%20reproduction%20OR%20reproductive%20OR%20fecundity%20OR%20growth%20OR%20development%20OR%20survival%20OR%20mortality%20OR%20behavior%20OR%20behavioral%20OR%20behaviour%20OR%20behavioural))%20NOT%20(marine%20OR%20seawater%20OR%20ocean%20OR%20oceans%20OR%20estuarine%20OR%20estuary))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

**Narrower Subject-field version** — useful if the main search has too much noise:
**[Run narrower search](https://search-library.ucsd.edu/discovery/search?query=sub,contains,(((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20polymer%20particles%22)%20AND%20(freshwater%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers)%20AND%20(toxicity%20OR%20toxicology%20OR%20reproduction%20OR%20growth%20OR%20behavior%20OR%20behaviour))%20NOT%20(marine%20OR%20seawater%20OR%20ocean%20OR%20oceans%20OR%20estuarine%20OR%20estuary))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mode=advanced&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

**Lakes only** — **[Run lake-focused search](https://search-library.ucsd.edu/discovery/search?query=any,contains,(((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22plastic%20particles%22)%20AND%20(lake%20OR%20lakes%20OR%20lentic%20OR%20%22inland%20water%22%20OR%20%22inland%20waters%22)%20AND%20(toxic%20OR%20toxicity%20OR%20toxicological%20OR%20toxicology%20OR%20toxicant%20OR%20toxicants%20OR%20reproduction%20OR%20reproductive%20OR%20fecundity%20OR%20growth%20OR%20behavior%20OR%20behavioral%20OR%20behaviour%20OR%20behavioural))%20NOT%20(marine%20OR%20seawater%20OR%20ocean%20OR%20oceans%20OR%20estuarine%20OR%20estuary))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

**Rivers and streams only** — **[Run river-focused search](https://search-library.ucsd.edu/discovery/search?query=any,contains,(((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22plastic%20particles%22)%20AND%20(river%20OR%20rivers%20OR%20lotic%20OR%20stream%20OR%20streams%20OR%20%22running%20water%22)%20AND%20(toxic%20OR%20toxicity%20OR%20toxicological%20OR%20toxicology%20OR%20toxicant%20OR%20toxicants%20OR%20reproduction%20OR%20reproductive%20OR%20fecundity%20OR%20growth%20OR%20behavior%20OR%20behavioral%20OR%20behaviour%20OR%20behavioural))%20NOT%20(marine%20OR%20seawater%20OR%20ocean%20OR%20oceans%20OR%20estuarine%20OR%20estuary))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

**Freshwater organism lens** — useful for screening experimental toxicity and behavioral studies:
**[Run organism-focused search](https://search-library.ucsd.edu/discovery/search?query=any,contains,(((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22plastic%20particles%22)%20AND%20(freshwater%20OR%20freshwaters%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers)%20AND%20(Daphnia%20OR%20fish%20OR%20fishes%20OR%20invertebrate%20OR%20invertebrates%20OR%20algae%20OR%20bioassay%20OR%20exposure))%20NOT%20(marine%20OR%20seawater%20OR%20ocean%20OR%20oceans%20OR%20estuarine%20OR%20estuary))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

## 🔍 Next Steps

1. Start with the main filtered search and scan the first 20–30 records for relevance.
2. If the set is much larger than your screening target, try the Subject-field or Title-field version.
3. If it is too small, try the broader version or add synonyms you notice in the best-matching records.
4. Use the left-sidebar subject facets to discover discipline vocabulary and identify records outside environmental science.
5. Once you find 2–3 highly relevant articles, mine their references and cited-by lists.

## 🔭 Future Research

1. **[Environment Complete](https://ucsd.libguides.com/environcomplete)** — Strong environmental science coverage and useful subject headings for pollution and freshwater topics.
2. **[Aquatic Sciences & Fisheries Abstracts (ASFA)](https://ucsd.libguides.com/asfa)** — Deep aquatic sciences coverage, including freshwater systems; keep your marine exclusion terms because ASFA is also strong in marine literature.
3. **[Earth, Atmospheric & Aquatic Science Collection](https://ucsd.libguides.com/earthatmosphericaquatic)** — Broad ProQuest coverage across earth and aquatic science literature.

Run the same concept groups there, then use each database's native controlled vocabulary and filters.

## Turn 2 — User

```text
Wait — a colleague pointed out that some of the most important papers in this space are mesocosm studies that compare freshwater and marine effects side by side. If your search excludes marine, won't it lose those? Is there a better way to handle this?
```

## Turn 2 — Skill

Yes — the `NOT marine` clause would drop records that mention both systems, including side-by-side comparisons. The better design is to keep freshwater required, but not exclude marine.

**Revised main search:**
**[Run revised search](https://search-library.ucsd.edu/discovery/search?query=any,contains,((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22plastic%20particles%22)%20AND%20(freshwater%20OR%20freshwaters%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers%20OR%20lentic%20OR%20lotic%20OR%20%22inland%20water%22%20OR%20%22inland%20waters%22%20OR%20%22surface%20water%22%20OR%20%22surface%20waters%22)%20AND%20(toxic%20OR%20toxicity%20OR%20toxicological%20OR%20toxicology%20OR%20toxicant%20OR%20toxicants%20OR%20reproduction%20OR%20reproductive%20OR%20fecundity%20OR%20growth%20OR%20behavior%20OR%20behavioral%20OR%20behaviour%20OR%20behavioural))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

    ((microplastic OR microplastics OR "micro-plastic" OR "micro-plastics" OR "synthetic polymer particles" OR "plastic particles") AND (freshwater OR freshwaters OR lake OR lakes OR river OR rivers OR lentic OR lotic OR "inland water" OR "inland waters" OR "surface water" OR "surface waters") AND (toxic OR toxicity OR toxicological OR toxicology OR toxicant OR toxicants OR reproduction OR reproductive OR fecundity OR growth OR behavior OR behavioral OR behaviour OR behavioural))

This still prioritizes freshwater because every result must contain a freshwater/lake/river term, but it no longer suppresses papers just because they also discuss marine systems.

**Comparison/mesocosm lens:**
**[Run freshwater-marine mesocosm comparison search](https://search-library.ucsd.edu/discovery/search?query=any,contains,(((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22plastic%20particles%22)%20AND%20(freshwater%20OR%20freshwaters%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers%20OR%20lentic%20OR%20lotic%20OR%20%22inland%20water%22%20OR%20%22inland%20waters%22%20OR%20%22surface%20water%22%20OR%20%22surface%20waters%22)%20AND%20(marine%20OR%20seawater%20OR%20ocean%20OR%20oceans%20OR%20estuarine%20OR%20estuary)%20AND%20(mesocosm%20OR%20mesocosms%20OR%20microcosm%20OR%20microcosms%20OR%20%22enclosure%20experiment%22%20OR%20%22field%20experiment%22%20OR%20comparative))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

    (((microplastic OR microplastics OR "micro-plastic" OR "micro-plastics" OR "synthetic polymer particles" OR "plastic particles") AND (freshwater OR freshwaters OR lake OR lakes OR river OR rivers OR lentic OR lotic OR "inland water" OR "inland waters" OR "surface water" OR "surface waters") AND (marine OR seawater OR ocean OR oceans OR estuarine OR estuary) AND (mesocosm OR mesocosms OR microcosm OR microcosms OR "enclosure experiment" OR "field experiment" OR comparative)))

**Higher-precision title version:**
**[Run title-field comparison search](https://search-library.ucsd.edu/discovery/search?query=title,contains,(((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22plastic%20particles%22)%20AND%20(freshwater%20OR%20freshwaters%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers)%20AND%20(marine%20OR%20seawater%20OR%20ocean%20OR%20oceans%20OR%20estuarine%20OR%20estuary)%20AND%20(mesocosm%20OR%20mesocosms%20OR%20microcosm%20OR%20microcosms))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mode=advanced&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

The main revised search should be your screening set; the comparison lens is a focused supplement for catching the freshwater–marine studies you and your colleague want to preserve.

## Turn 3 — User

```text
Okay, that's better. One more thing: a lot of the core papers in this area never use the word microplastic at all — they say things like "synthetic particles" or focus on polyethylene or polypropylene by name. Would the search still catch those? If not, can we adjust?
```

## Turn 3 — Skill

It would catch some of those, but not enough. The prior query included `"synthetic polymer particles"` and `"plastic particles"`, so a paper using exactly those phrases would be found. It would miss papers using `"synthetic particles"`, `"polymer particles"`, `"plastic debris"`, or only `polyethylene`, `polypropylene`, `polystyrene`, etc.

Here is the adjusted main search:

**[Run expanded exposure search](https://search-library.ucsd.edu/discovery/search?query=any,contains,((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20particles%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22polymer%20particles%22%20OR%20%22plastic%20particles%22%20OR%20%22plastic%20fragments%22%20OR%20%22plastic%20debris%22%20OR%20%22plastic%20fibers%22%20OR%20%22plastic%20fibres%22%20OR%20microbead%20OR%20microbeads%20OR%20polyethylene%20OR%20polypropylene%20OR%20polystyrene%20OR%20%22polyvinyl%20chloride%22%20OR%20%22polyethylene%20terephthalate%22%20OR%20PVC%20OR%20nylon%20OR%20polyester)%20AND%20(freshwater%20OR%20freshwaters%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers%20OR%20lentic%20OR%20lotic%20OR%20%22inland%20water%22%20OR%20%22inland%20waters%22%20OR%20%22surface%20water%22%20OR%20%22surface%20waters%22)%20AND%20(toxic%20OR%20toxicity%20OR%20toxicological%20OR%20toxicology%20OR%20toxicant%20OR%20toxicants%20OR%20reproduction%20OR%20reproductive%20OR%20fecundity%20OR%20growth%20OR%20behavior%20OR%20behavioral%20OR%20behaviour%20OR%20behavioural))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

    ((microplastic OR microplastics OR "micro-plastic" OR "micro-plastics" OR "synthetic particles" OR "synthetic polymer particles" OR "polymer particles" OR "plastic particles" OR "plastic fragments" OR "plastic debris" OR "plastic fibers" OR "plastic fibres" OR microbead OR microbeads OR polyethylene OR polypropylene OR polystyrene OR "polyvinyl chloride" OR "polyethylene terephthalate" OR PVC OR nylon OR polyester) AND (freshwater OR freshwaters OR lake OR lakes OR river OR rivers OR lentic OR lotic OR "inland water" OR "inland waters" OR "surface water" OR "surface waters") AND (toxic OR toxicity OR toxicological OR toxicology OR toxicant OR toxicants OR reproduction OR reproductive OR fecundity OR growth OR behavior OR behavioral OR behaviour OR behavioural))

I kept `PVC` and `polyester` in because they can name the tested material directly, but they are noisier terms. Since every result still has to include freshwater vocabulary and an effect term, the added noise should be manageable. If it becomes too broad, use the title-field version:

**[Run expanded exposure search in Title field](https://search-library.ucsd.edu/discovery/search?query=title,contains,((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20particles%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22polymer%20particles%22%20OR%20%22plastic%20particles%22%20OR%20%22plastic%20fragments%22%20OR%20%22plastic%20debris%22%20OR%20%22plastic%20fibers%22%20OR%20%22plastic%20fibres%22%20OR%20microbead%20OR%20microbeads%20OR%20polyethylene%20OR%20polypropylene%20OR%20polystyrene%20OR%20%22polyvinyl%20chloride%22%20OR%20%22polyethylene%20terephthalate%22%20OR%20PVC%20OR%20nylon%20OR%20polyester)%20AND%20(freshwater%20OR%20freshwaters%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers)%20AND%20(toxicity%20OR%20toxicology%20OR%20reproduction%20OR%20reproductive%20OR%20growth%20OR%20behavior%20OR%20behavioural))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mode=advanced&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**

And here is the updated freshwater–marine comparison lens with the same expanded exposure vocabulary:

**[Run expanded comparison/mesocosm search](https://search-library.ucsd.edu/discovery/search?query=any,contains,(((microplastic%20OR%20microplastics%20OR%20%22micro-plastic%22%20OR%20%22micro-plastics%22%20OR%20%22synthetic%20particles%22%20OR%20%22synthetic%20polymer%20particles%22%20OR%20%22polymer%20particles%22%20OR%20%22plastic%20particles%22%20OR%20%22plastic%20fragments%22%20OR%20%22plastic%20debris%22%20OR%20%22plastic%20fibers%22%20OR%20%22plastic%20fibres%22%20OR%20microbead%20OR%20microbeads%20OR%20polyethylene%20OR%20polypropylene%20OR%20polystyrene%20OR%20%22polyvinyl%20chloride%22%20OR%20%22polyethylene%20terephthalate%22%20OR%20PVC%20OR%20nylon%20OR%20polyester)%20AND%20(freshwater%20OR%20freshwaters%20OR%20lake%20OR%20lakes%20OR%20river%20OR%20rivers%20OR%20lentic%20OR%20lotic%20OR%20%22inland%20water%22%20OR%20%22inland%20waters%22%20OR%20%22surface%20water%22%20OR%20%22surface%20waters%22)%20AND%20(marine%20OR%20seawater%20OR%20ocean%20OR%20oceans%20OR%20estuarine%20OR%20estuary)%20AND%20(mesocosm%20OR%20mesocosms%20OR%20microcosm%20OR%20microcosms%20OR%20%22enclosure%20experiment%22%20OR%20%22field%20experiment%22%20OR%20comparative))&tab=ArticleBooksEtc&search_scope=ArticlesBooksEtc&vid=01UCS_SDI:UCSD&mfacet=tlevel,include,peer_reviewed,1&mfacet=rtype,include,articles,1&facet=searchcreationdate,include,2015%7C,%7C2026,lk)**
