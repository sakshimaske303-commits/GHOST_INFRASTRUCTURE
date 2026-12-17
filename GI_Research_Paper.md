# Ghost Infrastructure? Testing Whether 19th-Century Coal-Mining Geography Shapes 15-Minute Walking Access in Bochum and Essen, Germany

**Sakshi D. Maske**

*Independent Geospatial Researcher* · ORCID [0009-0002-5683-5966](https://orcid.org/0009-0002-5683-5966) · sakshimaske303@gmail.com

Version 2.2 (December 2026) · Code and data: [github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE](https://github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE) · This version replaces v2.1. Section 9 lists what changed and why.

## Abstract

Cities of the Ruhr were built around coal mines and workers' housing colonies, and it is often assumed that this industrial past still shapes which neighbourhoods are well served today. This study asks one question. Is present-day 15-minute walking access in Bochum and Essen associated with the location of historical coal-mining sites, beyond what general urban form explains? I compiled seventeen major mine and colony sites in Bochum and eight in Essen from documentary sources and checked each one against heritage records. I modelled walking access to essential services on the OpenStreetMap pedestrian network for the 69,393 and 72,027 street nodes inside the two cities, with the network and services extended 2 km beyond each city boundary so that walks can reach services in neighbouring towns. Residents come from the Zensus 2022 100 m grid, and settlement age from the satellite-derived GHSL built-up surface for 1975 and 2020. A naive comparison suggests a "legacy" effect. Street nodes without access lie farther from the historical sites (Cohen's d = 0.343 in Bochum and 0.335 in Essen). However, a null model shows that random sets of the same number of locations (17 in Bochum, 8 in Essen), drawn 1,000 times from the same street network, reproduce an effect at least this large 57.8% of the time in Bochum and 83.7% in Essen. The real sites do not pass the pre-set 95% threshold in either city, under either service definition, for street nodes or for residents. The apparent legacy signal is therefore consistent with general urban form: almost any location inside the built-up area is close to well-served streets, while gaps are more common at the low-density edge. Settlement age does distinguish the gaps in part. Residents of areas first built up after 1975 are two to nine times more likely to lack 15-minute access than residents of older areas, in both cities. Because most people live in older areas, however, most residents without access (68–77% in three of the four cases) still live in areas built up before 1975. With all mapped services counted, only 1.6% of Bochum's and 0.62% of Essen's residents lack such access. A fact audit of the site layer also showed how fragile such a signal is. Two misplaced colony points in an earlier version had made the Bochum result look close to the threshold. The study shows why claims of industrial legacy need checked site data, a null model and a population-based outcome before they are accepted.

**Keywords:** 15-minute city; walking accessibility; path dependence; historical GIS; null model; Monte Carlo; GHSL; Zensus 2022; Ruhr

## Highlights

- Street points without 15-minute walking access lie farther from Bochum's old coal-mining sites (Cohen's d = 0.343), but 57.8% of 1,000 random sets of places in the same city do as well.
- None of eight tests (two cities, two service definitions, street points and residents) passes the 95% line I set before the population analysis.
- Residents of areas built up after 1975 (GHSL) are 2.2 to 8.8 times more likely to lack access, but in three of four cases most residents without access still live in older areas.
- Counting all mapped services, 1.6% of Bochum's and 0.62% of Essen's residents lack 15-minute walking access.
- A point-by-point check of the historical sites found two colony points 1.3 and 2.1 km off. With them corrected, an earlier borderline result in Bochum disappeared.

---

## 1. Introduction

The Ruhr is one of Europe's classic old-industrial regions. In cities such as Bochum and Essen, collieries, railways and company housing colonies (Zechensiedlungen) set much of the urban pattern between the mid-19th and mid-20th centuries, and the last mines closed decades ago. A common intuition, in planning debates and in the path-dependence literature alike, is that such an industrial past leaves a lasting spatial imprint. Former mining districts may be either neglected or, conversely, may have inherited dense, well-connected urban fabric.

At the same time, the "15-minute city" has become a widely used way to describe everyday accessibility: whether residents can reach essential services within a short walk (Moreno et al., 2021; Logan et al., 2022). If industrial history shapes the city, it could shape this kind of access too.

Testing such a legacy claim is harder than it looks. Historical industrial sites lie inside the built-up city, and access to services is, almost by definition, better inside the built-up city than at its edges. A positive association between proximity to old mines and good access is therefore expected even if the mines themselves played no role. The question is not whether such an association exists, but whether it is larger than what any comparable set of locations would produce.

