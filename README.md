# GHOST INFRASTRUCTURE

**Does 19th-century coal-mining geography still shape who can walk to everyday services? A null-model test in Bochum and Essen, Germany (v2.2)**

[![EarthArXiv](https://img.shields.io/badge/EarthArXiv-Preprint-B7410E.svg)](https://eartharxiv.org/repository/view/14809/) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21761320.svg)](https://doi.org/10.5281/zenodo.21761320)

**Live dashboard:** `https://ghostinfrastructure-areytvp4x8ofu6l5tosj2z.streamlit.app/`

---

## In one paragraph

Bochum and Essen, in the Ruhr, grew around coal mines and the housing colonies built for miners, and people often say this past still decides which neighbourhoods are well served. A plain comparison seems to agree. Street points without 15-minute walking access to essential services lie farther from the old mining sites (Cohen's d = 0.343 in Bochum). I tested that against random places in the same city, and it does not hold. 57.8% of 1,000 random site sets do at least as well in Bochum, and 83.7% in Essen. The real sites do not pass the 95% line I set in advance in either city, for street points or for residents (Zensus 2022 100 m grid). I checked every historical site against heritage records and corrected two misplaced points ([`SITE_AUDIT.md`](./data/historical_maps/SITE_AUDIT.md)). What does mark the gaps, in part, is settlement age. Residents of areas built up after 1975 (GHSL, from satellite data) are two to nine times more likely to lack access, although most residents without access still live in older areas. With all mapped services counted, only 1.6% of Bochum's and 0.62% of Essen's residents lack 15-minute access. The walking network and services run 2 km past each city boundary, so walks can reach services in the next town.

## Research question

*Is present-day 15-minute walking access in Bochum and Essen associated with the location of historical coal-mining sites, beyond what general urban form explains, and, if not, what does distinguish the places where access is missing?*

| Hypothesis | Result |
|---|---|
| **H1** Industrial legacy: real mine and colony sites beat at least 95% of random site sets, for both service definitions and for residents | **Not supported** in either city. Consistent with general urban form |
| **H2** Settlement age: residents of post-1975 development more often lack access | **Supported** in both cities and under both service definitions (as higher rates; most affected residents still live in older areas) |

## Data

| Dataset | Use | Source / licence |
|---|---|---|
| 13 coal mines + 4 worker colonies (Bochum); 4 + 4 (Essen) | Historical sites (points) | de.wikipedia (after Huske 2006), RVR Route Industriekultur, Denkmalliste Stadt Bochum, KuLaDig, GD NRW. Compiled and audited for this project ([`SITE_AUDIT.md`](./data/historical_maps/SITE_AUDIT.md)) |
| OSM pedestrian network + essential services | Network accessibility (1,125 m, 15 min) | © OpenStreetMap contributors, ODbL; city extracts of 18 Jul 2026 (Bochum) and 13 Aug 2026 (Essen); boundary + 2 km extracts of 16 Dec 2026 (both) |
| Zensus 2022, 100 m population grid | Residents per cell | © Statistische Ämter des Bundes und der Länder, dl-de/by-2-0 |
| GHSL GHS-BUILT-S R2023A, 1975 and 2020, tile R3_C19 | Settlement age (Earth observation: Landsat + Sentinel-2) | © European Union, JRC; reuse with acknowledgement |
| GADM v4.1 level 4 | City boundaries | GADM; **not redistributed** (see below) |

## Method

1. **Accessibility:** a node has access if a service is within 1,125 m of network distance, on a network and services extended 2 km beyond the city boundary (v2.1; the boundary-clipped v2.0 results are kept as a sensitivity check). Two service definitions: point-mapped features only (v1), and all features with polygon centroids.
2. **Naive comparison** (v1): Welch's t-test, Cohen's d, and a logit with distance to the centre.
3. **Null model:** 1,000 random site sets drawn from street-network nodes (seed 42).
4. **Urban-form controls:** distance to the city boundary, local street density, a 2 km grid-cluster bootstrap, and leave-one-site-out.
5. **Population weighting:** Zensus cells as the unit, with a null model drawn from populated cells.
6. **Settlement age:** a cell is post-1975 if its GHSL built-up surface in 1975 was below 50% of its 2020 value.

The decision rule was fixed before the population and settlement-age analyses and has not been changed; see [`GI_Development_Log.md`](./GI_Development_Log.md) (Entries 17 to 20).

## Reproduce

```bash
pip install -r requirements.txt
python extract_city_boundaries.py                    # needs your own GADM download, see below
python convert_to_geopackage.py                      # site tables (data/historical_maps/*.csv) to GeoPackage
python download_network_buffered.py                  # network + services, city boundary + 2 km (needs internet; skip if the files exist)
python robustness_v2.py --buffered                   # A-C: null model, urban form, service definition (15-30 min)
python robustness_v2_population.py --buffered        # D: population weighting
python robustness_v2_settlement_age.py --buffered    # E: settlement age (GHSL)
python robustness_v2_residents_breakdown.py --buffered  # where residents without access live
python plot_settlement_age.py --buffered             # Figure 6
python maps/map4_study_area.py                       # Figure 1 (study area, neighbours, locator)
python maps/map3_historical_geography.py             # Figure 2 (sites, Hordel inset)
python maps/map1_ghost_infrastructure.py             # Figure 3 (street-node access, buffered network)
python export_node_access.py                         # node access table for the dashboard explorer
python src/visualization/build_bochum_interactive_map.py  # dashboard interactive map
cd dashboard && streamlit run app.py
```

Main results go to `outputs/robustness_buffer2km/`. Running the same scripts without `--buffered` repeats the analysis with the networks that stop at the city boundary (v2.0); those results are in `outputs/robustness/` and are reported in the paper as a sensitivity check (Section 4.8).

Data notes:

- **GADM (you must add this yourself):** download `gadm41_DEU.gpkg` from https://gadm.org and place it in `data/boundaries/`. GADM's licence does not allow redistribution, so the city boundaries are extracted locally by `extract_city_boundaries.py`. The Bochum maps (`maps/map1_*`, `map3_*`, `map4_*`) also read it for the neighbouring cities and the locator map.
- **Zensus 2022:** the repository includes the official zip `data/population/Zensus2022_Bevoelkerungszahl.zip`. The scripts read it directly; do not commit the unzipped 153 MB CSV.
- **GHSL:** `data/ghsl/` contains the two official tile zips for R3_C19. The scripts read them directly.

All frozen results are in `outputs/robustness_buffer2km/` (main) and `outputs/robustness/` (boundary-clipped check).

## Repository structure

```text
GHOST_INFRASTRUCTURE/
├── GI_Research_Paper.md             # The paper (v2.2)
├── GI_Executive_Summary.md          # Two-page summary
├── GI_Development_Log.md            # Full development history, including the v2 review
├── GI_Declarations.md               # Declarations (.md and .pdf)
├── build_docs_pdf.py                # Makes the PDFs of the documents
├── download_network_buffered.py     # Network + services, city boundary + 2 km
├── robustness_v2*.py                # v2 analyses (A-E) and the residents breakdown
├── plot_settlement_age.py           # Figure 6
├── extract_city_boundaries.py       # Boundaries from your own GADM download
├── outputs/robustness_buffer2km/    # Frozen main results (JSON) and figures
├── outputs/robustness/              # Boundary-clipped check (v2.0)
├── maps/                            # Static map scripts (Bochum + Essen)
├── dashboard/                       # Streamlit dashboard
├── data/                            # Historical sites, OSM network/services, Zensus zip, GHSL zips
└── (v1 scripts)                     # compute_isochrones.py, spatial_correlation_test.py, test_confound.py,
                                     # threshold_sensitivity.py, run_essen_pipeline.py, spatial_clustering_lisa*.py,
                                     # network_block_bootstrap*.py: kept for the record; see paper Section 9
```

## What changed in v2.2

A fact audit checked every historical site against heritage records. Two Bochum colony points were 1.3 and 2.1 km from their documented locations, and four dates and several names were wrong. All were corrected and all analyses were re-run. With the corrected sites, the borderline Bochum all-services result of v2.1 is withdrawn. The real sites do not stand out from random locations in either city. Details: [`SITE_AUDIT.md`](./data/historical_maps/SITE_AUDIT.md), paper Section 9 and `GI_Development_Log.md`, Entry 20.

## What changed in v2.1

The walking networks and services of v2.0 stopped at the city boundary, although Bochum and Essen lie in a continuous urban region. v2.1 extends them 2 km beyond the boundary and keeps the v2.0 results as a sensitivity check. The conclusions were unchanged. Bochum with all services was reported as borderline (withdrawn in v2.2), and the settlement-age result is described more precisely (higher rates in post-1975 areas, but most affected residents live in older areas). Details: paper Section 9 and `GI_Development_Log.md`, Entry 19.

## What changed from v1.1

v1.1 reported the naive comparison as evidence of a "path dependency of centrality". An internal forensic review (October 2026) found that this claim had not been tested against random locations. It also found that only 248 of the 786 OSM service features had been used, and that the Local Moran's I "corroboration" was mechanically guaranteed by the construction of the variable. v2.0 adds the null model, population and settlement-age data, and reports the result as it is. Details: paper Section 9 and `GI_Development_Log.md`, Entries 17–18.

## Licence

Code: MIT. Text, figures and the compiled historical-site data: CC BY 4.0. Third-party data keep their own licences (table above). See [`LICENSE`](./LICENSE). Citation metadata: [`CITATION.cff`](./CITATION.cff).

## Author

**Sakshi D. Maske**, Independent Geospatial Researcher
