# GHOST INFRASTRUCTURE

*Are Early 20th-Century Coal-Mining Sites Linked to Who Can Walk to Everyday Services? A Null-Model Test in Bochum and Essen*

**Executive Summary** · Sakshi D. Maske · ORCID [0009-0002-5683-5966](https://orcid.org/0009-0002-5683-5966) · Version 2.3

---

## Problem

Bochum and Essen, in Germany's Ruhr region, grew around coal mines and the housing colonies built for miners. People often say this past still decides which neighbourhoods are well served today. If that were true, it would matter for where a city puts money to make shops, schools and doctors reachable on foot. But the old sites lie inside the built-up city, where people and services are. So any test has to compare the real sites with comparable sets of places, not with the city as a whole.

## Research Question

Are residents who live near the old coal mines and colonies of Bochum and Essen more or less likely than other residents to miss everyday needs within a 15-minute walk?

- **RQ1:** Does the share of residents without full access near the real sites differ from what random sets of sites show?
- **RQ2:** Which places and which needs make up the gaps?

## Data and Method

- **Full access:** a resident has it if a food shop, a doctor, a pharmacy, a school, a kindergarten and a park are all within 1,125 m on the OpenStreetMap walking network, which is 15 minutes at 75 m a minute. The network goes 2 km past each city boundary so that walks can reach the next town.
- **Residents:** the Zensus 2022 100 m population grid, 353,661 people in Bochum and 571,031 in Essen.
- **Historical sites:** chosen by a written rule. Every colliery in today's city with a Wikidata entry and a German Wikipedia article that was working at some time in 1900 to 1914 and had a shaft, and every colony built by a colliery or mining company. That is 35 collieries and 9 colonies in Bochum, 54 and 6 in Essen.
- **Settlement age:** the GHSL built-up surface for 1975 and 2020, made from Landsat and Sentinel-2.
- **Main test:** the share without full access within 750 m of a site minus the share elsewhere, against 1,000 random sets of sites drawn one by one and 1,000 where the real clusters of sites are moved as a whole. I fixed the outcome, the site rule, the tests and the decision rule before downloading the new data. Three parts changed after the download but before I saw any result. The legacy idea holds for a city only if the real value is outside the middle 95% of both.

## Findings

| Analysis | Result |
|---|---|
| Residents without full access | 35.0% in Bochum and 32.3% in Essen. With the old "any one service" measure it was 1.61% and 0.62% |
| Bochum, near the sites against elsewhere | 34.9% against 35.1%. An ordinary value in both random tests. No gap of 10 points or more toward worse access |
| Essen, near the sites against elsewhere | 38.9% against 27.6%, a difference of 11.3 points. Only 0.7% of random sets reach it in both tests. The fixed rule is met |
| Collieries and colonies apart | In Essen the difference comes from the 54 collieries. The 6 colonies show nothing. In Bochum neither stands out |
| Other statistics | The distance-based statistics do not show the Essen difference. It is a near-or-not contrast, not a steady change with distance |
| Extra check (not in the plan) | The Essen difference stays when distance to the centre and local density are taken into account (odds ratio 1.67 without, 1.86 with) |
| Which need | In Essen mostly doctors. 28.7% of residents near the sites have no doctor within 15 minutes, against 19.8% elsewhere |
| Doctor mapping (checked after review) | OpenStreetMap holds 8.3 doctors per 10,000 residents in Bochum and 4.1 in Essen. Without doctors the Essen difference falls to 3.4 points and no longer passes the rule |
| Other checks after review | The Essen result holds for zones of 500 and 1,000 m, weakens at 1,250 m, and holds when north-south position is in the model (odds ratio 1.63) |
| What the test can see | A true gap of 10 points toward worse access near the sites every time, one of 5 points not at all. Better access near the sites was not tested |
| Settlement age | In areas where most built-up surface was added after 1975, 56.0% lack full access in Bochum and 53.7% in Essen, against 32.2% and 29.1% in older areas |
| Who the gaps affect | 81.1% of residents without full access in Bochum and 78.6% in Essen live in older areas |

## What It Means

About a third of residents in both cities miss at least one everyday need within a 15-minute walk. In Bochum the old mining sites do not stand out. In Essen the areas around the old collieries have fewer doctors within walking distance, and this is not explained by distance to the centre or by density. But the Essen result is narrow and just above what the test can see, and it rests mostly on doctors. OpenStreetMap holds about half as many doctors per resident in Essen as in Bochum, so the gap may partly reflect the map rather than the city. It is a description, not a cause.

For anyone who wants to test a legacy like this, the study suggests four things. Measure access the way the concept means it, with all daily needs, not any one service. Choose the historical sites by a written rule. Compare them with random sites that keep their clusters. And check what size of effect the test can actually see.

## Limitations

The site rule depends on Wikidata and Wikipedia, and the two cities use different sources for colonies. Doctors were compared with the official count for Essen as a whole, not district by district, and schools were not checked. The random sites come from populated cells, while about a third of the real sites lie on former colliery land. The test cannot see gaps smaller than about 10 points, or better access near the sites. Distances to the sites are straight lines, and the 750 m zone is one choice. The study covers two cities at one point in time and has no data on income or car ownership. The 1975 GHSL layer is less accurate than the recent ones.

## Earlier Versions

Version 1.1 read a plain comparison as a "path dependency of centrality" without testing it against random places. Version 2.0 added the random-place test, residents and settlement age. Version 2.1 extended the network past the city boundary. Version 2.2 corrected two misplaced colony points and withdrew a borderline Bochum result. Version 2.3 changed the access measure to all six needs, chose the sites by a rule and added a second random test and a power test. An independent review before release added the doctor and zone checks. The Development Log lists each change.

---

**GitHub:** github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE | **Live Dashboard:** ghostinfrastructure-areytvp4x8ofu6l5tosj2z.streamlit.app

Sakshi D. Maske · Independent Geospatial Researcher