**Research question.** *Is present-day 15-minute walking access in Bochum and Essen associated with the location of historical coal-mining sites, beyond what general urban form explains, and, if not, what does distinguish the places where access is missing?*

Two hypotheses follow:

- **H1 (industrial legacy).** Access is better near historical mine and colony sites than near comparable random locations in the built-up city, also when access is counted for residents and when urban form is controlled for. *H0:* the real sites are not distinguishable from random built-up locations.
- **H2 (settlement age).** Residents of areas first built up after 1975 are more likely to lack 15-minute access than residents of older areas.

The contribution is twofold. Substantively, the study tests an industrial-legacy claim for walking access in two Ruhr cities with a design that can reject it. Methodologically, it shows how much an apparent legacy effect depends on three choices that are often left implicit: the comparison set (a random-location null model rather than a simple group comparison), the unit of analysis (residents rather than street-network nodes), and the measurement of services. It also adds an Earth-observation layer (GHSL) to locate where access gaps actually are.

The decision rule for interpreting the results (Section 3.8) was fixed before the population-weighted and settlement-age analyses were run.

## 2. Background

### 2.1 Path dependence and the persistence of urban form

Path dependence describes how early, partly accidental decisions lock in later development (Arthur, 1988; Martin & Sunley, 2006). In urban economics, persistence has been tested with natural experiments: Japanese city sizes recovered after wartime bombing (Davis & Weinstein, 2002), and towns at historical portage sites kept their advantage long after portage lost its purpose (Bleakley & Lin, 2012). For the Ruhr, the classic argument is one of institutional and industrial lock-in (Grabher, 1993), and later work examines how industrial culture shapes renewal or persistence (Görmar & Harfst, 2019). Comparable arguments have been made for the infrastructure of port cities (Hein & Schubert, 2021). These studies share a demanding standard: a persistence claim requires a credible counterfactual, not just a correlation with present-day outcomes.

### 2.2 The 15-minute city and the measurement of access

Accessibility, the ease of reaching opportunities, has long been central to urban analysis (Hansen, 1959; Geurs & van Wee, 2004). The 15-minute city frames it as the share of daily needs that residents can reach on foot or by bicycle within about a quarter of an hour (Moreno et al., 2021). Empirical studies increasingly measure it on real street networks rather than with straight-line buffers (Logan et al., 2022; Omwamba et al., 2025), apply it to specific service types (Moreno et al., 2025), and compare cities at scale. In a study of thousands of cities worldwide, accessibility was systematically higher in central areas than at the periphery (Bruno et al., 2024). This centre-periphery gradient is the main reason why any set of sites inside the built-up city can appear to "predict" good access.

### 2.3 Testing spatial associations

Two statistical problems are well known in spatial analysis. First, nearby observations are not independent, so tests that treat each location as a separate sample overstate certainty (Dormann et al., 2007). Second, the right comparison for a spatial pattern is often a Monte Carlo null model: the observed configuration is compared with many randomly generated configurations under the same constraints (Besag & Diggle, 1977). Local indicators of spatial association (Anselin, 1995) describe where values cluster, but on their own they do not test what causes the clustering.

### 2.4 Historical GIS and Earth observation

Historical GIS combines archival information with present-day spatial data (Gregory & Ell, 2007). Earth-observation products now allow settlement growth to be dated consistently across decades. The Global Human Settlement Layer (GHSL) provides built-up surface estimates from Landsat and Sentinel-2 imagery for epochs from 1975 onward (Pesaresi & Politis, 2023; Pesaresi et al., 2024), which makes it possible to distinguish older from newer development without local building-age records.

## 3. Data and methods

### 3.1 Study areas

Bochum (about 354,000 residents in the Zensus 2022 grid used here) and Essen (about 571,000) are neighbouring cities in North Rhine-Westphalia, Germany; Essen lies about 15 km west of Bochum. Both grew around coal mining from the mid-19th century. City boundaries are taken from GADM v4.1 (level 4).

<p align="center">
  <img src="outputs/plots/study_area_bochum.png" width="600">
</p>

**Figure 1.** Bochum, the primary study area, with its neighbouring cities and the 2 km buffer within which the walking network and services were downloaded (boundaries: GADM v4.1).

### 3.2 Historical sites

The site layer is a defined subset, not a full register. Bochum had about 287 collieries over its history, most of them small adit mines. I use the 13 large deep-mining collieries and 4 colliery housing estates (Zechensiedlungen) in Bochum that are documented in the regional and municipal heritage record, the Route Industriekultur of the Regionalverband Ruhr (Themenroute 29) and the monument list of the City of Bochum. For Essen, I compiled 4 collieries and 4 estates in the same way from KuLaDig (the North Rhine-Westphalia cultural-heritage information system) and German Wikipedia. Each site is one point. For a colliery it is one shaft of the main shaft complex, and for an estate it is a point inside the estate. Sites were not digitized from georeferenced historical maps.

