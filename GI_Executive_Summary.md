# GHOST INFRASTRUCTURE

### Does 19th-century coal-mining geography still shape who can walk to everyday services? A null-model test in Bochum and Essen

Executive Summary · v2.2 · Sakshi D. Maske

## The problem

Bochum and Essen, in Germany's Ruhr region, grew around coal mines and workers' housing colonies. It is often assumed that this industrial past still decides which neighbourhoods are well served today. If true, it would matter for where cities invest to make everyday services reachable on foot (the "15-minute city").

## The question

Is present-day 15-minute walking access in Bochum and Essen associated with the location of historical coal-mining sites, beyond what general urban form explains? And if not, what does distinguish the places where access is missing?

## Data and method

- **Historical sites:** 13 coal mines and 4 worker colonies in Bochum, and 4 mines and 4 colonies in Essen, compiled from documentary sources as points and checked one by one against heritage records.
- **Accessibility:** the OpenStreetMap pedestrian networks (69,393 and 72,027 street nodes inside the cities), extended 2 km beyond each city boundary so that walks can reach services in neighbouring towns. A location has access if an essential service is within 1,125 m of walking distance (15 minutes). Two service definitions are used: point-mapped services only, and all mapped services.
- **People:** the Zensus 2022 100 m population grid, so that access is counted for residents, not street segments.
- **Settlement age (Earth observation):** GHSL built-up surface for 1975 and 2020, derived from Landsat and Sentinel-2.
- **Key test:** a null model. The real sites are compared with 1,000 random sets of the same number of locations, drawn from the same city's street network (or, for residents, from its populated grid cells). The decision rule was fixed before the population and settlement-age analyses: the legacy claim needs the real sites to beat 95% of random sets, for both service definitions and for residents.

## Findings

| | Bochum | Essen |
|---|---|---|
| Naive effect: street nodes without access are farther from the sites (Cohen's d) | 0.343 | 0.335 |
| Random site sets reaching that effect (street nodes) | 57.8% | 83.7% |
| Random site sets reaching the effect, residents, point / all services | 62.1% / 8.6% | 47.8% / 37.3% |
| Residents without 15-min access (all services) | 1.6% | 0.62% |
| … in areas built up before 1975 / after 1975 (all services) | 1.3% / **4.1%** | 0.30% / **2.6%** |
| Share of residents without access who live in pre-1975 areas (all services) | 70% | 44% |

1. **No mining-specific legacy shown.** The naive pattern is real, but random locations in the built-up city produce it too. The real sites do not pass the 95% threshold in either city, for street nodes or for residents. In half of the eight tests they do worse than the average random set. With only 17 sites the test can detect large effects only. The pattern is consistent with general urban form. Access is good almost everywhere inside the city and weaker at its low-density edge.
2. **Checked site data matter.** A fact audit found two misplaced colony points in Bochum, 1.3 and 2.1 km from their documented locations. With those points, the Bochum all-services result looked borderline. With the corrected points, it is clearly below the threshold.
3. **Access gaps are small for people.** Many street nodes without access lie in low-density areas near the city boundary, where few people live.
4. **Newer areas have higher rates, older areas most of the people.** Residents of areas first built up after 1975 are two to nine times more likely to lack 15-minute access, in both cities and under both service definitions. Because most people live in older areas, most residents without access (68–77% in three of the four cases) still live in areas built up before 1975.

## Why it matters

Legacy claims about cities are easy to make with a simple correlation and hard to defend. This project shows that checked site data, a random-location null model and a population-based outcome can overturn a convincing-looking result. It also shows where gaps actually are: mostly near the city edges, proportionally more often in post-1975 development, and not in the historical mining districts as such.

## Limitations

The study uses a small set of large, well-documented sites as points, which limits the power of the test. Access is a binary measure, and distances to sites are straight-line. It covers two cities at one point in time and includes no socioeconomic data. The settlement-age result is a consistent association, not a causal effect, and the GHSL 1975 layer is less accurate than recent epochs.

## Version note

Version 1.1 of this project reported the naive comparison as evidence of a "path dependency of centrality". An internal review found that this had not been tested against random locations, that only 248 of 786 service features had been used, and that a Local Moran's I result offered as corroboration was mechanically guaranteed. Version 2.0 corrected these points and reported the tested result. Version 2.1 extended the walking network and services 2 km beyond the city boundaries (the earlier networks stopped at the boundary) and corrected the interpretation of the settlement-age result. Version 2.2 corrects the site layer after a fact audit. Two coordinates, five dates and several names were wrong. With the corrected sites, the borderline Bochum result of v2.1 is withdrawn. The conclusions are otherwise unchanged.

---

GitHub: [github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE](https://github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE) · Live dashboard: [ghostinfrastructure-areytvp4x8ofu6l5tosj2z.streamlit.app](https://ghostinfrastructure-areytvp4x8ofu6l5tosj2z.streamlit.app)

**Sakshi D. Maske**, Independent Geospatial Researcher
