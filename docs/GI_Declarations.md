# GHOST INFRASTRUCTURE: Declarations

**Ghost Infrastructure? Testing Whether Early 20th-Century Coal-Mining Sites Are Linked to 15-Minute Walking Access in Bochum and Essen, Germany**

Sakshi D. Maske · Independent Geospatial Researcher · ORCID [0009-0002-5683-5966](https://orcid.org/0009-0002-5683-5966)

Version 2.3.0 · Code and data: [github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE](https://github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE)  
Version 2.3.0 is archived on Zenodo, DOI [10.5281/zenodo.25471867](https://doi.org/10.5281/zenodo.25471867), and posted as an EarthArXiv preprint. The earlier version 1.1 is archived under DOI [10.5281/zenodo.21761320](https://doi.org/10.5281/zenodo.21761320). Its main claim was later withdrawn (see Corrections and version history).

## Highlights

- About a third of residents in Bochum (35.0%) and Essen (32.3%) cannot reach all six everyday needs within a 15-minute walk.
- In Bochum, residents within 750 m of an old colliery or colony lack full access as often as other residents (34.9% against 35.1%).
- In Essen they lack it more often (38.9% against 27.6%). This passes the fixed test against two kinds of random site sets.
- The Essen difference comes mostly from doctors' practices, which OpenStreetMap maps about half as densely in Essen as in Bochum. Without doctors it falls to 3.4 points.
- The test sees a gap of 10 points toward worse access near the sites, but not smaller gaps and not better access.
- Areas where most built-up surface was added after 1975 have higher rates, but about four in five residents without full access live in older areas.

## Use of AI tools

The research question, the choice of Bochum and Essen, the decisions on the design and the decision rule, the decision to withdraw the version 1.1 claim and the borderline version 2.1 result, the decision to adopt the version 2.3 plan, its site rule and its headline, and the interpretation are mine. Within that work I used Claude (Anthropic), an AI assistant, in a supporting role. Most of its work was cross-checking: comparing the numbers in the paper, executive summary, README, dashboard and portfolio against my output files, and checking each historical site against the sources I cite. I also used it for help with my Python code, including extending scripts for the 2 km network, writing the version 2.3 scripts to the plan I set, and rerunning them, for drafting and editing parts of the text, which I then revised, and for the layout of the project pages. I reviewed everything it suggested before keeping it, and the responsibility for the content is mine.

## Author contributions (CRediT)

Sakshi D. Maske: Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review and editing, Visualization. This is a single-author study.

## Funding

This research received no external funding. I covered all costs myself.

## Competing interests

I declare no competing interests.

## Ethics

Not applicable. This study used only public data. Population counts come from an aggregated 100 m census grid, and no human participants or personal data were involved.

## Data availability

All inputs are public. The street network and services are from OpenStreetMap (© OpenStreetMap contributors, Open Database Licence). Residents are from the Zensus 2022 100 m grid (© Statistische Ämter des Bundes und der Länder, Datenlizenz Deutschland – Namensnennung 2.0). Settlement age is from GHSL GHS-BUILT-S R2023A (© European Union). The site candidates come from Wikidata (CC0) and German Wikipedia (CC BY-SA 4.0), and the Bochum settlements from the city's open data "Bochum - Denkmäler - Siedlung" (dl-de/by-2-0). City boundaries are from GADM v4.1. GADM files are not stored in the repository, because the GADM licence does not allow redistribution, and a script extracts the two cities from a local download. The site layer and every decision behind it, with its source, are in `data/sites_v23/`. The downloaded Wikipedia texts are not stored, and a script downloads the same revisions again.

## Code availability and reproducibility

All code is in the repository, and the README gives the run order. The walking network and services for each city boundary plus 2 km were downloaded on 16 December 2026, and doctors, bakeries and the site candidates on 17 December 2026. The download records are stored with the data. The v2.3 results are in `outputs/v23/`. I ran the main script on two different machines and every number matched. The results of versions 2.0 to 2.2 are kept in `outputs/robustness_buffer2km/` and `outputs/robustness/`.

## Analysis transparency

For version 2.3 I wrote the outcome, the site rule, the tests, the decision rule and the power test into the development log before downloading the new data (Entry 21). Three parts could not be done as written, and I changed them after the download but before seeing any result (Entry 22). These were the source of the Bochum builders, the check of the colliery points, and the second null model, which in its planned form could not be drawn. After the first run I found and fixed a bug in the power test, and the main results were identical before and after (Entry 23). One check, a model of living near a site with distance to the centre and density, was added after seeing the results and is reported as exploratory. After an independent review I added further exploratory checks, on doctor mapping, zone size, rule-only sites and north-south position (Entry 24). The regressions treat each resident as one observation, so I do not use their p-values. The 750 m zone, the 1 km cluster distance, the 1975 cut-off and the 50% rule are my choices.

## Corrections and version history

Version 1.1 read the plain difference in distance as a legacy of the mines. It was never tested against random places, and I withdrew it. Version 2.0 added the random-place test, residents from the Zensus grid and settlement age from GHSL. Version 2.1 extended the walking network and services 2 km beyond each city boundary. Version 2.2 corrected two site coordinates, four dates and several names, and withdrew the borderline Bochum result of version 2.1. Version 2.3 replaced the any-one-service outcome with full access to six everyday needs, the hand-picked site list with a written rule, and added a second null model and a power test. With these, Bochum still shows no gap and Essen now meets the rule, mostly through doctors, whose mapping in Essen looks incomplete. Every change is recorded in `GI_Development_Log.md`.

## Licence and citation

The code is released under the MIT licence. The text, figures and the compiled historical site data are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0). Citation metadata are in `CITATION.cff`.