I checked every site against these sources and against the German Wikipedia articles on each colliery, which cite Huske (2006). I accepted a point within 500 m of the documented location. Two Bochum estates were further away, and I corrected them: Kolonie Hannover by 1.29 km and Siedlung Am Schamberge by 2.06 km. I also corrected four dates and several names. The full audit, with a source for every site, is in `data/historical_maps/SITE_AUDIT.md`. The last colliery in the pre-1975 city of Bochum, Zeche Hannover, closed in 1973. Zeche Holland in Wattenscheid closed in 1974, and Wattenscheid became part of Bochum in 1975.

<p align="center">
  <img src="outputs/plots/historical_geography.png" width="600">
</p>

**Figure 2.** The 13 coal mines and 4 worker colonies in Bochum, plotted as points on the current city boundary. The inset shows Hordel, where Zeche Hannover and the Am Rübenkamp houses lie 49 m apart.

### 3.3 Street network and services

I downloaded the pedestrian networks from OpenStreetMap with OSMnx (Boeing, 2017). The units of analysis are the street nodes inside each city, taken from the city networks downloaded for v1: Bochum on 18 July 2026 (69,393 nodes, 169,668 edges) and Essen on 13 August 2026 (72,027 nodes, 188,198 edges).

Bochum and Essen lie in a continuous urban region, so a network that stops at the city boundary cuts off services that residents near the boundary can reach on foot in the neighbouring town. I therefore compute accessibility on a second download, made on 16 December 2026, that covers each city boundary buffered by 2 km: 112,977 nodes and 279,420 edges for Bochum, and 103,877 nodes and 269,270 edges for Essen. The buffer is wider than one 15-minute walk (1,125 m), so every service that an in-city node can reach is included. Of the in-city nodes, 69,046 (Bochum) and 71,727 (Essen) were matched to the buffered network by their OpenStreetMap identifier. The remaining 347 and 300 nodes, whose identifiers differ between the two downloads, take the nearest node of the buffered network. Results with the boundary-clipped network of v2.0 are reported as a sensitivity check (Section 4.8).

I requested essential services in eight categories: hospitals, clinics, pharmacies, schools, kindergartens, supermarkets, convenience stores and parks. The buffered download contains 1,435 features in and around Bochum (426 mapped as points) and 1,913 in and around Essen (497 points). Inside the city boundaries, 784 and 1,417 features were found, almost the same as in the summer 2026 downloads (786 and 1,410). I use two service definitions throughout:

- **Point services** (the definition of v1): only features mapped as points. In the summer download this was 248 of 786 features in Bochum and 366 of 1,410 in Essen. In Bochum, every hospital and every park, and most schools, are mapped as polygons, so they are absent from this definition.
- **All services:** every feature, with polygons represented by their centroid.

### 3.4 Accessibility

I snap each service to its nearest node of the buffered network. A multi-source shortest-path search then marks every node within 1,125 m of network distance of at least one service (15 minutes at 75 m per minute). The outcome is binary: access or no access. Distances from each location to the nearest historical site and to the city centre are straight-line (Euclidean) distances in EPSG:32632. The centre is a point in central Bochum (7.2162°E, 51.4818°N, near the Rathaus) and Essen Hauptbahnhof.

### 3.5 Population

Residents are taken from the Zensus 2022 100 m grid (reference date 15 May 2022; Statistisches Bundesamt, 2024). I use the populated cells whose centre lies inside the city boundary: 6,924 cells and 353,661 residents in Bochum, and 9,755 cells and 571,031 residents in Essen. Each cell takes the access value of the network node nearest its centre; the median distance to that node is 22 m in Bochum and 29 m in Essen.

### 3.6 Settlement age (Earth observation)

Settlement age comes from GHSL GHS-BUILT-S R2023A (Pesaresi & Politis, 2023), which gives built-up surface per 100 m cell for 1975 and 2020. A populated cell is classed as **post-1975** if its built-up surface in 1975 was less than half its 2020 value, and as **pre-1975** otherwise. Cells with no built-up surface in 2020 cannot be classified, and I leave them out: 50 cells (418 residents) in Bochum and 69 cells (384 residents) in Essen.

### 3.7 Analyses

