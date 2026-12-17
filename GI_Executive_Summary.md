# GHOST INFRASTRUCTURE

*Does 19th-Century Coal-Mining Geography Still Shape Who Can Walk to Everyday Services? A Null-Model Test in Bochum and Essen*

**Executive Summary** · Sakshi D. Maske · ORCID [0009-0002-5683-5966](https://orcid.org/0009-0002-5683-5966) · Version 2.2

---

## Problem

Bochum and Essen, in Germany's Ruhr region, grew around coal mines and the housing colonies built for miners. People often say this past still decides which neighbourhoods are well served today. If that were true, it would matter for where a city puts money to make shops, schools and doctors reachable on foot. But the old sites lie inside the built-up city, and almost every place inside the city has better access than its thinly built edge. So places near old mines will look well served even if the mines played no part.

## Research Question

Is 15-minute walking access in Bochum and Essen today linked to where the old coal mines and colonies were, beyond what the shape of the city already explains?

- **RQ1:** Do the real mine and colony sites have better access than random places in the same city, for street points and for residents?
- **RQ2:** If not, what does mark the places where access is missing?

## Data and Method

- **Historical sites:** 13 coal mines and 4 worker colonies in Bochum, 4 and 4 in Essen, as points. I checked every site against the heritage record and corrected two misplaced colony points.
- **Walking access:** the OpenStreetMap walking network (69,393 street points inside Bochum, 72,027 inside Essen), extended 2 km past each city boundary so that walks can reach services in the next town. A place has access if an essential service is within 1,125 m along the network, which is 15 minutes at 75 m a minute. I use two definitions, point-mapped services only and all mapped services.
- **Residents:** the Zensus 2022 100 m population grid, so that access is counted for people, not only for street points.
- **Settlement age:** the GHSL built-up surface for 1975 and 2020, made from Landsat and Sentinel-2.
- **Main test:** the real sites against 1,000 random sets of the same number of places from the same city. I wrote the decision rule before the population and settlement-age steps. The legacy idea holds only if the real sites beat 95% of random sets with both service definitions and for residents.

## Findings

| Analysis | Result |
|---|---|
| Plain comparison | Street points without access lie farther from the old sites (Cohen's d = 0.343 in Bochum, 0.335 in Essen) |
| Random places, street points | 57.8% of random sets do at least as well as the real sites in Bochum, 83.7% in Essen. With all services, 10.6% and 80.3% |
| Random places, residents | 62.1% (point services) and 8.6% (all services) in Bochum, 47.8% and 37.3% in Essen. None of the eight tests passes the 95% line |
| Shape of the city | With distance to the boundary and street density added, the Bochum site coefficient is close to zero (p = 0.50) |
| Residents without access | 10.8% in Bochum and 5.3% in Essen with point services, 1.6% and 0.62% with all services |
| Settlement age | With all services, 1.3% of Bochum's residents in older areas lack access against 4.1% in areas built up after 1975 (Essen 0.30% against 2.6%). Across the four cases the rate is 2.2 to 8.8 times higher in newer areas |
| Who the gaps affect | Most residents without access still live in older areas in three of four cases (with all services, 70% in Bochum, 44% in Essen) |
| Site check | Two colony points were 1.3 and 2.1 km off. With them corrected, an earlier borderline Bochum result (94.8%) fell to 91.4% |

## What It Means

The old mining sites do not stand out. Almost any set of places inside the built-up city shows the same pattern, because access is good inside the city and weaker at its edge. For people, the gaps are small. They sit mostly near the city edge, and they are more common in areas built up after 1975, although most of the people affected live in older areas.

For anyone who wants to test a legacy like this, the study suggests three things. Check every historical point against a source before using it, because two wrong points made a borderline result here. Compare the real sites with random places in the same city. And count residents, not only street points.

## Limitations

There are only 17 sites in Bochum and 8 in Essen, as points, so the test can only show a large effect. Two Essen points are not yet checked against their cited records. Access is a yes-or-no measure, every service type counts the same, and the distance to the sites is a straight line. The study covers two cities at one point in time and has no data on income or car ownership. The settlement-age result is an association, not a cause, and the 1975 GHSL layer is less accurate than the recent ones.

## Earlier Versions

Version 1.1 read the plain comparison as a "path dependency of centrality". It was never tested against random places, it used only 248 of 786 service features, and its Local Moran's I support appears by construction. Version 2.0 added the random-place test, residents and settlement age. Version 2.1 extended the network 2 km past the city boundary. Version 2.2 corrected the site layer, and the borderline Bochum result of version 2.1 is withdrawn. The Development Log lists each change.

---

**GitHub:** github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE | **Live Dashboard:** ghostinfrastructure-areytvp4x8ofu6l5tosj2z.streamlit.app

Sakshi D. Maske · Independent Geospatial Researcher
