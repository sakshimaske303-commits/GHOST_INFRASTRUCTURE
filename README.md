# GHOST INFRASTRUCTURE

**Are early 20th-century coal-mining sites linked to who can walk to everyday services? A null-model test in Bochum and Essen, Germany (v2.3)**

[![EarthArXiv](https://img.shields.io/badge/EarthArXiv-Preprint-B7410E.svg)](https://eartharxiv.org/repository/view/14809/) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.21761320.svg)](https://doi.org/10.5281/zenodo.21761320)

**Live dashboard:** `https://ghostinfrastructure-areytvp4x8ofu6l5tosj2z.streamlit.app/`

---

## In one paragraph

Bochum and Essen, in the Ruhr, grew around coal mines and the housing colonies built for miners, and people often say this past still decides which neighbourhoods are well served. I asked whether residents who live near the old mining sites are more or less likely than other residents to miss everyday needs within a 15-minute walk. A resident has full access if a food shop, a doctor, a pharmacy, a school, a kindergarten and a park are all within 1,125 m on the walking network. By that measure 35.0% of Bochum's residents and 32.3% of Essen's lack full access. I chose the historical sites by a written rule (35 collieries and 9 colonies in Bochum, 54 and 6 in Essen) and fixed the tests before downloading the data. Three parts changed after the download but before I saw any result. In Bochum, residents within 750 m of a site lack full access as often as other residents (34.9% against 35.1%). In Essen they lack it more often (38.9% against 27.6%), and only 0.7% of random site sets reach this difference, so the fixed rule is met. In an extra check the Essen difference stays when the centre and density are taken into account. But it comes mostly from doctors' practices, and OpenStreetMap holds about half as many doctors per resident in Essen as in Bochum. Without doctors the difference falls to 3.4 points and no longer passes the rule. It is also a near-or-not contrast rather than a change with distance, and it is just above the 10 points that the test can see. The test only covers worse access near the sites. Areas where most built-up surface was added after 1975 (GHSL) have higher rates, but about four in five residents without full access live in older areas. All results are descriptive associations, not causes.

## Research question

*Are residents who live near the historical coal-mining sites of Bochum and Essen more or less likely than other residents to lack full 15-minute walking access, beyond what comparable sets of places would show, and which places lack access?*

| Hypothesis | Result |
|---|---|
| **H1** Industrial legacy: the share without full access near the sites differs from random site sets (outside the middle 95% of both nulls) | **Not supported** in Bochum. **Supported** in Essen, mostly through doctors' practices and only for the collieries. Doctors look under-mapped in Essen, and without them the rule is not met |
| **H2** Settlement age: residents of areas built up mostly after 1975 more often lack full access | **Supported** in both cities (as higher rates. Most affected residents still live in older areas) |

## Data

| Dataset | Use | Source / licence |
|---|---|---|
| Collieries and colonies by a written rule (`build_site_layer_v23.py`) | Historical sites (points) | Wikidata (CC0), German Wikipedia (CC BY-SA 4.0), Stadt Bochum "Denkmäler - Siedlung" (dl-de/by-2-0). Every decision with its reason in `data/sites_v23/` |
| OSM walking network and services | Full access (1,125 m, 15 min) | © OpenStreetMap contributors, ODbL. City boundary + 2 km, extracts of 16 and 17 Dec 2026 |
| Zensus 2022, 100 m population grid | Residents per cell | © Statistische Ämter des Bundes und der Länder, dl-de/by-2-0 |
| GHSL GHS-BUILT-S R2023A, 1975 and 2020, tile R3_C19 | Settlement age (Earth observation, Landsat + Sentinel-2) | © European Union, JRC, reuse with acknowledgement |
| GADM v4.1 level 4 | City boundaries | GADM, **not redistributed** (see below) |

## Method

1. **Full access:** a populated 100 m cell has it if all six everyday needs are within 1,125 m of network distance, on a network that runs 2 km past the city boundary.
2. **Main statistic:** the share without full access within 750 m of a site minus the share elsewhere.
3. **Null models:** 1,000 random site sets drawn from populated cells (seed 42), and 1,000 where the real clusters of sites (within 1 km) are turned and moved as a whole.
4. **Decision rule:** H1 holds for a city only if the real value is outside the middle 95% of both nulls.
5. **Power:** planted differences of 2, 5, 10 and 15 points, 200 each, all toward worse access near the sites.
6. **Settlement age:** a cell is post-1975 if its GHSL built-up surface in 1975 was below 50% of its 2020 value.

The plan was fixed before the new data were downloaded. Three parts changed after the download but before any result, and the checks added after an independent review are exploratory. Every change is in [`GI_Development_Log.md`](./GI_Development_Log.md) (Entries 21 to 24).

## Reproduce

```bash
pip install -r requirements.txt
python extract_city_boundaries.py          # needs your own GADM download, see below
python download_network_buffered.py        # network + services, city boundary + 2 km (skip if the files exist)
python download_v23_inputs.py              # doctors, bakeries, Wikidata candidates, Bochum monument list
python download_v23_articles.py            # Wikipedia articles of the candidates (kept out of git)
python build_site_layer_v23.py             # applies the site rule -> data/sites_v23/site_layer_v23.csv
python robustness_v23.py                   # all tests -> outputs/v23/results_v23.json (about 2-4 min)
python exploratory_v23_adjusted_near.py    # the extra check -> outputs/v23/exploratory_adjusted_near.json
python exploratory_v23_review_checks.py    # checks after review -> outputs/v23/exploratory_review_checks.json
python plot_v23_figures.py                 # Figures 2 to 4
python export_cell_access_v23.py           # per-cell access table for the dashboard
python build_interactive_maps_v23.py       # dashboard maps -> outputs/v23/map_*_v23.html
python maps/map4_study_area.py             # Figure 1
cd dashboard && streamlit run app.py
```

I ran `robustness_v23.py` on two different machines and every number matched.

Data notes:

- **GADM (you must add this yourself):** download `gadm41_DEU.gpkg` from https://gadm.org and place it in `data/boundaries/`. GADM's licence does not allow redistribution, so the city boundaries are extracted locally by `extract_city_boundaries.py`.
- **Zensus 2022:** the repository includes the official zip `data/population/Zensus2022_Bevoelkerungszahl.zip`. The scripts read it directly. Do not commit the unzipped 153 MB CSV.
- **GHSL:** `data/ghsl/` contains the two official tile zips for R3_C19. The scripts read them directly.
- **Wikipedia texts and the Bochum listing texts** are not redistributed. `download_v23_articles.py` downloads the same article revisions again.

## Repository structure

```text
GHOST_INFRASTRUCTURE/
├── GI_Research_Paper.md             # The paper (v2.3)
├── GI_Executive_Summary.md          # Two-page summary
├── GI_Development_Log.md            # Full development history, including the plan for v2.3 (Entry 21)
├── GI_Declarations.md               # Declarations (.md and .pdf)
├── download_v23_*.py                # v2.3 downloads
├── build_site_layer_v23.py          # The site rule
├── robustness_v23.py                # All v2.3 tests
├── exploratory_v23_adjusted_near.py # The extra check (not in the plan)
├── exploratory_v23_review_checks.py # Checks after an independent review (not in the plan)
├── plot_v23_figures.py              # Figures 2 to 4
├── outputs/v23/                     # Frozen v2.3 results (JSON) and figures
├── data/sites_v23/                  # Site layer, candidates and every decision with its reason
├── robustness_v2*.py, outputs/robustness*/   # v2.0 to v2.2 analyses and results, kept for the record
├── maps/, dashboard/, data/         # Map scripts, Streamlit dashboard, inputs
└── legacy/                          # v1 scripts and outputs, withdrawn, kept for the record (paper Section 9)
```

## What changed in v2.3

A second review found that "access" meant any one of eight services, so one park was enough, that the site list had no written rule, and that the random sites ignored how the real sites cluster. v2.3 measures full access to all six everyday needs, chooses the sites by a rule, adds a null model that keeps the clusters, a two-sided decision rule and a power test. Bochum still shows no gap. Essen now meets the rule, mostly through doctors. An independent review before release added checks on doctor mapping, zone size and north-south position. Details in paper Section 9 and `GI_Development_Log.md`, Entries 21 to 24.

## Earlier versions

- **v2.2** corrected two misplaced colony points and withdrew a borderline Bochum result of v2.1 ([`SITE_AUDIT.md`](./data/historical_maps/SITE_AUDIT.md), Entry 20).
- **v2.1** extended the network and services 2 km past the city boundary (Entry 19).
- **v2.0** replaced the v1.1 "path dependency of centrality" claim, which had never been tested against random places (Entries 17 and 18).

## Licence

Code: MIT. Text, figures and the compiled historical-site data: CC BY 4.0. Third-party data keep their own licences (table above). See [`LICENSE`](./LICENSE). Citation metadata: [`CITATION.cff`](./CITATION.cff).

## Author

**Sakshi D. Maske**, Independent Geospatial Researcher