1. **Naive comparison (as in v1).** Distance to the nearest site is compared between nodes with and without access, using Welch's t-test and Cohen's d. A logistic regression of access on distance to the nearest site and distance to the centre is also fitted.
2. **Null model.** One thousand random sets of the same number of sites (17 in Bochum, 8 in Essen) are drawn from the street-network nodes, which stand in for "locations in the built-up city" (seed 42). For each set, Cohen's d and the regression coefficient are recomputed. The share of random sets that reach the observed value serves as an empirical p-value.
3. **Urban-form controls and spatial dependence.** The regression adds distance to the city boundary and the number of street nodes within 500 m (an urban-density proxy), and the null model is applied to the resulting coefficient. A grid-cluster bootstrap with 2 km cells (999 resamples) and a leave-one-site-out check address spatial dependence and the influence of individual sites.
4. **Service definition.** Analyses 1 and 2 are repeated with all services.
5. **Population weighting.** For residents, population-weighted Cohen's d is computed, with a null model whose 1,000 random site sets are drawn from populated cells. A population-weighted logistic regression controls for distance to the centre and the number of residents within 500 m. Both service definitions are used.
6. **Settlement age.** The share of residents without access is compared between pre- and post-1975 cells, and the post-1975 flag is added to the population-weighted regression. As a description, the residents without access are also split by settlement age and by distance to the city boundary.
7. **City-boundary check.** Analyses 1 to 6 are repeated with the boundary-clipped network and services of v2.0.

### 3.8 Decision rule

H1 is supported for a city only if the real sites beat at least 95% of random site sets, consistently across both service definitions **and** in the population-weighted analysis. Otherwise, the result is reported as "consistent with general urban form" or as mixed. I wrote the rule after the street-node analyses (1 to 4 in Section 3.7) had been run, when the one street-node result above the 95% line at that time (Bochum, all services, with the uncorrected site layer) was already known, and before the population-weighted and settlement-age analyses (5 and 6) were run. I have not changed it since. Version 2.1 corrected a measurement problem, the cut-off of the network at the city boundary (Section 3.3), and re-ran all analyses with the same specification and the same rule. Version 2.2 corrected the site layer after a fact audit (Section 3.2) and again re-ran all analyses with the same specification and rule. The timeline is recorded in the development log (`GI_Development_Log.md`, Entries 17 to 20).

### 3.9 Software and reproducibility

The analysis uses Python with OSMnx, NetworkX, GeoPandas, SciPy and statsmodels (Seabold & Perktold, 2010); Local Moran's I in v1 used PySAL (Rey et al., 2022). All scripts, inputs and frozen outputs are in the project repository: `download_network_buffered.py` (buffered network and services), `robustness_v2.py`, `robustness_v2_population.py`, `robustness_v2_settlement_age.py` and `robustness_v2_residents_breakdown.py`, each run with the `--buffered` option for the main results (outputs in `outputs/robustness_buffer2km/`) and without it for the boundary-clipped check (outputs in `outputs/robustness/`).

## 4. Results

### 4.1 Coverage: street nodes versus residents

With point services, 86.6% of Bochum's street nodes and 89.1% of Essen's have 15-minute access. With all services, these figures rise to 97.1% and 97.9%. Counted for residents, the gaps are smaller still:

**Table 1.** Share of residents without 15-minute access.

| | Bochum | Essen |
|---|---|---|
| Point services | 10.8% (38,311 residents) | 5.3% (30,290) |
| All services | 1.6% (5,684) | 0.62% (3,535) |

Many street nodes without access lie where few or no people live. In Bochum, the median distance to the city boundary is 1,140 m for nodes without access versus 1,909 m for nodes with access, and the median number of street nodes within 500 m is 253 versus 566.

<p align="center">
  <img src="outputs/plots/ghost_infrastructure_overlay.png" width="650">
</p>

**Figure 3.** Bochum street nodes with (green) and without (red) 15-minute access to a point-mapped service, with the historical sites. Access is computed on the walking network extended 2 km beyond the city boundary; 13.4% of street nodes lack access.

### 4.2 The naive comparison

In Bochum, nodes without access lie on average 1,675 m from the nearest historical site, versus 1,409 m for nodes with access (Welch's t = 24.851, Cohen's d = 0.343). In Essen, the figures are 3,693 m versus 3,134 m (t = 23.395, d = 0.335).

The regression coefficient for distance to the nearest site, controlling for distance to the centre, is -3.51e-4 per metre in Bochum. In Essen it is +1.35e-4, so there the sign reverses. Taken at face value, the Bochum numbers look like evidence for an industrial legacy.

### 4.3 Null model: real sites versus random locations

**Table 2.** Real sites compared with 1,000 random site sets drawn from the street network.

