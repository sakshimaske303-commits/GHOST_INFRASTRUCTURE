# Ghost Infrastructure? Testing Whether Early 20th-Century Coal-Mining Sites Are Linked to 15-Minute Walking Access in Bochum and Essen, Germany

**Sakshi D. Maske**

*Independent Geospatial Researcher* · ORCID [0009-0002-5683-5966](https://orcid.org/0009-0002-5683-5966) · sakshimaske303@gmail.com

Version 2.3 (December 2026) · Code and data: [github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE](https://github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE) · This version replaces v2.2. Section 9 lists what changed and why.

## Abstract

Cities of the Ruhr were built around coal mines and workers' housing colonies, and it is often assumed that this past still shapes which neighbourhoods are well served. I ask whether residents who live near the old mining sites of Bochum and Essen are more or less likely than other residents to reach their everyday needs within a 15-minute walk. A resident has full access if a food shop, a doctor's practice, a pharmacy, a school, a kindergarten and a park are all within 1,125 m on the OpenStreetMap walking network. Residents come from the Zensus 2022 100 m grid. A written rule chooses the sites. It keeps every colliery in today's city that has a Wikidata entry and a German Wikipedia article, was working at some time between 1900 and 1914 and had a shaft, and every colony that a colliery or mining company built. This gives 44 sites in Bochum and 60 in Essen. I fixed the plan before downloading the new data, and changed three parts after the download but before seeing any result. In Bochum 35.0% of residents lack full access, and in Essen 32.3%. In Bochum, residents within 750 m of a site lack full access as often as other residents (34.9% against 35.1%). In Essen they lack it more often (38.9% against 27.6%), and only 0.7% of random site sets reach this difference in both null models, so by the fixed rule the association is supported in Essen. But most of the Essen difference comes from doctors' practices, and OpenStreetMap holds about half as many doctors per resident in Essen as in Bochum. In an exploratory check without doctors, the difference falls to 3.4 points and no longer passes the rule. The test detects a gap of 10 points or more toward worse access near the sites, but not smaller gaps and not better access near the sites. Areas where most built-up surface was added after 1975 (GHSL) lack full access more often, but about four in five residents without full access live in older areas. All results are descriptive associations, not causes.

**Keywords:** 15-minute city; walking accessibility; path dependence; historical GIS; null model; Monte Carlo; GHSL; Zensus 2022; Ruhr

## Highlights

- About a third of residents in Bochum (35.0%) and Essen (32.3%) cannot reach all six everyday needs within a 15-minute walk.
- In Bochum, residents within 750 m of an old colliery or colony lack full access as often as other residents (34.9% against 35.1%).
- In Essen they lack it more often (38.9% against 27.6%). This passes the fixed test against two kinds of random site sets.
- The Essen difference comes mostly from doctors' practices, which OpenStreetMap maps about half as densely in Essen as in Bochum. Without doctors it falls to 3.4 points.
- The test sees a gap of 10 points toward worse access near the sites, but not smaller gaps and not better access.
- Areas where most built-up surface was added after 1975 have higher rates, but about four in five residents without full access live in older areas.

---

## 1. Introduction

The Ruhr is one of Europe's classic old-industrial regions. In Bochum and Essen, collieries, railways and company housing colonies (Zechensiedlungen) set much of the urban pattern between the mid-19th and mid-20th centuries. The last mines closed decades ago. A common idea, in planning debates and in the literature on path dependence, is that such a past leaves a lasting mark on the city. Former mining districts may be neglected, or they may have inherited a dense and well-connected urban fabric.

The "15-minute city" has become a common way to describe everyday access, whether residents can reach their daily needs within a short walk (Moreno et al., 2021; Logan et al., 2022). If industrial history shapes the city, it could shape this kind of access too.

Testing such a legacy claim is harder than it looks. The old sites lie inside the built-up city, and the built-up city is where services are. Any set of places inside the city will look well served compared with the edge. The question is not whether the old sites differ from the city as a whole, but whether they differ more than comparable sets of places would.

**Research question.** *Are residents who live near the historical coal-mining sites of Bochum and Essen more or less likely than other residents to lack full 15-minute walking access, beyond what comparable sets of places would show, and which places lack access?*

- **H1 (industrial legacy).** The share of residents without full access near the historical sites differs from the share elsewhere by more than it does for random sets of sites. *H0:* the real sites cannot be told apart from random ones.
- **H2 (settlement age).** Residents of areas where most built-up surface was added after 1975 are more likely to lack full access than residents of older areas.

The study tests a legacy claim with a design that can reject it, and it shows how much the answer depends on choices that are often left open. These are how access is defined, how the historical sites are chosen and what the sites are compared with. Earlier versions of this study used a weaker access measure and a hand-picked site list, and Section 9 shows how the results changed when these were fixed.

Version 2.3 follows a plan that I wrote down before downloading the new data (`GI_Development_Log.md`, Entry 21). Three parts of it could not be done as written, and I changed them after the download but before seeing any result (Entry 22). After an independent review of v2.3, I added the exploratory checks of Section 4.6 (Entry 24).

## 2. Background

### 2.1 Path dependence and the persistence of urban form

Path dependence describes how early, partly accidental decisions lock in later development (Arthur, 1988; Martin & Sunley, 2006). In urban economics, persistence has been tested with natural experiments. Japanese city sizes recovered after wartime bombing (Davis & Weinstein, 2002), and towns at historical portage sites kept their advantage long after portage lost its purpose (Bleakley & Lin, 2012). For the Ruhr, the classic argument is one of institutional and industrial lock-in (Grabher, 1993). Görmar and Harfst (2019) show for the district of Zwickau in Saxony how industrial culture can support either renewal or persistence, and comparable arguments have been made for the infrastructure of port cities (Hein & Schubert, 2021). These studies share one standard. A persistence claim needs a credible comparison, not only a correlation with present-day outcomes.

### 2.2 The 15-minute city and the measurement of access

Accessibility, the ease of reaching opportunities, has long been central to urban analysis (Hansen, 1959; Geurs & van Wee, 2004). The 15-minute city asks whether residents can reach their daily needs, such as shopping, health care, education and green space, within about a quarter of an hour on foot or by bicycle (Moreno et al., 2021). Empirical studies now measure this on real street networks rather than with straight-line buffers (Logan et al., 2022; Omwamba et al., 2025), apply it to particular service types (Moreno et al., 2025) and compare cities at scale. Across thousands of cities, access is higher in central areas than at the edge (Bruno et al., 2024). This is why any set of sites inside the built-up city can seem to "predict" good access.

### 2.3 Testing spatial associations

Two problems are well known in spatial analysis. Nearby observations are not independent, so tests that treat each location as a separate sample overstate certainty (Dormann et al., 2007). And the right comparison for a spatial pattern is often a Monte Carlo null model, which compares the real pattern with many random patterns drawn under the same constraints (Besag & Diggle, 1977). Local indicators of spatial association (Anselin, 1995) describe where values cluster, but they do not test what causes the clustering.

### 2.4 Historical GIS and Earth observation

Historical GIS combines archival information with present-day spatial data (Gregory & Ell, 2007). Earth-observation products now allow settlement growth to be dated consistently. The Global Human Settlement Layer (GHSL) gives built-up surface from Landsat and Sentinel-2 imagery for epochs from 1975 onward (Pesaresi & Politis, 2023; Pesaresi et al., 2024), which separates older from newer development without local building-age records.

## 3. Data and methods

### 3.1 Study areas

Bochum (353,661 residents in the Zensus 2022 grid used here) and Essen (571,031) are neighbouring cities in North Rhine-Westphalia. Essen lies about 15 km west of Bochum. Both grew around coal mining from the mid-19th century. City boundaries come from GADM v4.1 (level 4), which gives no reference date.

<p align="center">
  <img src="../outputs/plots/study_area_bochum.png" width="600">
</p>

**Figure 1.** Bochum with its neighbouring cities and the 2 km buffer within which the walking network and services were downloaded (boundaries from GADM v4.1).

### 3.2 Historical sites

The site layer follows a written rule, and `build_site_layer_v23.py` rebuilds it from the downloaded sources (Wikidata contributors, 2026; Wikipedia contributors, 2026; Stadt Bochum, 2026, n.d.).

**Collieries.** A colliery is in the layer if it has a Wikidata entry whose German name starts with "Zeche", whose coordinate lies inside today's city boundary and which has a German Wikipedia article. Its article's infobox must give working years that overlap 1900 to 1914, and its text must name a shaft. I picked this window before looking at any candidate. It leaves out the small post-war mines and the early adit mines. Where the infobox gave no year, or the text said clearly that the colliery was not working in those years or had no shaft of its own, I decided by reading the article. Each of these decisions is recorded with its reason in `data/sites_v23/colliery_decisions.csv`, and the revision of every article used is recorded too. The point is the Wikidata coordinate. In 89 of the 90 entries whose article has a coordinate, the two lie within 70 m of each other. For Gottfried Wilhelm in Essen they lie 1.4 km apart, and I used the article's coordinate, which is at the shafts. Entries less than 100 m apart count as one site.

**Colonies.** In Bochum, a colony is in the layer if it is a settlement in the city's monument list (open data "Bochum - Denkmäler - Siedlung") and its page on the city's website names a colliery, a mining company or the owner of a named colliery as the builder. Of the 23 listed settlements, 9 meet this rule. Two settlements that were in earlier versions are out. Am Rübenkamp was built by private builders and only later bought by Zeche Hannover, and Dahlhauser Heide is not in the city's settlement layer. Essen has no open monument layer that I could find. There a colony is in the layer if it has a Wikidata entry inside the city whose German name contains "Siedlung" or "Kolonie" and its Wikipedia article says a colliery or mining company built it. This gives 6 colonies. Krupp's steelworks settlements are out. The two cities therefore use different sources for colonies. The reason for every settlement is in `data/sites_v23/colony_decisions.csv`. The Zollvereinsiedlung Heinrich-Lersch-Straße is a borderline case. A housing company built it, although tenancy stayed tied to work at Zeche Zollverein, so it is out.

The layer holds 35 collieries and 9 colonies in Bochum, and 54 collieries and 6 colonies in Essen (Figure 2). Each site is one point, so a large colony counts as much as a single house, such as the Steigerhaus of Siedlung Engelsburg in Bochum.

<p align="center">
  <img src="../outputs/v23/fig2_site_layer_v23.png" width="700">
</p>

**Figure 2.** The v2.3 site layer. Collieries in today's city that were working at some time in 1900 to 1914 and had a shaft, and colonies built by a colliery or mining company.

### 3.3 Street network and services

I downloaded the walking networks and services from OpenStreetMap with OSMnx (Boeing, 2017) for each city boundary buffered by 2 km, so that walks can reach services in the neighbouring towns (16 December 2026, 112,977 nodes in and around Bochum and 103,877 in and around Essen). Doctors' practices and bakeries were added on 17 December 2026. The six everyday needs are these.

- **Food shop.** Supermarket, convenience store or bakery.
- **Doctor.** `amenity=doctors` or `healthcare=doctor`.
- **Pharmacy, school, kindergarten** and **park**.

The buffered area holds 497 food shops, 439 doctors, 136 pharmacies, 245 schools, 341 kindergartens and 386 parks for Bochum, and 590, 309, 164, 426, 436 and 506 for Essen. Polygons count at their centroid. Hospitals and clinics, which earlier versions counted, are left out because they are not daily needs.

Inside the city boundaries this is 8.3 doctors per 10,000 residents in Bochum and 4.1 in Essen, while food shops (8.3 and 7.6) and parks (6.7 and 6.5) have similar rates. For Essen, the city's statistics office lists 1,287 physicians and psychotherapists with a statutory licence in 2024, 365 of them general practitioners and 51 paediatricians (Stadt Essen, n.d.), against 234 doctor points in OpenStreetMap. A practice can hold several doctors, so the two counts are not directly comparable. Still, doctors in Essen are probably mapped less completely than in Bochum.

### 3.4 Accessibility

I snap each service to its nearest node of the buffered network. A multi-source shortest-path search marks every node within 1,125 m of a service of each need (15 minutes at 75 m per minute). A resident has **full access** if all six needs are within reach. I also report how many of the six each resident reaches, and the old "any one service" outcome of earlier versions. Distances to the sites and to the centre are straight-line distances in EPSG:32632. The centre is a point in central Bochum near the Rathaus (7.2162°E, 51.4818°N) and Essen Hauptbahnhof.

### 3.5 Population

Residents come from the Zensus 2022 100 m grid (reference date 15 May 2022, Statistisches Bundesamt, 2024). I use the populated cells whose centre lies inside the city boundary, 6,924 cells in Bochum and 9,755 in Essen. Each cell takes the access of the network node nearest its centre.

### 3.6 Settlement age (Earth observation)

Settlement age comes from GHSL GHS-BUILT-S R2023A (Pesaresi & Politis, 2023), which gives built-up surface per 100 m cell for 1975 and 2020. A cell counts as **post-1975** if its built-up surface in 1975 was less than half its 2020 value. In words, most of its built-up surface today was added after 1975. Cells with no built-up surface in 2020 are left out.

### 3.7 Analyses

1. **Main statistic.** The share of residents without full access within 750 m of a site minus the share among all other residents, in percentage points. A second statistic, the population-weighted Cohen's d of the distance to the nearest site between residents with and without full access, links v2.3 to earlier versions.
2. **Null models.** Two kinds of random site sets, 1,000 each. In the first, the same number of sites is drawn from the populated cells, one by one (seed 42). In the second, the real clusters are kept. Sites within 1 km of each other, chained, form one cluster (28 clusters in Bochum, 37 in Essen, the largest with 6 sites). In each draw every cluster is turned at random and moved as a whole to a random populated cell, and a cluster is drawn again if any of its sites falls outside the city. The second null replaces the one in the plan, which moved the whole set of sites at once and could not be drawn (Entry 22).
3. **Layers.** The tests are run for all sites together, the collieries alone and the colonies alone.
4. **Power.** I made outcomes in which the true difference between residents within 750 m of the real sites and all others is exactly 2, 5, 10 or 15 points, by changing outcomes near the sites at random and keeping all others. For each size I made 200 such outcomes and applied the decision rule with 500 draws per null (seed 43). The share detected is the power. The planted difference always makes access near the sites worse, so the power applies only in that direction.
5. **Urban form.** A population-weighted logistic regression of full access on distance to the nearest site, distance to the centre and the log of residents within 500 m. The coefficient on distance to the site is compared with 1,000 random site sets.
6. **Settlement age.** The share of residents without full access in pre- and post-1975 cells, the share of all residents without full access who live in pre-1975 cells, and the post-1975 term in the regression of item 5.
7. **Extra check, not in the plan.** A population-weighted logistic regression of lacking full access on living within 750 m of a site, distance to the centre and local density, and the share lacking each need near the sites and elsewhere (`exploratory_v23_adjusted_near.py`). I added it after seeing the results, so it is reported as exploratory.
8. **Checks after an independent review, not in the plan.** Full access without doctors, zones of 500, 1,000 and 1,250 m, the collieries that met the rule without reading, mapped services per resident, how the real sites differ from random populated cells, and the model of item 7 with north-south position and settlement age (`exploratory_v23_review_checks.py`, Entry 24). They are exploratory.

The regressions treat each resident as an observation, so their standard errors are too small. I report odds ratios and null-model shares, not p-values.

### 3.8 Decision rule

H1 is supported for a city only if the real difference lies outside the middle 95% of both null models (below the 2.5% point or above the 97.5% point), with full access as the outcome and all sites together. The collieries and colonies alone are reported but are not the headline. I fixed this rule, the outcome, the site rule and the tests before downloading the new data (Entry 21). When I chose the outcome I already knew from the older data that about a third of Bochum's residents and a fifth of Essen's lacked five of the six needs. Three parts changed after the download but before I saw any result (Entry 22). The second null was replaced, and I chose its 1 km cluster distance while looking at where the sites are. The Bochum colony builders came from the city's web pages instead of its PDFs, and the colliery points were checked against the articles only. A bug in the power test was fixed after the first run, and the main results were identical before and after the fix (Entry 23).

### 3.9 Software and reproducibility

The analysis uses Python with OSMnx, NetworkX, GeoPandas, SciPy and statsmodels (Seabold & Perktold, 2010). The v2.3 scripts are run in this order, from the repository root. `run_all.py` runs them all.

1. `scripts/acquisition/download_v23_inputs.py` downloads doctors, bakeries, the Wikidata candidates and the Bochum monument list.
2. `scripts/acquisition/download_v23_articles.py` downloads the Wikipedia articles.
3. `scripts/sites/build_site_layer_v23.py` applies the site rule.
4. `scripts/analysis/robustness_v23.py` runs every test (outputs in `outputs/v23/`).
5. `scripts/analysis/exploratory_v23_adjusted_near.py` runs the extra check, and `scripts/figures/plot_v23_figures.py` draws Figures 2 to 4.
6. `scripts/analysis/exploratory_v23_review_checks.py` runs the checks of Section 4.6.

I ran step 4 on two different machines and every number matched.

## 4. Results

### 4.1 How many residents have full access

**Table 1.** Residents who reach each need, and all six, within a 15-minute walk.

| | Bochum | Essen |
|---|---|---|
| Food shop | 92.4% | 94.8% |
| Doctor | 82.4% | 76.5% |
| Pharmacy | 77.6% | 88.2% |
| School | 84.4% | 92.3% |
| Kindergarten | 92.3% | 97.5% |
| Park | 89.1% | 95.4% |
| **All six (full access)** | **65.0%** | **67.7%** |
| Without full access | 35.0% | 32.3% |
| Without any one service (outcome of v2.2) | 1.61% | 0.62% |

About a third of residents in both cities miss at least one everyday need within 15 minutes. Most of them miss only one or two. Residents reach 5.2 of the six needs on average in Bochum and 5.4 in Essen. With the old outcome, where a single park was enough, the gaps looked tiny.

<p align="center">
  <img src="../outputs/v23/fig3_full_access_v23.png" width="700">
</p>

**Figure 3.** Populated 100 m cells with and without full access, with the sites and the area within 750 m of them.

### 4.2 Residents near the sites against random site sets

**Table 2.** Share of residents without full access within 750 m of the sites and elsewhere, and where the difference falls in the two null models (1,000 draws each).

| | Sites | Residents within 750 m | Without full access, near | Without full access, elsewhere | Difference (points) | Random cells reaching it | Moved clusters reaching it |
|---|---|---|---|---|---|---|---|
| Bochum, all sites | 44 | 42.4% | 34.9% | 35.1% | -0.2 | 10.9% | 18.3% |
| Bochum, collieries | 35 | 38.7% | 32.6% | 36.5% | -3.8 | 27.8% | 28.6% |
| Bochum, colonies | 9 | 10.0% | 37.7% | 34.7% | +3.0 | 20.9% | 28.8% |
| **Essen, all sites** | **60** | **41.9%** | **38.9%** | **27.6%** | **+11.3** | **0.7%** | **0.7%** |
| Essen, collieries | 54 | 39.7% | 39.2% | 27.7% | +11.5 | 0.5% | 0.8% |
| Essen, colonies | 6 | 5.8% | 28.2% | 32.6% | -4.4 | 46.8% | 49.1% |

"Reaching it" is the share of random sets with a difference at least as high as the real one, or at least as low, whichever share is smaller. The rule needs it below 2.5% in both nulls. The middle 95% of random differences for all sites runs from -23.0 to +5.1 points (random cells) and from -23.9 to +8.1 points (moved clusters) in Bochum, and from -21.1 to +8.0 and from -23.4 to +8.2 points in Essen.

In Bochum, residents near the old sites are as likely to lack full access as other residents. The difference is -0.2 points and lies well inside both nulls. Neither the collieries nor the colonies alone stand out. **H1 is not supported in Bochum.**

In Essen, 38.9% of residents within 750 m of a site lack full access, against 27.6% elsewhere. Only 0.7% of random sets reach this difference, in both nulls. **By the decision rule, H1 is supported in Essen.** The difference comes from the 54 collieries. The 6 colonies alone show nothing.

Random sets of sites usually show a negative difference (mean -9.1 points in Bochum and -7.3 in Essen in the first null), because random populated cells lie where people and services are. The real sites in Essen sit far on the other side.

<p align="center">
  <img src="../outputs/v23/fig4_null_models_v23.png" width="700">
</p>

**Figure 4.** The difference for the real sites (line) against 1,000 random site sets in each null model, all sites together.

### 4.3 What the other statistics show

The second statistic does not show the Essen difference. The weighted d of the distance to the nearest site is 0.061 in Essen, and 19.9% of random sets in the first null reach it. In Bochum it is 0.092 (18.3%). The planned urban-form model, which uses distance to the nearest site together with distance to the centre and density, finds nothing in either city (64.5% and 62.8% of random sets give a coefficient at least as low as the real one). So the Essen pattern is a difference between the area within 750 m of the collieries and the rest of the city, not a steady change in access with distance from them.

### 4.4 Power

**Table 3.** Share of planted outcomes that the decision rule detects (200 per size).

| True difference | 2 points | 5 points | 10 points | 15 points |
|---|---|---|---|---|
| Bochum | 0% | 0% | 100% | 100% |
| Essen | 0% | 0% | 100% | 100% |

The test reliably sees a difference of 10 points but not one of 5. The planted differences all make access near the sites worse, so this holds only in that direction. The Bochum result rules out a gap of 10 points or more toward worse access near the sites. It cannot rule out a smaller gap. It also cannot rule out better access near the sites, because the random differences reach down to between -21 and -24 points (the 2.5% points under Table 2). Because each planted difference is exact, the power jumps from 0% to 100%. The jump is set by the upper 97.5% point of the random differences, which is 5.1 and 8.1 points in Bochum and 8.0 and 8.2 in Essen. The Essen difference, 11.3 points, is just above that.

### 4.5 Extra check, not in the plan

When I first described the Essen result, I said it came from the collieries lying at the edge of the city. I had not checked this, and it is not true. Residents near the sites live on average 4.75 km from the centre, against 4.51 km for other residents (Bochum 4.65 against 4.07 km). In a model with distance to the centre and local density, the odds ratio of lacking full access for living within 750 m of a site is 1.86 in Essen (1.67 without the two controls) and 0.89 in Bochum (0.99). The Essen difference does not come from the centre or from density.

**Table 4.** Share of residents lacking each need, within 750 m of the sites and elsewhere, Essen.

| | Food shop | Doctor | Pharmacy | School | Kindergarten | Park |
|---|---|---|---|---|---|---|
| Near the sites | 4.3% | **28.7%** | 13.9% | 5.6% | 1.5% | 4.8% |
| Elsewhere | 5.9% | **19.8%** | 10.3% | 9.2% | 3.2% | 4.5% |

The Essen difference comes mostly from doctors' practices, and a little from pharmacies. For food shops, schools and kindergartens, residents near the sites are better off. In Bochum no need differs by more than 2.4 points between the two groups.

### 4.6 Checks after an independent review, not in the plan

An independent review of v2.3 asked whether the Essen result depends on how doctors are mapped, on the 750 m zone and on the choice of sites. I ran these checks after seeing the main results, so they are exploratory (`exploratory_v23_review_checks.py`, Entry 24).

**Table 5.** The difference in the share without full access, near the sites minus elsewhere, in other set-ups, and how often random site sets reach it (1,000 draws per null).

| Set-up | Bochum, difference (points) | Bochum, random cells / moved clusters reaching it | Essen, difference (points) | Essen, random cells / moved clusters reaching it |
|---|---|---|---|---|
| Main result, six needs, 750 m | -0.2 | 10.9% / 18.3% | +11.3 | 0.7% / 0.7% |
| Five needs, doctors left out | -0.8 | 13.0% / 18.6% | +3.4 | 2.1% / 2.5% |
| Zone of 500 m | +4.6 | 6.8% / 9.7% | +12.9 | 0.6% / 1.1% |
| Zone of 1,000 m | -1.4 | 10.9% / 18.5% | +10.2 | 1.1% / 1.1% |
| Zone of 1,250 m | -2.5 | 12.2% / 20.2% | +8.5 | 2.7% / 2.6% |
| Collieries that met the rule without reading, and the colonies | +0.7 | 11.7% / 14.2% | +13.7 | 0.3% / 1.1% |

Doctors are the weak point. Inside the city boundaries OpenStreetMap holds 8.3 doctors per 10,000 residents in Bochum and 4.1 in Essen (Section 3.3). Without doctors, the Essen difference falls from 11.3 to 3.4 points. It then sits at the edge of the random sets (2.1% and 2.5%) and no longer passes the rule. The Essen result holds for zones of 500 and 1,000 m and weakens at 1,250 m. It also holds, and grows, when the 15 Essen collieries that I added by reading the articles are left out. Bochum stays ordinary in every set-up.

The random sites do not match the real ones on land type. They are drawn from populated cells, but 32% of the real sites lie more than 100 m from any populated cell, and fewer people live around them. The median number of residents within 500 m is 1,695 around the real sites in Bochum against 2,691 around populated cells, and 2,046 against 3,168 in Essen. This is one reason why the random differences are usually negative.

Most Essen collieries lie in the north of the city. Residents near the sites live on average 0.8 km north of the centre, and other residents 0.8 km south of it. When north-south position is added to the model of Section 4.5, the odds ratio for living near a site falls from 1.86 to 1.63. With areas built up after 1975 added as well, it is 1.61. Part of the Essen difference goes with the north of the city, but most of it remains. In Bochum the odds ratio stays below 1 (0.87).

### 4.7 Settlement age

**Table 6.** Residents without full access by settlement age (GHSL).

| | Bochum | Essen |
|---|---|---|
| Pre-1975 cells | 32.2% | 29.1% |
| Post-1975 cells | **56.0%** | **53.7%** |
| Rate ratio, post- to pre-1975 | 1.74 | 1.85 |
| Odds ratio of full access, post-1975 (adjusted) | 0.61 | 0.82 |
| Share of residents without full access who live in pre-1975 cells | 81.1% | 78.6% |

Post-1975 cells hold 11.8% of Bochum's residents and 12.9% of Essen's. Residents there lack full access 1.7 to 1.9 times as often, and the adjusted odds ratio is below 1 in both cities. **H2 is supported.** But most people live in older areas, so about four in five residents without full access live there.

## 5. Discussion

The answer to the research question differs between the two cities. In Bochum, residents near the old mining sites lack full 15-minute access as often as other residents, and the test rules out a gap of 10 points or more toward worse access. In Essen they lack it more often, by 11.3 points, and this passes the test of my plan against two kinds of random site sets.

Three things limit what the Essen result means. First, it is narrow. It shows up as a contrast between the area within 750 m of the collieries and the rest, but not in the distance-based statistics, which were also part of the plan. Second, it comes mostly from doctors' practices, and doctors are the need whose OpenStreetMap mapping is weakest. OpenStreetMap holds about half as many doctors per resident in Essen as in Bochum, and without doctors the difference falls to 3.4 points and no longer passes the rule. I have not compared the doctors with an official register district by district. If doctors are mapped less completely around the northern collieries than elsewhere in Essen, the result could reflect the map rather than the city. Third, it is just above what the test can detect. A difference of this size could appear or vanish with a modest change in the data.

Still, the Essen result is not explained by the two things that explain most patterns of this kind. Residents near the sites do not live much farther from the centre, the difference grows slightly when the centre and density are taken into account, and most of it remains when north-south position is added. Why doctors' practices are rarer around the old collieries of Essen is a question this study cannot answer.

The comparison with earlier versions matters as much as the result. In v2.2, with the "any one service" outcome and a hand-picked list of 17 sites, nothing passed, and only 1.6% of Bochum's residents seemed to lack access. Defining access as the 15-minute city does, and choosing sites by a rule, changed both the size of the gaps and the answer for Essen. A legacy claim in either direction depends on these choices.

The settlement-age result is the clearest. Areas where most built-up surface was added after 1975 have higher rates of missing access in both cities. This fits the familiar pattern of later, lower-density growth. But since most people live in older areas, most residents without full access live there too.

For planning, the evidence supports a modest conclusion. In both cities about a third of residents miss at least one everyday need within a 15-minute walk, most often a doctor or pharmacy in Bochum and a doctor in Essen. The old mining districts as such do not stand out in Bochum. In Essen the areas around the old collieries have fewer mapped doctors within walking distance. The study does not show why, or whether regeneration of these districts would change it.

## 6. Limitations

- **Site layer.** The rule depends on Wikidata and Wikipedia, which are edited by volunteers. A colliery without an entry or an article is missing. The two cities use different sources for colonies. Each site is a point, so a large colony and a single house, such as the Steigerhaus of Siedlung Engelsburg, count the same. The infobox years and the shaft criterion were applied partly by reading, and each such decision is recorded.
- **Doctors and other services.** OpenStreetMap completeness differs between service types and places. Doctors drive the Essen result. OpenStreetMap holds 8.3 doctors per 10,000 residents in Bochum and 4.1 in Essen, and I compared Essen only with the city-wide official count, not district by district. Schools were not checked against the NRW school list. Polygons count at their centroid, so access to large parks is understated.
- **Random sites.** They are drawn from populated cells, while about a third of the real sites lie on former colliery land away from them, with fewer residents around. The nulls therefore compare old colliery land with residential cells. A null drawn from built-up cells would be a fairer comparison.
- **Power.** The test sees gaps of 10 points or more toward worse access near the sites. Smaller gaps, and better access near the sites, cannot be ruled out.
- **Distances and units.** Distances to sites and to the centre are straight-line, and one centre point simplifies two polycentric cities. The 750 m zone and the 1 km cluster distance are single choices. Zones of 500 to 1,000 m give the same picture, and the Essen result weakens at 1,250 m (Section 4.6).
- **Population data.** Zensus grid values are slightly altered for confidentiality and empty cells are not published. The Zensus (2022), network (2026) and GHSL (1975, 2020) dates differ.
- **Settlement age.** The 50% rule is one simple definition, and GHSL is a satellite estimate, not a building-age record. The 1975 epoch is less accurate than recent ones.
- **Boundaries.** GADM v4.1 gives no reference date. The official BKG VG250 boundaries were not used.
- **Scope.** Two cities, one point in time, and no socioeconomic variables.

## 7. Conclusion

Whether a city's coal-mining past is linked to who can walk to everyday services today depends on the city. In Bochum no gap appears. In Essen, residents near the old collieries lack full 15-minute access more often than other residents, by 11.3 points. This passes a test fixed in advance and does not come from the centre or density. But it is narrow, it comes mostly from doctors' practices, which OpenStreetMap maps about half as densely in Essen as in Bochum, and it sits just above what the test can detect. In both cities about a third of residents miss at least one everyday need, and areas built up after 1975 have higher rates, though most affected residents live in older areas. More broadly, a legacy claim in urban accessibility should rest on a measure that matches the concept, a site layer chosen by a rule, a comparison with random sites and a test of what the design can detect.

## 8. Future work

- Check OpenStreetMap doctors against the KV Nordrhein doctor search district by district, starting with the districts around the northern collieries of Essen, and schools against the NRW school list, and rerun the analysis.
- Draw random sites from built-up cells instead of populated cells.
- Replace the 750 m zone with a graded measure.
- Extend the comparison to further Ruhr cities with the same rule.
- Use the official VG250 boundaries and more GHSL epochs.

## 9. Changes from earlier versions

### Version 2.3 (December 2026)

A second review of v2.2 found that the access measure did not match the 15-minute city, that the site list had no written rule, and that the null model ignored how the sites cluster. In v2.3:

- **Outcome.** Full access to all six everyday needs replaces access to any one of eight services. Doctors and bakeries were added, and hospitals and clinics left out. The share of residents without access rises from 1.61% to 35.0% in Bochum and from 0.62% to 32.3% in Essen.
- **Site layer.** A written rule replaces the hand-picked list of 17 Bochum and 8 Essen sites. The layer now has 44 sites in Bochum and 60 in Essen. Prinz Regent, Präsident and Carolinenglück are now in. Am Rübenkamp, Dahlhauser Heide and the two Essen points that I could not verify in v2.2 are no longer used as such.
- **Tests.** A direct statistic, two null models, a two-sided rule and a power test replace the one-sided d-based tests of v2.2.
- **Result.** Bochum is unchanged in substance. In Essen the association now passes the rule (Section 4.2).
- **Checks after review.** Before release, an independent review led to the checks of Section 4.6, a clearer statement of what the power test covers and of what changed after the download, its own reason for every excluded Essen settlement, and the title, which now says "early 20th-century" because the rule selects collieries working in 1900 to 1914.
- **Smaller corrections.** The Görmar and Harfst (2019) study is now described as a study of Zwickau. The unverified count of about 287 Bochum collieries is gone. The "reversed" label of v2.2's Table 2 is gone with that table.

### Version 2.2 (December 2026)

I checked every historical site against heritage records and the sources cited in Section 3.2 of v2.2. In v2.2:

- **Site coordinates.** Two Bochum estates were misplaced in v2.1. Kolonie Hannover lay 1.29 km away in Hordel instead of Günnigfeld, and Siedlung Am Schamberge lay 2.06 km away. I corrected both. All other sites lie within 500 m of their documented location.
- **Results.** I reran all analyses. In Bochum, the real sites now do worse than the average random set at street-node level (57.8% of random sets reach the real d, previously 14.8%). With all services, the share rises from 2.8% to 10.6% for street nodes and from 5.2% to 8.6% for residents. The borderline result of v2.1 is therefore withdrawn. Essen is unchanged. The settlement-age rates do not depend on the sites and are unchanged. The adjusted odds ratios for Bochum change slightly (0.804 and 0.782).
- **Dates, names and sources.** Four dates and several names were corrected, and the mine coordinates are now attributed to the German Wikipedia articles and Huske (2006) rather than Mindat.org. Earlier versions stated that mining in Bochum ended in 1974. This is true only for today's city area (Section 3.2 of v2.2).
- **Hordel.** v2.1 described three sites within 330 m in Hordel. With Kolonie Hannover corrected, two sites lie 49 m apart there.

### Version 2.1 (December 2026)

A further review found that the walking networks and services of v2.0 stopped at the city boundary, although both cities lie in a continuous urban region. In v2.1:

- **Network.** Accessibility is computed on a network and services extended 2 km beyond each city boundary (Section 3.3). The units of analysis are unchanged. The v2.0 results were kept as a sensitivity check (Section 4.8 of v2.1). The conclusions are the same.
- **Bochum, all services.** With the buffered network, this case came close to the decision threshold for residents (94.8%) and was reported as borderline. This result was withdrawn in v2.2 (see above).
- **Settlement age.** I corrected the interpretation. Rates of no access are higher in post-1975 areas, but most residents without access live in older areas in three of the four cases (Section 4.7 of v2.1).
- **Site coverage.** v2.0 stated that three of the four Bochum worker colonies were poorly served. The v2.0 data showed two. With the buffered network, one is. Section 4.4 of v2.1 also noted that three of the 17 sites form one cluster.
- **Wording.** The timing of the decision rule (Section 3.8 of v2.1) and the limited power of the test (Section 4.6 of v2.1) were stated explicitly.

### Version 2.0 (October 2026), changes from version 1.1

Version 1.1 reported the naive comparison (Section 4.2 of v2.0) as evidence of a "path dependency of centrality". When I reviewed the whole project again in October 2026, I found that this claim had never been tested against random locations, and I redesigned the analysis. In summary:

- **Services.** v1.1 stated that 786 point services were used. In fact only the 248 point-mapped services were used. Both definitions are now reported.
- **Local Moran's I.** v1.1 presented Local Moran's I on the binary access variable as independent corroboration ("97.1% of low-access nodes in cold-spot clusters"). For a binary outcome built from contiguous service catchments, this result follows mechanically from how the variable is constructed, so it is no longer used as evidence.
- **Bootstrap description.** The network-block bootstrap of v1.1 was described as limited by network fragmentation. The network is in fact a single connected component. I replaced the bootstrap with a grid-cluster bootstrap and, more importantly, with the null model.
- **Essen.** v1.1 described the Essen result as a partial replication that "strengthens the core idea". With the null model, Essen does not replicate.
- **New data.** Zensus 2022 population and GHSL settlement age were added. The policy claim of v1.1 is now tested, not assumed.

## Data availability and attribution

Code, inputs and outputs are available at [github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE](https://github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE). The downloaded Wikipedia texts and the city's settlement pages are not redistributed. `scripts/acquisition/download_v23_articles.py` downloads the same article revisions again.

- Street network and services: © OpenStreetMap contributors, available under the Open Database Licence (ODbL).
- Population: Zensus 2022, © Statistische Ämter des Bundes und der Länder, Datenlizenz Deutschland – Namensnennung 2.0 (dl-de/by-2-0).
- Built-up surface: GHSL, © European Union 2023, reuse authorised with acknowledgement.
- Site candidates: Wikidata (CC0) and German Wikipedia (CC BY-SA 4.0). Bochum settlements: Stadt Bochum, "Bochum - Denkmäler - Siedlung", dl-de/by-2-0.
- Boundaries: GADM v4.1. GADM files are not redistributed in the repository. A script extracts the city boundaries from a local GADM download.

## Declarations

Sakshi D. Maske: Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review and editing, Visualization. This is a single-author study. This research received no external funding, and I declare no competing interests. All data are public, and the code is in the repository. The full declarations are in `GI_Declarations.md`.

## References

Anselin, L. (1995). Local indicators of spatial association—LISA. *Geographical Analysis*, 27(2), 93–115. https://doi.org/10.1111/j.1538-4632.1995.tb00338.x

Arthur, W. B. (1988). Urban systems and historical path dependence. In J. H. Ausubel & R. Herman (Eds.), *Cities and their vital systems: Infrastructure past, present, and future* (pp. 85–97). National Academy Press. https://nap.nationalacademies.org/read/1093/chapter/5

Besag, J., & Diggle, P. J. (1977). Simple Monte Carlo tests for spatial pattern. *Applied Statistics*, 26(3), 327–333. https://doi.org/10.2307/2346974

Bleakley, H., & Lin, J. (2012). Portage and path dependence. *The Quarterly Journal of Economics*, 127(2), 587–644. https://doi.org/10.1093/qje/qjs011

Boeing, G. (2017). OSMnx: New methods for acquiring, constructing, analyzing, and visualizing complex street networks. *Computers, Environment and Urban Systems*, 65, 126–139. https://doi.org/10.1016/j.compenvurbsys.2017.05.004

Bruno, M., Melo, H. P. M., Campanelli, B., & Loreto, V. (2024). A universal framework for inclusive 15-minute cities. *Nature Cities*, 1(10), 633–641. https://doi.org/10.1038/s44284-024-00119-4

Davis, D. R., & Weinstein, D. E. (2002). Bones, bombs, and break points: The geography of economic activity. *American Economic Review*, 92(5), 1269–1289. https://doi.org/10.1257/000282802762024502

Dormann, C. F., McPherson, J. M., Araújo, M. B., et al. (2007). Methods to account for spatial autocorrelation in the analysis of species distributional data: A review. *Ecography*, 30(5), 609–628. https://doi.org/10.1111/j.2007.0906-7590.05171.x

Geurs, K. T., & van Wee, B. (2004). Accessibility evaluation of land-use and transport strategies: Review and research directions. *Journal of Transport Geography*, 12(2), 127–140. https://doi.org/10.1016/j.jtrangeo.2003.10.005

Görmar, F., & Harfst, J. (2019). Path renewal or path dependence? The role of industrial culture in regional restructuring. *Urban Science*, 3(4), 106. https://doi.org/10.3390/urbansci3040106

Grabher, G. (1993). The weakness of strong ties: The lock-in of regional development in the Ruhr area. In G. Grabher (Ed.), *The embedded firm: On the socioeconomics of industrial networks*. Routledge.

Gregory, I. N., & Ell, P. S. (2007). *Historical GIS: Technologies, methodologies and scholarship*. Cambridge University Press.

Hansen, W. G. (1959). How accessibility shapes land use. *Journal of the American Institute of Planners*, 25(2), 73–76. https://doi.org/10.1080/01944365908978307

Hein, C., & Schubert, D. (2021). Resilience and path dependence: A comparative study of the port cities of London, Hamburg, and Philadelphia. *Journal of Urban History*, 47(2), 389–419. https://doi.org/10.1177/0096144220925098

Huske, J. (2006). *Die Steinkohlenzechen im Ruhrrevier: Daten und Fakten von den Anfängen bis 2005* (3rd ed.). Deutsches Bergbau-Museum Bochum.

Logan, T. M., Hobbs, M. H., Conrow, L. C., Reid, N. L., Young, R. A., & Anderson, M. J. (2022). The x-minute city: Measuring the 10, 15, 20-minute city and an evaluation of its use for sustainable urban design. *Cities*, 131, 103924. https://doi.org/10.1016/j.cities.2022.103924

Martin, R., & Sunley, P. (2006). Path dependence and regional economic evolution. *Journal of Economic Geography*, 6(4), 395–437. https://doi.org/10.1093/jeg/lbl012

Moreno, C., Allam, Z., Chabaud, D., Gall, C., & Pratlong, F. (2021). Introducing the "15-minute city": Sustainability, resilience and place identity in future post-pandemic cities. *Smart Cities*, 4(1), 93–111. https://doi.org/10.3390/smartcities4010006

Moreno, C., Gall, C., Woo, J., Lee, D., & Bencekri, M. (2025). Assessing accessibility of cultural sites through the 15-minute city framework in Seoul. *International Journal of Urban Sciences*, 29(1), 8–39. https://doi.org/10.1080/12265934.2025.2462820

Omwamba, J., Rotaris, L., & Longo, G. (2025). An assessment of proximity in the 15-Minute City: A systematic literature review. *Urban Transitions*, 3, 100012. https://doi.org/10.1016/j.ubtr.2025.100012

OpenStreetMap contributors. (2026). *OpenStreetMap* [Data set, extracts of 16 and 17 December 2026]. https://www.openstreetmap.org

Pesaresi, M., & Politis, P. (2023). *GHS-BUILT-S R2023A – GHS built-up surface grid, derived from Sentinel-2 composite and Landsat, multitemporal (1975–2030)* [Data set]. European Commission, Joint Research Centre. https://doi.org/10.2905/9F06F36F-4B11-47EC-ABB0-4F8B7B1D72EA

Pesaresi, M., Schiavina, M., Politis, P., Freire, S., Krasnodębska, K., Uhl, J. H., Carioli, A., et al. (2024). Advances on the Global Human Settlement Layer by joint assessment of Earth observation and population survey data. *International Journal of Digital Earth*, 17(1). https://doi.org/10.1080/17538947.2024.2390454


Seabold, S., & Perktold, J. (2010). statsmodels: Econometric and statistical modeling with Python. In *Proceedings of the 9th Python in Science Conference* (pp. 92–96).

Stadt Bochum. (2026). *Bochum - Denkmäler - Siedlung* [Data set, Datenlizenz Deutschland – Namensnennung 2.0]. Open Data Ruhr. https://opendata.ruhr/dataset/bochum-denkmal_siedlung

Stadt Essen. (n.d.). *Handbuch Soziales, Gesundheit: Ärzte und Pflegepersonal* [Table F.I.1, 2020 to 2024, data from the Kassenärztliche Vereinigung Nordrhein]. Amt für Statistik, Stadtforschung und Wahlen. https://media.essen.de/media/wwwessende/aemter/12/handbuch_nach_kapiteln/Aerzte_und_Pflegepersonal_2024.pdf

Stadt Bochum. (n.d.). *Denkmalliste der Stadt Bochum: Siedlungen*. https://www.bochum.de/Denkmalschutz-/-Denkmalpflege/Denkmalliste-der-Stadt-Bochum/Siedlungen

Statistisches Bundesamt. (2024). *Zensus 2022: Bevölkerungszahlen in Gitterzellen* [Data set, version 2, 30 September 2024]. https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Zensus2022/_publikationen.html

Wikidata contributors. (2026). *Wikidata* [Data set, retrieved 17 December 2026]. https://www.wikidata.org

Wikipedia contributors. (2026). *Die freie Enzyklopädie, articles on the collieries and settlements of Bochum and Essen* [Revisions listed in data/sites_v23/colliery_decisions.csv, retrieved 17 December 2026]. https://de.wikipedia.org
