# GHOST INFRASTRUCTURE: Declarations

**Ghost Infrastructure? Testing Whether 19th-Century Coal-Mining Geography Shapes 15-Minute Walking Access in Bochum and Essen, Germany**

Sakshi D. Maske · Independent Geospatial Researcher · ORCID [0009-0002-5683-5966](https://orcid.org/0009-0002-5683-5966)

Version 2.2.0 · Code and data: [github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE](https://github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE)  
Version 1.1 is archived on Zenodo, DOI [10.5281/zenodo.21761320](https://doi.org/10.5281/zenodo.21761320), and posted as an EarthArXiv preprint. Its main claim was later withdrawn (see Corrections and version history).

## Highlights

- Street points without 15-minute walking access lie farther from Bochum's old coal-mining sites (Cohen's d = 0.343), but 57.8% of 1,000 random sets of places in the same city do as well.
- None of eight tests (two cities, two service definitions, street points and residents) passes the 95% line I set before the population analysis.
- Residents of areas built up after 1975 (GHSL) are 2.2 to 8.8 times more likely to lack access, but in three of four cases most residents without access still live in older areas.
- Counting all mapped services, 1.6% of Bochum's and 0.62% of Essen's residents lack 15-minute walking access.
- A point-by-point check of the historical sites found two colony points 1.3 and 2.1 km off. With them corrected, an earlier borderline result in Bochum disappeared.

## Use of AI tools

The research question, the choice of Bochum and Essen, the decisions on the design and the decision rule, the decision to withdraw the version 1.1 claim and the borderline version 2.1 result, and the interpretation are mine. Within that work I used Claude (Anthropic), an AI assistant, in a supporting role. Most of its work was cross-checking: comparing the numbers in the paper, executive summary, README, dashboard and portfolio against my output files, and checking each historical site against the sources I cite. I also used it for help with my Python code, including extending scripts for the 2 km network and rerunning them, for drafting and editing parts of the text, which I then revised, and for the layout of the project pages. I reviewed everything it suggested before keeping it, and the responsibility for the content is mine.

## Author contributions (CRediT)

Sakshi D. Maske: Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review and editing, Visualization. This is a single-author study.

## Funding

This research received no external funding. I covered all costs myself.

## Competing interests

I declare no competing interests.

## Ethics

Not applicable. This study used only public data. Population counts come from an aggregated 100 m census grid, and no human participants or personal data were involved.

## Data availability

All inputs are public. The street network and services are from OpenStreetMap (© OpenStreetMap contributors, Open Database Licence). Residents are from the Zensus 2022 100 m grid (© Statistische Ämter des Bundes und der Länder, Datenlizenz Deutschland – Namensnennung 2.0). Settlement age is from GHSL GHS-BUILT-S R2023A (© European Union). City boundaries are from GADM v4.1. GADM files are not stored in the repository, because the GADM licence does not allow redistribution, and a script extracts the two cities from a local download. The historical site tables, with a source for every site, are in the repository (`data/historical_maps/`, see `SITE_AUDIT.md`).

## Code availability and reproducibility

All code is in the repository, and the README gives the run order. The walking network and services for each city boundary plus 2 km were downloaded on 16 December 2026, and the download record is stored with the data. The main results are in `outputs/robustness_buffer2km/` and the check with the network that stops at the city boundary is in `outputs/robustness/`.

## Analysis transparency

I wrote the decision rule (the real sites must beat at least 95% of 1,000 random site sets with both service definitions and for residents) after the street-node analyses and before the population and settlement-age analyses, and I have not changed it since. The 2 km network extension (version 2.1) and the corrected site layer (version 2.2) came after earlier results, and each time I reran every analysis with the same specification and rule. The 1975 cut-off and the 50% rule for settlement age are my choices. The settlement-age regression treats each resident as one observation, so I do not use its p-values. With 17 and 8 sites the random-place test can only detect a large effect.

## Corrections and version history

Version 1.1 read the plain difference in distance as a legacy of the mines. It was never tested against random places, and I withdrew it. Version 2.0 added the random-place test, residents from the Zensus grid and settlement age from GHSL. Version 2.1 extended the walking network and services 2 km beyond each city boundary, because walks near the boundary could not reach services in the next town. Version 2.2 corrected two site coordinates, four dates and several names after a check of every site against heritage records, and withdrew the borderline Bochum result of version 2.1, which had come from the two misplaced points. Every change is recorded in `GI_Development_Log.md`.

## Licence and citation

The code is released under the MIT licence. The text, figures and the compiled historical site data are released under the Creative Commons Attribution 4.0 International licence (CC BY 4.0). Citation metadata are in `CITATION.cff`.