| | Bochum | Essen |
|---|---|---|
| Observed Cohen's d (point services) | 0.343 | 0.335 |
| Mean d of random sets [5th–95th percentile] | 0.393 [0.038, 0.774] | 0.618 [0.082, 1.045] |
| Random sets with a positive "reversed" effect | 97.2% | 96.8% |
| Random sets with d ≥ observed | **57.8%** | **83.7%** |
| Random sets with a coefficient ≤ observed (centre controlled) | 44.8% | 84.6% |

Almost every random set of locations shows the "reversed" pattern. The real sites do worse than the average random set in both cities. In Bochum, more than half of the random sets do at least as well.

<p align="center">
  <img src="outputs/robustness_buffer2km/null_model.png" width="750">
</p>

**Figure 4.** Cohen's d for 1,000 random site sets (bars) and for the real historical sites (line), street-node level, point services.

### 4.4 Urban form and spatial dependence

Adding distance to the boundary and local street density shrinks the Bochum coefficient from -3.51e-4 to -1.03e-5, close to zero. Random site sets reach that value 41.2% of the time (Essen: -3.15e-5, 39.0%). The grid-cluster bootstrap gives a 95% interval for the raw distance difference of [-35 m, 606 m] in Bochum (52 cells) and [-28 m, 1,154 m] in Essen (75 cells), so in both cities the interval includes zero. Leaving out one site at a time gives d between 0.136 and 0.613 in Bochum, and between -0.076 and 0.458 in Essen. In Essen a single site, Zeche Vereinigte Helene & Amalie, carries the effect: without it, d falls to -0.076.

The sites themselves are not uniformly well served. In Bochum, 4 of the 17 sites have fewer than half of the street nodes within 750 m covered: Zeche Hannover (46.5%), Zeche Vereinigte Engelsburg (33.6%), Zeche Neu-Iserlohn (42.3%) and Siedlung Am Schamberge (0.0%). In Essen, one site does, Zeche Pörtingsiepen (9.2%). Zeche Hannover and Am Rübenkamp (51.0%) lie 49 m apart in Hordel, so that place is counted twice.

### 4.5 Service definition

With all services, Bochum's naive effect becomes larger (d = 1.366), and the real sites beat 89.4% of random sets (random sets with d ≥ observed: 10.6%). This is the strongest node-level result, but it does not reach the 95% line. In Essen, the real sites remain unremarkable (d = 0.442; 80.3% of random sets reach it).

### 4.6 Population-weighted results

**Table 3.** Residents: real sites compared with 1,000 random site sets drawn from populated cells.

| | Bochum, point | Bochum, all | Essen, point | Essen, all |
|---|---|---|---|---|
| Weighted d, real sites | 0.152 | 0.942 | 0.349 | 0.953 |
| Mean d of random sets | 0.244 | 0.375 | 0.328 | 0.704 |
| Random sets with d ≥ real | 62.1% | 8.6% | 47.8% | 37.3% |
| Random sets with coefficient ≤ real (centre and resident density controlled) | 73.4% | 10.4% | 49.5% | 21.1% |

None of the four cases reaches the 95% line. The closest is Bochum with all services, where the real sites beat 91.4% of random sets. With point services, the same sites beat only 37.9%, and in the regression with point services the coefficient has the opposite sign in both cities. **H0 is not rejected in either city.**

The test also has limited power. With 17 or 8 sites, the random distributions are wide: at street-node level, the 5th–95th percentile range of d is 0.04 to 0.77 in Bochum. A real but moderate legacy effect would often fall inside this range. "Not rejected" therefore means that the data do not show a mining-specific effect, not that such an effect is shown to be absent.

<p align="center">
  <img src="outputs/robustness_buffer2km/null_model_population.png" width="750">
</p>

**Figure 5.** Population-weighted null model for both cities and both service definitions.

### 4.7 Settlement age

**Table 4.** Residents without 15-minute access by settlement age (GHSL).

| | Bochum, point | Bochum, all | Essen, point | Essen, all |
|---|---|---|---|---|
| Pre-1975 cells | 9.5% | 1.3% | 4.1% | 0.30% |
| Post-1975 cells | **20.7%** | **4.1%** | **13.2%** | **2.6%** |
| Odds ratio of access, post-1975 (adjusted) | 0.804 | 0.782 | 0.906 | 0.356 |
| Share of residents without access who live in pre-1975 cells | 77.4% | 70.0% | 67.7% | 43.8% |

Post-1975 cells hold 11.8% of Bochum's residents and 12.9% of Essen's. In all four cases, these residents are two to nine times more likely to lack 15-minute access (2.2, 3.2, 3.2 and 8.8 times), and the adjusted odds ratio is below 1. **H2 is supported.** Three qualifications apply. First, the rate is higher in newer areas, but most people live in older areas, so in three of the four cases most residents without access (68–77%) still live in areas built up before 1975. Second, after adjusting for distance to the centre, resident density and distance to the sites, the difference is much smaller than the raw rates suggest in three of the four cases (odds ratios 0.80, 0.78 and 0.91); only Essen with all services shows a large adjusted difference (0.36). Third, the difference is not a boundary artefact: among residents living more than 1,125 m from the city boundary, the rates in post-1975 cells are still 1.8 to 13 times those in pre-1975 cells. The regression treats each resident as an observation and ignores spatial dependence, so its p-values are over-confident and are not used; the consistent direction and the size of the rate differences carry the result.

<p align="center">
  <img src="outputs/robustness_buffer2km/settlement_age.png" width="700">
</p>

**Figure 6.** Share of residents without 15-minute access in areas built up before and after 1975.

### 4.8 Sensitivity: networks clipped at the city boundary

**Table 5.** Main results with the buffered network and with the boundary-clipped network of v2.0, both with the corrected site layer.

| | Bochum, clipped | Bochum, buffered | Essen, clipped | Essen, buffered |
|---|---|---|---|---|
| Residents without access, point services | 11.7% | 10.8% | 5.6% | 5.3% |
| Residents without access, all services | 2.1% | 1.6% | 0.69% | 0.62% |
| Random sets with d ≥ real, street nodes, point services | 67.7% | 57.8% | 83.1% | 83.7% |
| Random sets with d ≥ real, street nodes, all services | 10.6% | 10.6% | 77.7% | 80.3% |
| Random sets with d ≥ real, residents, point services | 71.2% | 62.1% | 43.0% | 47.8% |
| Random sets with d ≥ real, residents, all services | 10.6% | 8.6% | 41.3% | 37.3% |
| Residents without access (all services) living within 1,125 m of the boundary | 72.4% | 64.4% | 55.5% | 50.1% |

Allowing walks to cross the city boundary lowers the share of residents without access in Bochum from 11.7% to 10.8% (point services) and from 2.1% to 1.6% (all services), and slightly less in Essen. Because the services inside the cities were almost unchanged between the two downloads (Section 3.3), this difference comes from services just across the boundary. The conclusions do not change: under the decision rule, H1 is not supported with either network, and the settlement-age difference holds with both (`outputs/robustness/` and `outputs/robustness_buffer2km/`). Even with the buffer, about half or more of the residents without access (all services) live within one 15-minute walk of the city boundary, compared with 28% of all residents in Bochum and 23% in Essen, so the remaining gaps are concentrated at the edge of the cities.

## 5. Discussion

The answer to the research question is: not under the test applied here. In neither city do historical coal-mining sites pass the pre-set test of being associated with 15-minute access beyond what general urban form explains. The naive result that motivated v1 of this study is real as a description: places near the old sites do have better access on average. But it is not specific to mining. Almost any set of locations inside the built-up city produces a similar pattern, because access is better inside the city than at its low-density edges, and the historical sites lie inside the city. With the corrected site layer, none of the eight null-model tests (two cities, two service definitions, street nodes and residents) passes the threshold, and in half of them the real sites do worse than the average random set. With only 17 sites, the test still cannot rule out a moderate effect.

The fact audit is part of the result. In v2.1, two estates were placed 1.3 and 2.1 km from their documented locations. With those points, Bochum with all services came within a fraction of a percentage point of the 95% line for residents. With the corrected points, it is at 91.4%, and with point services the real sites fall below the average random set. A legacy signal that depends on two misplaced points is not a robust signal. Historical site layers built from secondary sources should be checked point by point before they are used as exposure measures.

Two parts of the result are robust. First, the unit of analysis matters a great deal. Many street nodes without access lie in low-density areas near the city boundary, where few people live. Counted for residents, access gaps shrink to a few percent. Second, residents of areas first built up after 1975 are consistently more likely to lack walking access. This fits the familiar pattern of later, lower-density and more car-oriented growth at the city edge, although the data here describe where gaps are, not why. Higher rates in newer areas do not mean that most affected residents live there: in three of the four cases, most residents without access live in older areas.

Path-dependence arguments are not refuted by this study; the historical layer is too thin for that (Section 6). What the study shows is that, for walking access in these two cities, a simple proximity test cannot separate an industrial legacy from general urban form. A credible legacy claim would need a counterfactual comparable to those used in the persistence literature (Davis & Weinstein, 2002; Bleakley & Lin, 2012), not only a correlation.

For planning, the evidence supports a modest conclusion. Gaps in 15-minute access are concentrated near the city edges (Section 4.8). They are proportionally more common in post-1975 development, but in absolute numbers most affected residents live in older areas. The historical mining districts as such do not stand out. The analysis does not show that heritage-led regeneration of mining districts is unnecessary or that it would improve access.

## 6. Limitations

- **Historical layer.** Only 17 (Bochum) and 8 (Essen) large sites were used, from secondary sources and as points. Their selection favours well-documented heritage sites, which may themselves be the ones best integrated into today's city. Two Bochum sites lie 49 m apart. Two coordinates could not be confirmed independently (Zeche Hasenwinkel and Am Rübenkamp), and two Essen collieries had several shaft sites. For these two, the point used lies 1.4 and 2.8 km from the shaft in the German Wikipedia article and has not yet been checked against its cited record. A fuller register, mapped footprints, or historical rail and road networks could change the exposure measure.
- **Statistical power.** With so few sites, the null model can detect only large effects (Section 4.6). The result is a failure to find a mining-specific effect, not proof that none exists.
- **Accessibility measure.** Access is binary (at least one service of any type within 1,125 m), all services are weighted equally, and polygon services are represented by centroids rather than entrances. OSM completeness and tagging style differ between cities, which is one reason why both service definitions are reported. The buffered network and services were downloaded about five months after the city networks; inside the cities the number of services is almost unchanged.
- **Distances.** Distances to sites and to the centre are straight-line. A single centre point simplifies two polycentric cities.
- **Population data.** Zensus grid values are slightly perturbed for confidentiality (cell-key method) and empty cells are not published. The Zensus (2022), network (2026) and GHSL (1975 and 2020) dates differ.
- **Settlement age.** The 50% rule is one simple definition of post-1975 development, and GHSL built-up surface is a satellite-derived estimate, not a building-age record. The 1975 epoch is based on older Landsat imagery and is less accurate than recent epochs, so some cells may be misclassified. The settlement-age result is a consistent association, not a causal effect, and its regression p-values are over-confident.
- **Scope.** Two cities, one point in time, and no socioeconomic variables (income, age structure, car ownership).

## 7. Conclusion

A widely held intuition, that a city's coal-mining past shapes who can walk to everyday services today, is not supported by a test against random locations in Bochum or Essen. The apparent legacy signal is consistent with general urban form. An earlier, borderline Bochum result depended on two misplaced site points and disappeared when they were corrected. Access gaps are small when all mapped services are counted. They are more common near the city edges and, proportionally, in areas built up after 1975, although most affected residents live in older areas. More broadly, legacy claims in urban accessibility should rest on checked site data and be tested against a null model and on a population basis before they are accepted.

## 8. Future work

- Expand the historical layer: full mine registers, mapped site footprints, and historical rail and road networks from georeferenced maps.
- Extend the comparison to further Ruhr cities with the same design.
- Use a graded accessibility measure (number of service types, travel time) and socioeconomic data from the Zensus grid.
- Model settlement age with additional GHSL epochs to track when access gaps emerged.

## 9. Changes from earlier versions

### Version 2.2 (December 2026)

I checked every historical site against heritage records and the sources cited in Section 3.2. In v2.2:

- **Site coordinates.** Two Bochum estates were misplaced in v2.1. Kolonie Hannover lay 1.29 km away in Hordel instead of Günnigfeld, and Siedlung Am Schamberge lay 2.06 km away. I corrected both. All other sites lie within 500 m of their documented location.
- **Results.** I reran all analyses. In Bochum, the real sites now do worse than the average random set at street-node level (random sets with d ≥ observed: 57.8%, previously 14.8%). With all services, the share rises from 2.8% to 10.6% for street nodes and from 5.2% to 8.6% for residents. The borderline result of v2.1 is therefore withdrawn. Essen is unchanged. The settlement-age rates do not depend on the sites and are unchanged. The adjusted odds ratios for Bochum change slightly (0.804 and 0.782).
- **Dates, names and sources.** Four dates and several names were corrected, and the mine coordinates are now attributed to the German Wikipedia articles and Huske (2006) rather than Mindat.org. Earlier versions stated that mining in Bochum ended in 1974. This is true only for today's city area (Section 3.2).
- **Hordel.** v2.1 described three sites within 330 m in Hordel. With Kolonie Hannover corrected, two sites lie 49 m apart there.

### Version 2.1 (December 2026)

A further review found that the walking networks and services of v2.0 stopped at the city boundary, although both cities lie in a continuous urban region. In v2.1:

- **Network.** Accessibility is computed on a network and services extended 2 km beyond each city boundary (Section 3.3). The units of analysis are unchanged. The v2.0 results are kept as a sensitivity check (Section 4.8); the conclusions are the same.
- **Bochum, all services.** With the buffered network, this case came close to the decision threshold for residents (94.8%) and was reported as borderline. This result was withdrawn in v2.2 (see above).
- **Settlement age.** The interpretation was corrected: rates of no access are higher in post-1975 areas, but most residents without access live in older areas in three of the four cases (Section 4.7).
- **Site coverage.** v2.0 stated that three of the four Bochum worker colonies were poorly served; the v2.0 data showed two. With the buffered network, one is. Section 4.4 now also notes that three of the 17 sites form one cluster.
- **Wording.** The timing of the decision rule (Section 3.8) and the limited power of the test (Section 4.6) are now stated explicitly.

### Version 2.0 (October 2026), changes from version 1.1

Version 1.1 reported the naive comparison (Section 4.2) as evidence of a "path dependency of centrality". When I reviewed the whole project again in October 2026, I found that this claim had never been tested against random locations, and I redesigned the analysis. In summary:

- **Services.** v1.1 stated that 786 point services were used; in fact only the 248 point-mapped services were used. Both definitions are now reported.
- **Local Moran's I.** v1.1 presented Local Moran's I on the binary access variable as independent corroboration ("97.1% of low-access nodes in cold-spot clusters"). For a binary outcome built from contiguous service catchments, this result follows mechanically from how the variable is constructed, so it is no longer used as evidence.
- **Bootstrap description.** The network-block bootstrap of v1.1 was described as limited by network fragmentation. The network is in fact a single connected component; the bootstrap is replaced here by a grid-cluster bootstrap and, more importantly, by the null model.
- **Essen.** v1.1 described the Essen result as a partial replication that "strengthens the core idea". With the null model, Essen does not replicate.
- **New data.** Zensus 2022 population and GHSL settlement age were added; the policy claim of v1.1 is now tested rather than asserted.

## Data availability and attribution

Code, inputs and outputs are available at [github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE](https://github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE).

- Street network and services: © OpenStreetMap contributors, available under the Open Database Licence (ODbL).
- Population: Zensus 2022, © Statistische Ämter des Bundes und der Länder, Datenlizenz Deutschland – Namensnennung 2.0 (dl-de/by-2-0).
- Built-up surface: GHSL, © European Union 2023, reuse authorised with acknowledgement.
- Boundaries: GADM v4.1. GADM files are not redistributed in the repository; a script extracts the city boundaries from a local GADM download.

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

OpenStreetMap contributors. (2026). *OpenStreetMap* [Data set; extracts of 18 July 2026 (Bochum) and 13 August 2026 (Essen)]. https://www.openstreetmap.org

Pesaresi, M., & Politis, P. (2023). *GHS-BUILT-S R2023A – GHS built-up surface grid, derived from Sentinel-2 composite and Landsat, multitemporal (1975–2030)* [Data set]. European Commission, Joint Research Centre. https://doi.org/10.2905/9F06F36F-4B11-47EC-ABB0-4F8B7B1D72EA

Pesaresi, M., Schiavina, M., Politis, P., Freire, S., Krasnodębska, K., Uhl, J. H., Carioli, A., et al. (2024). Advances on the Global Human Settlement Layer by joint assessment of Earth observation and population survey data. *International Journal of Digital Earth*, 17(1). https://doi.org/10.1080/17538947.2024.2390454

Regionalverband Ruhr. (n.d.). *Route Industriekultur, Themenroute 29: Bochum. Industriekultur im Herzen des Reviers*. https://e-pflicht.ulb.hhu.de/download/pdf/386568

Rey, S. J., Anselin, L., Amaral, P., et al. (2022). The PySAL ecosystem: Philosophy and implementation. *Geographical Analysis*, 54(3), 467–487. https://doi.org/10.1111/gean.12276

Seabold, S., & Perktold, J. (2010). statsmodels: Econometric and statistical modeling with Python. In *Proceedings of the 9th Python in Science Conference* (pp. 92–96).

Stadt Bochum. (n.d.). *Denkmalliste der Stadt Bochum: Siedlungen*. https://www.bochum.de/Denkmalschutz-/-Denkmalpflege/Denkmalliste-der-Stadt-Bochum/Siedlungen

Statistisches Bundesamt. (2024). *Zensus 2022: Bevölkerungszahlen in Gitterzellen* [Data set, version 2, 30 September 2024]. https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Zensus2022/_publikationen.html
