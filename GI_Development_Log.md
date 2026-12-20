# GHOST INFRASTRUCTURE: Development Log

This is my Development Log for Ghost Infrastructure. I keep one for every research project. First, so I don't lose track of where I left things the night before. Second, so anyone can see how the study really came together, including the parts that went wrong. I have kept my reasons, my data changes, and every mistake that changed a number, with how I found it. Routine setup and cosmetic changes are left out.

The project started with one question. Do the places where Bochum's coal mines and miners' colonies stood in the 19th and 20th century still decide who can walk to everyday services within 15 minutes today? The entries follow the order in which I did the work. I set up the question, mapped the mines and colonies, built the walking-access model and ran the first tests. Then I looked into a result that went the other way, made the figures, and later added the robustness checks and a second city. Every number below is what the script produced when I ran it.

## Index

1. [Entry 1](#entry-1)
2. [Entry 2](#entry-2)
3. [Entry 3](#entry-3)
4. [Entry 4](#entry-4)
5. [Entry 5](#entry-5)
6. [Entry 6](#entry-6)
7. [Entry 7](#entry-7)
8. [Entry 8](#entry-8)
9. [Entry 9](#entry-9)
10. [Entry 10](#entry-10)
11. [Entry 11](#entry-11)
12. [Entry 12](#entry-12)
13. [Entry 13](#entry-13)
14. [Entry 14](#entry-14)
15. [Entry 15](#entry-15)
16. [Entry 16](#entry-16)
17. [Entry 17](#entry-17)
18. [Entry 18](#entry-18)
19. [Entry 19](#entry-19)
20. [Entry 20](#entry-20)
21. [Entry 21](#entry-21)
22. [Entry 22](#entry-22)
23. [Entry 23](#entry-23)
24. [Entry 24](#entry-24)

## Entry 1

Project name: Ghost Infrastructure. The goal is to test whether 19th and 20th century coal mines and worker colonies (Zechensiedlungen) in the Ruhr Valley still determine present day walking accessibility, more than 50 years after the industry's decline and the 1974 closure of the last mine. The original scope included steel factories and historical rail lines, but the data actually collected covers only coal shafts and worker housing, since these were the categories with sufficiently complete archival records to digitize reliably. Steel factories and rail lines went into the research paper's future work list instead of being added on an incomplete basis.

Most existing literature on Ruhr Valley industrial heritage is descriptive, not quantitative: historical narrative, heritage preservation, or planning discussion. Separately, 15 minute city research typically explains accessibility gaps using present day variables (income, demographics, age) without accounting for historical industrial geography. This project combines digitized historical industrial locations with a network based accessibility model and spatial statistics to test whether present day accessibility gaps trace back to historical industrial geography.

Research question: does the historical geography of the Ruhr Valley coal and steel industry (mine locations, worker colonies, historical rail lines) still predict which present day neighborhoods fall outside a 15 minute walking radius of essential services?

4 tasks follow from this: (1) digitize and georeference historical industrial era maps to locate coal shafts and worker housing (historical transport lines were deferred to future work); (2) build a present day walking network model generating network distance accessibility to daily services, clinics, food shops, primary schools, and parks, using current road data; (3) apply spatial statistics (Local Moran's I, hot spot analysis) to test whether low accessibility areas cluster near historical industrial sites or just appear at random; (4) produce a map overlay of historical industrial geography against present day accessibility to test the "ghost infrastructure" hypothesis directly.

Bochum, North Rhine-Westphalia, was selected as the study area: a farming town before its mid 19th century industrialization into a major coal and steel city through the 1950s. The official Industrial Heritage Route (route-industriekultur.ruhr) provided an initial list of known worker housing colonies within city limits. An initial search bounding box (51.42°N–51.53°N, 7.13°E–7.30°E) was set, to be refined once actual historical map data was available.

## Entry 2

Built the historical site data layer first, since all subsequent work depends on it. Coal mine coordinates were collected from Mindat.org (manually, page by page, since no bulk export is available); worker colony coordinates were compiled from German heritage archive pages, Wikipedia, the Route Industriekultur portal, and ruhr-bauten.de.

The result is 13 coal mines and 4 worker colonies, stored as 2 separate GIS layers reflecting their distinct categories. 1 steelworker neighborhood, Stahlhausen (built by the Bochumer Verein steel company), was excluded from the worker colony file since it belongs to steel production, not coal. Both layers were converted to GeoPackage format (EPSG:4326) via GeoPandas for use in QGIS and subsequent network analysis.

## Entry 3

Downloaded Bochum's current pedestrian street network via OSMnx: 69,393 nodes and 169,668 edges. Retrieved 786 essential service locations from the same source, covering hospitals, clinics, pharmacies, primary schools, kindergartens, supermarkets, corner stores, and parks.

Built the accessibility model using true network distance (Dijkstra's algorithm) instead of straight line buffers. Straight line distance overestimates walkability, because it ignores building and block layout. Each node's accessibility is computed as the true walking network distance to the nearest of the service locations. [Correction, Entry 17: of the 786 features downloaded, only the 248 mapped as points were used.]

## Entry 4

Ran the core statistical test with the completed historical site data (17 locations) and the full accessibility model (69,393 nodes): a Welch's t test comparing distance to the nearest historical industrial site between low accessibility and high accessibility nodes.

The result reversed the original hypothesis. The test found a highly significant difference (t=42.887, p<0.00001) in the opposite direction from what was expected: low accessibility nodes are farther from historical industrial sites (mean 1,984 m) than high accessibility nodes (mean 1,450 m). Proximity to historical coal mining sites is therefore associated with better present day accessibility, not worse.

This gets written up as the main finding, not thrown out as an error. Historical industrial development had to be built around dense worker housing, and that dense, central urban layout still seems to hold onto better service density and street connectivity today than the more outer areas do. Call it a "path dependency of centrality." It is not a "path dependency of neglect."

## Entry 5

Before accepting the reversed result, tested an obvious confound: historical mines may simply sit close to Bochum's city center, which independently has strong walking accessibility, so the apparent historical site effect might just be standing in for city center proximity, not a real effect on its own.

The correlation between distance to historical site and distance to city center is low (r=0.063), indicating the 2 are largely independent. A logistic regression predicting accessibility from both distances jointly retained a statistically significant historical site effect (coefficient=-0.0005, p<0.001) after controlling for city center distance. So the historical site effect is a real, separate signal, not just a restatement of the known city center advantage.

## Entry 6

Returned to a planned but not yet completed task: the project's original scope required a Local Moran's I / hot spot analysis to test whether low accessibility areas cluster spatially, since the Entry 4–5 tests only address whether distance differs between groups on average, not whether that difference is spatially clustered.

Built a row standardized k nearest neighbor (k=8) weights matrix across all 69,393 nodes and computed Local Moran's I on the binary accessibility flag using 99 permutations (`libpysal`, `esda`; seed=42; significance at p<0.05).

Results: mean local I = 0.923; 10,266 of 69,393 nodes (14.8%) showed statistically significant spatial clustering. Of these, 9,568 were Low Low (cold spot) and 698 were High Low (spatial outlier), with no significant High High or Low High clusters. Nodes in significant Low Low clusters averaged 1,992.3 m from the nearest historical site, versus 1,447.1 m for non significant nodes; 97.1% of all low accessibility nodes fell within a significant Low Low cluster.

A second, independent method backs up the Entry 4 finding: low accessibility is not randomly scattered. [Correction, Entry 17: on a binary outcome built from service catchments, this clustering follows mechanically from how the variable is constructed, so it is not independent corroboration.] It forms real, connected clusters that sit measurably farther from historical industrial sites. Saved the cluster map and `spatial_clustering_lisa.py` to the repository and recorded the results in Section 4.4 of `GI_Research_Paper.md`.

## Entry 7

The map overlay visualization (all 69,393 nodes by accessibility, plotted against historical mine and colony points) initially rendered as a blank canvas with a single point in the corner. Diagnosed as a coordinate reference system mismatch: the street network had been saved in EPSG:32632 (UTM Zone 32N, needed for earlier metric distance calculations), while the historical site layers remained in EPSG:4326. Plotting both without reprojecting to a common CRS caused the geographic degree coordinates to collapse to a single pixel next to the much larger UTM coordinate values. Reprojected all layers to EPSG:4326 before rendering, which resolved the issue.

2 further apparent anomalies were found on inspection: only 12 of 13 coal mine markers were visible, and 2 of 4 worker colony markers appeared to overlap. Instead of assuming a code defect, the underlying coordinate data was checked directly. The Mansfeld and Heinrich Gustav mines (Langendreer and Werne) are 1.75 km apart, close enough to merge visually at full city zoom, and the Kolonie Hannover and Am Rübenkamp worker colonies are 0.33 km apart, having been built adjacent to each other to serve the same Hannover mine shafts during overlapping construction phases (1874–1892). Verified via direct Haversine distance calculation between the coordinate pairs. Given Bochum's roughly 14 km extent, both cases are real, genuine historical spatial proximity. Neither is a data or rendering error, so no code changes were needed.

The general practice this set: never just assume an unexpected result (Entry 4) is right, or a bug. Check it against a second, independent method instead (Entry 5). And never assume a strange looking map is a rendering error either. Check it against the raw coordinates first, and only call it real geography once that check backs it up.

## Entry 8

Completed the core analysis (statistical tests, confound checks, cluster maps, and figures) and assembled the multi page Streamlit dashboard (`app.py`), with separate pages for the study design, historical maps, accessibility results, the main finding, trend analysis, interactive maps, and methodology. Finalized the research paper, project report, and `README.md`, and pushed the repository to GitHub.

## Entry 9

Returned to this project to extend its scope and address documented limitations, selecting it first among the portfolio projects since it requires no Google Earth Engine access (only OSMnx, OpenStreetMap, and GADM boundary data) and already had a defined Future Work list.

First extension: a walking threshold sensitivity check, addressing an item noted as incomplete in the original paper. Wrote `threshold_sensitivity.py` to rerun the full accessibility classification, distance calculation, Welch's t test, and logistic regression confound check at 10 minute (750 m) and 20 minute (1,500 m) thresholds, reusing the existing Bochum street network and distance data without new downloads.

The reversed relationship held at both thresholds, and strengthened somewhat at the wider threshold: 10 minute t=47.062, p<0.00001, d=0.413 (versus the original 15 minute t=42.887, d=0.589); 20 minute t=32.150, d=0.661. The odds ratio per 100 m closer to a historical site remained stable across all 3 thresholds (4.24%, 4.88%, 4.49%), indicating the original 15 minute result is not an artifact of that specific threshold choice. Recorded in Section 4.5 of `GI_Research_Paper.md`.

## Entry 10

Selected Essen for a second city replication, per the project's own Future Work list, since it lies about 15 km west of Bochum [corrected in Entry 17; originally written as "northeast"], shares the same 19th century coal mining history, and has comparably strong heritage documentation.

Initial data collection was blocked by outages in OpenStreetMap's Overpass API and Nominatim services, Wikidata's live endpoints, and a 403 error from Mindat.org (the source used for the Bochum mine list). KuLaDig, North Rhine-Westphalia's official state heritage database, remained available and provided WGS84 coordinates for the major heritage listed mine shafts; German Wikipedia articles for worker colonies also reliably included geo tagged coordinates, unlike the corresponding mine shaft articles.

Digitized 4 coal mines: Zeche Zollverein Schacht XII, Katernberg (shaft operated 1932–1986; part of the wider Zollverein colliery complex founded 1847/51); Zeche Carl Funke, Heisingen (1804–1973); Zeche Vereinigte Helene & Amalie, Altendorf (1843/44–1968); Zeche Pörtingsiepen, Fischlaken (1779–1972). And 4 worker colonies: Siedlung Carl Funke (1900), Mathias-Stinnes-Siedlung, Karnap (1890), Kolonie Zollverein III, Katernberg (1880), and Kolonie Beisen (1902). All 8 points were checked against the GADM v4.1 Germany boundary layer to confirm they fall within Essen's administrative boundary.

This 8 site Essen dataset is considerably smaller than Bochum's 17 sites; Essen's official historical portal lists over 1,700 mining related locations citywide, so this small dataset is written up as a clear limitation. It is not a full picture. The dataset initially used 3 mines and 3 colonies (6 sites); when early statistical checks (Entry 11) showed unstable results attributable to the small sample, 2 further sites were added to reach the current 8 site version.

Downloaded Essen's pedestrian network via a new script, `download_network_essen.py` (mirroring the Bochum download logic against the Overpass API): 72,027 nodes, 188,198 edges, and 1,410 raw service facility points, filtered by the same point geometry criteria used for Bochum down to 366 usable service locations.

## Entry 11

Ran the Essen replication using a new pipeline script, `run_essen_pipeline.py`, replicating the Bochum methodology (Entries 3–6) exactly: 1,125 m network distance threshold, Welch's t test, Essen Hauptbahnhof as the city center reference, and k=8 Local Moran's I at 99 permutations with seed 42.

88.5% of Essen's 72,027 nodes fall within a 15 minute walk of at least 1 service (versus 85.8% in Bochum). The reversed relationship replicated: low accessibility nodes (n=8,267) average 3,693 m from the nearest historical site versus 3,130 m for high accessibility nodes (n=63,760); Welch's t=24.731, p<0.00001, Cohen's d=0.338 (smaller than Bochum's 0.589, but the same direction and highly significant). Local Moran's I results were also consistent: mean local I=0.917 (versus 0.923 in Bochum), with 95.5% of low accessibility nodes in significant Low Low clusters (versus 97.1% in Bochum) and no significant High High clusters in either city.

The confound check did not replicate. The correlation between historical site distance and city center distance is r=0.405 in Essen, substantially higher than Bochum's r=0.063. In the joint logistic regression, the historical site coefficient's sign reversed relative to Bochum: +0.0001 (p<0.00001) in Essen versus -0.0005 in Bochum, meaning that once city center distance is controlled for, greater distance from a historical site is associated with higher, not lower, odds of accessibility in Essen.

Checked this against dataset size directly: the original 6 site Essen dataset gave r=0.475 for the same correlation; expanding to 8 sites brought it down to r=0.405, but the sign flip stayed. So sample size seems to partly drive the size of the correlation, but it does not fully explain why the sign flipped.

## Entry 12

Followed the same approach as Entry 7 when this unexpected result showed up: dug into it, without dismissing it or forcing a preferred explanation on it. 2 candidate explanations were tested directly, side by side, instead of just picking whichever one fit the story better.

First possibility: Essen's historical mining sites may simply be geographically closer to its city center than Bochum's more dispersed sites. Second possibility: the smaller Essen historical site sample (8 versus Bochum's 17) makes this specific correlation more sensitive to sampling variability.

The 6 to 8 site comparison (r=0.475 to r=0.405) shows sample size affects the correlation's magnitude, but does not by itself account for the full sign reversal, so both explanations went into Sections 4.6 and 7 of `GI_Research_Paper.md`, side by side, instead of picking just 1 cause. Expanding the Essen dataset further is listed as future work, since locating precise coordinates for the remaining, less documented historical sites was not feasible within the current scope.

Overall conclusion from the 2 city comparison: the core finding, that low accessibility clusters spatially and correlates with distance from historical industrial sites, replicates in both cities. [Superseded, Entries 17–18: against the random-site null model, the Essen result does not replicate, and the Bochum result is not specific to mining sites.] The additional claim that this effect is fully independent of city center proximity holds in Bochum but not in Essen, so for now, that piece is written up as specific to Bochum, until more data comes in to say otherwise.

## Entry 13

Identified an inconsistency between the 2 cities' interactive map implementations: the Bochum overlay map still used an older QGIS2Web export from early in the project, while the Essen map had been built directly in Python with Folium. Rebuilt `outputs/maps/bochum_interactive_map.html` from the underlying GeoPackage files (accessibility metrics, coal mine and colony coordinates, GADM boundary), matching the Essen map's style: dark CartoDB base tiles, orange markers for mines, light blue markers for worker colonies, with popups showing site name, district, and operational dates.

Bochum has 9,858 low accessibility nodes; rendering these as individual markers would be impractical in the browser, so they are rendered as a heatmap density layer instead (Essen's 8,267 equivalent nodes use the same approach). Both cities' administrative boundaries use the same teal and cream color scheme.

1 difference remains between the 2 cities' popups: Essen's include a source URL (KuLaDig/Wikipedia, collected during digitization), while Bochum's original data did not retain a citation field, so Bochum popups show name, district, and operational years only. No coordinate or date values were changed during this rebuild. The underlying data (digitized coal mine and colony coordinates, the 69,393 node network, and the boundary shape) is unchanged; this was a rendering pipeline change only, replacing the QGIS2Web export with a single HTML file generated directly from the project's own GeoPackages. Updated `dashboard/pages/6_Interactive_Maps.py` to embed the new map via `components.html`, matching the Essen page, and removed references to QGIS2Web from `README.md`.

## Entry 14

Revisited the Local Moran's I analysis from Entry 6, which used 99 permutations. That was adequate at the time but low for a more stable p value estimate at this sample size (69,393 nodes). Increased `PERMUTATIONS` in `spatial_clustering_lisa.py` from 99 to 999 and reran the analysis.

Results were essentially unchanged: 10,273 significant nodes (versus 10,266 previously), with 9,571 Low Low and 702 High Low (versus 9,568 and 698). Mean local I remained 0.923, and the headline 97.1% figure was unchanged. So the original 99 permutation result was already stable, no fix needed there.

Also tested an alternative neighbor definition. Instead of KNN (k=8) by straight line distance, `spatial_clustering_lisa_network.py` defines neighbors as nodes reachable within 750 m along the actual street network. This produced a very different result: 96.9% of nodes significant (versus 14.8% under KNN), and this time High High hot spots dominated (53,421 of 67,210 significant nodes), not Low Low cold spots. The likely cause: a fixed 750 m network buffer gives each node a wildly different neighbor count (potentially hundreds in dense areas), while KNN keeps that count fixed at 8. Since this is not a like for like comparison to the original KNN based result, it is not used as a validated finding and is recorded as an unfinished side experiment; a fair comparison would require calibrating the network distance cutoff to yield approximately 8 neighbors per node on average.

Addressed the non independence of adjacent street nodes directly via `network_block_bootstrap.py`: partitioned the network into 2,598 contiguous blocks (grown outward from random starting nodes toward a target of 500 connected nodes each) and resampled whole blocks with replacement 999 times, refitting the difference of means and logistic regression each iteration. The observed distance difference (534.25 m) produced a 95% bootstrap confidence interval of [199.90, 885.16] m, excluding 0; both logistic regression coefficients also excluded 0 in their respective intervals. So the resampling unit here is the network's own connected structure, not each of the 69,393 nodes taken as independent, and the result held up. Added this to Section 7 (Limitations) of `GI_Research_Paper.md`, alongside the existing note on node non independence, and listed the network distance LISA attempt and a block size sensitivity check under Section 8 (Future Work) as unfinished items.

## Entry 15

Completed the block size sensitivity check previously listed as future work. Wrote `network_block_bootstrap_sensitivity.py`, rerunning the Entry 14 network block bootstrap at target block sizes of 250 and 1,000 nodes, alongside the original 500, to test whether the reported confidence interval was specific to the 500 node choice.

Results: 250 nodes, CI [292.21, 803.04]; 500 nodes, CI [199.90, 885.16] (identical to the Entry 14 result, as expected since this is the same 500 node target under the same seed); 1,000 nodes, CI [135.78, 884.20]. All 3 exclude 0 and retain the same sign on the historical site coefficient; the interval widens somewhat as block size increases, consistent with fewer, larger resampling units. Moved this from Future Work into Section 7 as a completed robustness result. (Correction: this entry originally reported different, non-reproducible numbers here. The cause was `make_network_blocks()` drawing its random starting node from an unsorted Python set; that set's iteration order depends on the process's string hash seed, which varies run to run regardless of the fixed numpy seed, so the block partition itself was not actually reproducible. Fixed by sorting the node IDs before the random draw in both `network_block_bootstrap.py` and `network_block_bootstrap_sensitivity.py`; the numbers above are from the corrected, reproducible run.)

Also corrected a wording error in the Limitations section, which described bootstrap blocks as averaging roughly 500 nodes each; the script's own output shows the true average is approximately 27 nodes per block, since the pedestrian network's many small disconnected fragments prevent most blocks from growing near the 500 node target. [Correction, Entry 17: the network is one connected component; blocks stay small because they are hemmed in by earlier blocks.] Added a clarifying note in Section 3.3 that the accessibility flag is a single binary indicator, at least 1 service of any kind within 15 minutes. It is not a per category or weighted score. The original text had not made this clear enough.

## Entry 16

While reviewing the Essen historical site count (quoted throughout the paper, this log, and `essen_results.json` as "8 sites: 4 mines + 4 colonies"), checked the current `essen_coal_mines.gpkg` and `essen_zechensiedlungen.gpkg` files directly and found only 6 sites (3 mines, 3 colonies). Zeche Pörtingsiepen and Kolonie Beisen, both digitized and named in Section 3.7 of the paper, were missing from the current GeoPackage files, most likely because an earlier export was saved over the final one without being noticed. `essen_accessibility_with_distance.gpkg` and `essen_results.json` still contained the correct 8 site derived numbers from when the pipeline was last run against the complete data, so the paper's reported figures were never incorrect. But rerunning `run_essen_pipeline.py` against the repository as it stood at that moment would have brought back the earlier 6 site result (r=0.475), not the reported 8 site result (r=0.405).

Reverified both missing sites' locations: Zeche Pörtingsiepen (Fischlaken, 51.394868°N, 7.043953°E; German Wikipedia and historischesportal.essen.de) and Kolonie Beisen (Katernberg, 51.49247°N, 7.06959°E; KuLaDig, associated with Zeche Zollverein). Added both back into the 2 GeoPackage files with the same schema as the existing entries, then reran the historical distance, correlation, logistic regression, and Local Moran's I steps of `run_essen_pipeline.py` against the corrected 8 site data. Result: mean_dist_low=3,693.4 m, mean_dist_high=3,129.9 m, t=24.732, d=0.338, r=0.4048, logistic coefficient=+0.000114, mean local I=0.917, 95.5% of low accessibility nodes in significant Low Low clusters. The numbers match the paper and `essen_results.json` almost exactly, so these are the correct 2 sites, not a rough approximation. Regenerated `essen_accessibility_with_distance.gpkg` and `essen_results.json` from the corrected files. The full pipeline can now be reproduced directly from the repository's current data. It no longer depends on a frozen, non reproducible output.

## Entry 17

I had the whole project checked again from zero. The code was re-run from the raw GeoPackage and GraphML files, and every headline number for both cities came out the same. But the check found facts that were wrong in the paper, manuscript, executive summary, README and dashboard, and I corrected them.

Services. 786 is the number of OSM service features I downloaded. But `compute_isochrones.py` keeps only Point geometries, so the model really used **248** services (75 pharmacies, 75 supermarkets, 58 kindergartens, 26 convenience stores, 11 schools, 3 clinics). All hospitals and parks, and most schools, are mapped as polygons, so they were not in the model. In Essen it was 366 of 1,410 features.

Smaller errors. Essen lies about 15 km **west** of Bochum, not northeast (Entry 10 and the paper). The walk network is **one connected component**. The bootstrap blocks were small (median size 1, mean about 27) because later blocks got hemmed in by nodes already assigned, not because the network is broken up (Entry 15). My city-centre point (7.2162 E, 51.4818 N) is about 570 m northwest of Bochum Hauptbahnhof, in the Rathaus area. With the real Hauptbahnhof I get r = 0.022 and the same conclusion. The caption of Figure 8 / S3 had the left and right panels swapped. The effect size rises as the threshold widens (0.413, 0.589, 0.661), so it is not "stronger at every threshold", because the 10-minute value is below the 15-minute one. My first explanation for Essen, that its sites are closer to the centre, is wrong. Essen's sites are on average 5.65 km from the centre, against 4.63 km for all nodes. The dashboard still showed an old bootstrap interval ([247.24, 873.73] m). The committed result is [199.90, 885.16] m. `coal_mines_essen.csv` and `zechensiedlungen_essen.csv` still had only 6 sites, so I added the 2 missing rows (Zeche Pörtingsiepen, Kolonie Beisen) to match the 8-site GeoPackages. And I made the script output paths the same everywhere (`outputs/`).

The bigger problems. When I drew 17 random places from the built-up area, they gave the same reversed effect in about 98% of draws. The Local Moran's I result on a yes-or-no outcome appears by construction. And I had not controlled for urban form, population or how services are defined. I did not want to keep adding tests until something looked good. So I wrote down a fixed plan with a clear end. It has five analyses, A to E (null model, urban-form controls, service definition, population weighting, settlement age), and one decision rule. H1 counts as supported for a city only if the real sites beat at least 95% of random site sets with both service definitions and for residents. I fixed the rule before I downloaded the Phase 3 data.

## Entry 18

I ran the fixed v2 plan from Entry 17 once, checked every script on my own machine, and froze the results in `outputs/robustness/`.

Null model (`robustness_v2.py`). 1,000 random sets of 17 (Bochum) or 8 (Essen) places from the street network give the same "reversed" effect. 22.5% of random sets reach Bochum's d = 0.589, and 83.1% reach Essen's d = 0.338. With urban-form controls (distance to the boundary, local street density) the Bochum coefficient shrinks from -4.76e-4 to -1.57e-4, and 25.4% of random sets match it.

Service definition. When I count all 786 service features, with polygons at their centroids, coverage rises to 96.7% in Bochum and 97.7% in Essen. Bochum's real sites then beat 95.7% of random sets at street-node level. That was the only result above the 95% line.

Population weighting (`robustness_v2_population.py`, Zensus 2022 100 m grid). For residents, the real sites look like random populated places in all 4 cases. The Bochum all-services signal drops to the 89.4% level. With all services counted, only 2.1% of Bochum's residents and 0.69% of Essen's lack 15-minute access.

Settlement age (`robustness_v2_settlement_age.py`, GHSL 1975 and 2020). Residents of areas first built up after 1975 are 2 to 8 times more likely to lack access, in all 4 cases.

So under the rule I fixed before Phase 3, the industrial-legacy idea is not supported in either city. What looked like a legacy is general urban form. I rewrote the paper, executive summary, README, dashboard and CITATION once from these frozen numbers. I also split the licence into MIT for code and CC BY 4.0 for text, figures and the compiled site data, with ODbL, dl-de/by-2-0 and GHSL notices for the data from others. GADM boundaries are no longer in the repository (`extract_city_boundaries.py` makes them again). I took my personal contact details off the public title page and cover letter, and removed the decorative illustration `imgg1.png` from the dashboard.

From here the analysis was closed. What was left was making the figures and PDFs again, committing and tagging v2.0.

## Entry 19

In December 2026 I found a problem I had missed. My walking networks and services stopped exactly at the city boundary (`graph_from_place` and `features_from_place`). Bochum and Essen sit in one continuous urban region, so a street near the boundary could not reach a shop a few hundred metres away in the next town. This is a measurement problem, so under the stop rule of Entry 17 it reopens the analysis. I did not change the specification or the decision rule.

I wrote `download_network_buffered.py`. It downloads the network and the same eight service categories for each boundary plus 2 km, and it retries, because the public Overpass server was full on my first attempt. I added a `--buffered` option to the three v2 scripts. The units stay the same, street nodes and Zensus cells inside the city. The new results go to `outputs/robustness_buffer2km/`, and I kept the boundary-clipped results in `outputs/robustness/` as a check. Before the real run I tested both modes. The clipped mode gave back every frozen v2.0 number, and so did the buffered mode when I fed it the old network. The download on 16 December 2026 gave Bochum 112,977 nodes and 1,435 service features, and Essen 103,877 nodes and 1,913 features. Inside the cities the services hardly changed since summer (784 against 786, 1,417 against 1,410), so the differences come from services across the boundary.

With the buffered network, 10.8% of Bochum's residents lack access with point services and 1.6% with all services, and in Essen 5.3% and 0.62%. Before, it was 11.7% and 2.1%, and 5.6% and 0.69%. H1 is still not supported in either city, but Bochum with all services came close. For residents the real sites beat 94.8% of random sets (89.4% before). H2 holds. The share without access is 2.2 to 8.8 times higher in post-1975 cells. I wrote a short descriptive script, `robustness_v2_residents_breakdown.py`. It shows that in three of the four cases most residents without access still live in pre-1975 areas (68–77%). So my v2.0 sentence "gaps are concentrated in post-1975 development" went too far, and I corrected it. I also found that v2.0 said three of four Bochum colonies were poorly served when the data showed two (one with the buffered network), and that I had described the timing of the decision rule too strongly. I updated the paper to v2.1, with the buffered results as the main version.

## Entry 20

Before using the site layer again, I checked every historical site against the heritage record. I used the RVR Route Industriekultur (Themenroute 29), the monument list of the City of Bochum, KuLaDig, the Geologischer Dienst NRW and the German Wikipedia article on each colliery, which cites Huske (2006). I accepted a point if it was within 500 m of the place in the source. The full table, with a source for every site, is in `data/historical_maps/SITE_AUDIT.md`.

The Bochum mine coordinates match the Wikipedia articles to within 23 m. So my old attribution to Mindat.org was wrong, and I replaced it. Two colony points were in the wrong place. Kolonie Hannover sat 1.29 km away in Hordel, right next to Zeche Hannover, but the listed estate is in Günnigfeld (monument list A 059). Siedlung Am Schamberge was 2.06 km off (monument list A 453, and the street of the same name in the OSM network confirms the spot). I corrected both. Four dates were wrong. Constantin der Große closed in 1967, not 1973, Neu-Iserlohn in 1955, not 1968, Hasenwinkel in 1923, not 1926, and Friederika opened in 1868, not 1869. For Dannenbaum the sources give 1958 or 1960, and I now note both. I wrote the names in their German form (Friederika, Vereinigte Engelsburg, Constantin der Große, Vereinigte General & Erbstollen, Am Rübenkamp, Günnigfeld).

I had also written that coal mining ended in Bochum in 1974. That is only true for today's city. The last colliery in the city as it was before 1975 was Zeche Hannover (1973). Zeche Holland closed in 1974 in Wattenscheid, which joined Bochum on 1 January 1975.

The Essen tables match their sources. Two Essen collieries had several shaft sites, and my points are 2.8 km (Helene & Amalie) and 1.4 km (Pörtingsiepen) from the shaft in the Wikipedia infobox. They come from the cited KuLaDig record and the Essen historical portal, but I have not yet checked them against those records, so I mark them as unverified. Entry 10 gives 1972 for the closure of Pörtingsiepen and 1843/44–1968 for Helene & Amalie. The tables use 1973 and 1873–1965, which match the sources. I now describe the site layer as a defined subset, 13 large collieries and 4 colonies from the heritage record, out of about 287 collieries in Bochum's history. `coal_mines.csv` and `zechensiedlungen.csv` got `source` and `audit_note` columns, and I rebuilt the GeoPackages with `convert_to_geopackage.py`.

The corrected points change the inputs, so I ran every analysis again with the same specification, seed and decision rule, both the buffered main run and the clipped check. Only Bochum changed. Street-node d went from 0.622 to 0.343, and the share of random sets with d at least as large from 14.8% to 57.8%. With all services it went from 2.8% to 10.6%. For residents it went from 24.8% to 62.1% (point services) and from 5.2% to 8.6% (all services). In the full urban-form model the site coefficient falls to -1.03e-5 (p = 0.50), and the bootstrap interval now includes zero. The adjusted odds ratios for post-1975 cells move from 0.848 and 0.801 to 0.804 and 0.782. Essen, the residents breakdown and the settlement-age rates did not change, because they do not depend on the Bochum sites.

So the borderline Bochum result of v2.1 came from the two misplaced points, and I withdrew it. I thought this through before changing the headline. H1 is not supported in either city, and none of the eight null-model tests passes the threshold. I updated the paper, summary, README, figures and dashboard to v2.2.

## Entry 21

In December 2026 I had v2.2 reviewed again by someone who had not worked on it. The review found three problems in how I measured things. They are not new ideas, so under the stop rule of Entry 17 they reopen the analysis, like the boundary problem in Entry 19.

The first is my outcome. A resident counted as having access if any one of eight service types was within 15 minutes. One park was enough. That is not what the 15-minute city means. Moreno and others mean that the daily needs are all close. With my own data, about a third of Bochum's residents and a fifth of Essen's do not reach a food shop, a pharmacy, a school, a kindergarten and a park all within 15 minutes. My data also had no doctors' practices at all.

The second is my site layer. I called it 13 large collieries and 4 colonies from the heritage record, but no written rule gives that list. Well-known collieries like Prinz Regent, Robert Müser, Präsident and Carolinenglück are missing, while Friederika, a small mine that closed in 1907, is in. In Essen the one site that carries the whole effect is one of the two points I had not verified.

The third is my null model. It drew random places one at a time, but the real sites sit in clusters. A null that moves the real pattern as a whole can give a different answer near the line.

So I wrote the v2.3 plan before downloading any new data and before building the new site layer. I will run it once. After that only a bug or a factual error may reopen it.

Outcome. The main outcome is full access. A resident has it if all six everyday needs are within 1,125 m on the walk network. These are a food shop (supermarket, convenience store or bakery), a doctor's practice (amenity=doctors or healthcare=doctor), a pharmacy, a school, a kindergarten and a park. Polygons count at their centroid, as before. I also report how many of the six each resident reaches. Hospitals and clinics leave the outcome, because they are not daily needs. The old any-one outcome stays as a check, so the effect of the change is visible.

Collieries. A colliery is in the layer if it has a Wikidata entry whose German name starts with "Zeche" and whose coordinate lies inside today's city boundary, if its German Wikipedia article says it mined through shafts, and if it was working at some time between 1900 and 1914. I picked this window before looking at any candidate. It keeps out the small post-war mines and the early adit mines. The point is the Wikidata coordinate, which comes from the article. Entries less than 100 m apart count as one site. I check every point against its article and, where there is one, its KuLaDig record, with the 500 m rule of Entry 20.

Colonies. In Bochum a colony is in the layer if it is a settlement in the city's own monument list (open data "Bochum - Denkmäler - Siedlung") and its listing text names a colliery or mining company as the builder. The point is a point inside the listed area. For Essen I could not find an open monument layer. There a colony is in the layer if it has a Wikidata entry inside the city whose German name contains "Siedlung" or "Kolonie", and its Wikipedia or KuLaDig text says a colliery or mining company built it. The two cities use different sources for colonies, and I will say so in the paper.

Tests. The unit is residents (Zensus 2022 100 m cells), as before. The main statistic is a direct one. It is the share of residents without full access within 750 m of a site minus the share among all other residents. I keep the population-weighted d as a second statistic, so v2.3 can be compared with v2.2. There are two nulls. The first is the old one, 1,000 random sets of populated cells, seed 42. The second keeps the real pattern. It turns and shifts the whole set of real sites at random, 1,000 times, and keeps a draw only if every point stays inside the boundary. I report where the real value falls in each null, in both directions.

Decision rule. H1 counts as supported for a city only if the real value lies outside the middle 95% of both nulls (below 2.5% or above 97.5%), with full access as the outcome. I also report the rule for collieries alone and colonies alone, but the combined layer is the headline.

Power. Before I look at the real result, I plant an effect around the real sites. Residents within 750 m lose full access with an extra chance, so that the true difference is 2, 5, 10 or 15 percentage points. For each size I make 200 planted outcomes and apply the same rule (with 500 draws per null to keep the run time down). The share of planted outcomes that the rule detects is the power. The smallest size with at least 80% power is the minimum effect the test can see.

Settlement age. I run the settlement-age analysis (H2) again with full access as the outcome. I stop calling the cells "first built up after 1975". They are areas where most of today's built-up surface was added after 1975, because the 50% rule says no more than that. The urban-form model of v2.2 is run again with the new outcome as a secondary check.

Everything else stays the same. The buffered network, the 1,125 m threshold, seed 42, Zensus 2022, GHSL and the boundaries do not change. The new inputs come from `download_v23_inputs.py`.

## Entry 22

Three things in the v2.3 plan could not be done as I wrote them. I changed them before I saw any v2.3 result.

The Bochum listing texts. The plan said I would take the builder of each Bochum settlement from its listing text, a PDF on geoinfo.bochum.de. That server blocks automatic downloads, and it also blocked me in a normal browser from India. The city has a page for every listed settlement on www.bochum.de/denkmal, which says who built it. I used those pages. A settlement is in the layer only if its page names a colliery, a mining company or the owner of a named colliery as the builder. This gives nine colonies. Am Rübenkamp was in v2.2 but is out now, because three private builders put it up and Zeche Hannover only bought it later. Siedlung Friedlicher Nachbar and Engelsburg Nord are out because their pages name no builder. Dahlhauser Heide is not in the city's settlement layer at all. The reason for every settlement is in `data/sites_v23/colony_decisions.csv`.

The colliery points. The plan said I would check each point against its article and its KuLaDig record. With 91 colliery entries I checked them against the article's own coordinate only. 89 of the 90 entries whose article has a coordinate lie within 70 m of it. Prinz von Preußen has none, so its Wikidata point stays. For Gottfried Wilhelm in Essen the Wikidata point was 1.4 km away, at the coal preparation plant in Rellinghausen, so I used the article's coordinate, which is at the shafts. Where the infobox gave no year, or the text said clearly that a colliery was not working in 1900 to 1914 or had no shaft of its own, I decided by reading the article. Each of these decisions has its reason in `data/sites_v23/colliery_decisions.csv`. `build_site_layer_v23.py` rebuilds the whole layer.

The site layer has 35 collieries and 9 colonies in Bochum and 54 collieries and 6 colonies in Essen.

The second null. The plan turned and shifted the whole set of real sites at once and kept a draw only if every point stayed inside the city. In Bochum the sites are spread over the whole city, so almost any move pushes some of them out. Only 73 of 1,000 draws fit in 20 million tries, and those were close to the real position. So I replaced it with a null that keeps the clusters. Sites within 1 km of each other, chained, form one cluster. In each draw every cluster is turned at random and its centre is moved to a random populated cell, and the cluster is drawn again if any of its sites falls outside the city. The largest cluster has 6 sites in Bochum and 4 in Essen. I chose 1 km because it was the distance I had already proposed, and I looked only at where the sites are, not at any result. The decision rule is unchanged, except that this null replaces the whole-pattern one.

## Entry 23

I ran the v2.3 plan with `robustness_v23.py`. The first run had a bug in the power test. The plan said the planted difference should be the true difference between residents near the sites and the rest. The code added the planted size on top of the real difference instead. In Essen, where the real difference is already large, this made even a 2-point effect look detectable. I fixed it so that the planted difference is the true one, gave the power test its own seed (43), and ran everything again. The main tests and the settlement-age results were identical in both runs. I kept the first output as `outputs/v23/results_v23_firstrun_powerbug.json`.

I then ran the script again on my own laptop. Every number matched the first machine. Only the run time differed.

Results, with full access as the outcome.

- In Bochum, 35.0% of residents do not reach all six needs within 15 minutes. In Essen it is 32.3%. With the old any-one outcome these were 1.61% and 0.62%.
- In Bochum, 34.9% of residents within 750 m of a site lack full access, against 35.1% of all other residents. The difference is -0.2 points. It is ordinary in both nulls, for the combined layer, the collieries and the colonies. H1 is not supported in Bochum.
- In Essen, 38.9% of residents within 750 m of a site lack full access, against 27.6% of all other residents. The difference is 11.3 points. Only 0.7% of random sets reach it, in both nulls. This also holds for the collieries alone, but not for the six colonies alone. By the rule I fixed in Entry 21, H1 is supported in Essen.
- The weighted d does not show the Essen difference in either null. The planned urban-form model, which uses distance to the nearest site, finds nothing in either city.
- Power. In both cities the test detects a true difference of 10 points every time and does not detect 2 or 5 points. So the Bochum result rules out a difference of 10 points or more, but not a smaller one.
- Settlement age. Residents in areas where most built-up surface was added after 1975 lack full access more often, 56.0% against 32.2% in Bochum and 53.7% against 29.1% in Essen. Most residents without full access still live in the older areas, 81.1% in Bochum and 78.6% in Essen.

When I first wrote the headline I said the Essen gap came from the collieries lying at the edge of the city. I had not checked this. When I did, residents near the sites live only a little farther from the centre than other residents (4.75 km against 4.51 km in Essen). So I added one check that was not in the plan and is reported as exploratory, `exploratory_v23_adjusted_near.py`. It puts "within 750 m of a site", distance to the centre and local density in one model. In Essen the odds ratio for living near a site is 1.67 without the two controls and 1.86 with them. In Bochum it is 0.99 and 0.89. So the Essen gap does not come from the centre or from density.

The same script splits the gap by need. In Essen it comes mostly from doctors' practices. 28.7% of residents near the sites have no doctor within 15 minutes, against 19.8% elsewhere. Pharmacies add a little (13.9% against 10.3%). For food shops, schools and kindergartens, residents near the sites are better off. Doctors are also the need whose OpenStreetMap mapping I trust least, and I have not checked it against an official list. So the Essen result could partly reflect where doctors are mapped rather than where they are.

The headline of v2.3 is therefore this. In Bochum, residents near the old mining sites are no more likely to lack full 15-minute access than other residents. In Essen they are, and this passes the fixed test and stays when the centre and density are taken into account. It is a difference between the area within 750 m of the old collieries and the rest of the city, not a steady change with distance, and it comes mostly from doctors' practices. It is a description, not a cause.

## Entry 24

Before releasing v2.3 I had it reviewed by someone who had not worked on it. The review found that the main numbers match the outputs, and it raised points that change how the Essen result should be read. I checked the main ones myself before changing anything.

Doctors. OpenStreetMap holds 439 doctors in the Bochum buffer and only 309 in the Essen buffer, although Essen has about 1.6 times Bochum's residents. Inside the city boundaries this is 8.3 doctors per 10,000 residents in Bochum and 4.1 in Essen, while food shops and parks have similar rates in both cities. The city of Essen's statistics office lists 1,287 physicians and psychotherapists with a statutory licence in 2024, 365 of them general practitioners and 51 paediatricians, against 234 doctor points in OpenStreetMap. A practice can hold several doctors, so the counts are not directly comparable, but doctors in Essen are probably mapped less completely. I did not compare doctors with the KV Nordrhein search district by district. That remains future work.

The power test. The planted difference always made access near the sites worse. So the test covers only that direction, and the random differences reach down to about -23 points. The sentence that Bochum rules out a difference of 10 points now says a gap of 10 points toward worse access near the sites.

The plan wording. Three parts of the plan changed after the download, though before any result (Entry 22), and I chose the 1 km cluster distance while looking at where the sites are. When I chose the outcome I also knew from the older data roughly how many residents lacked five of the six needs (Entry 21). The paper, summary, README and dashboard now say this instead of only "fixed before the data were downloaded".

I added one script, `exploratory_v23_review_checks.py`, which uses the same two nulls and the same rule. All of it is exploratory, because I ran it after seeing the results.

- Without doctors, the Essen difference falls from 11.3 to 3.4 points. Random sets reach it 2.1% and 2.5% of the time, so it no longer passes the rule. Bochum stays ordinary (-0.8 points).
- With zones of 500 and 1,000 m the Essen result holds (12.9 and 10.2 points). At 1,250 m it weakens (8.5 points, 2.7% and 2.6%). Bochum is ordinary at every size.
- Leaving out the 15 Essen collieries and 7 Bochum collieries that I added by reading the articles, Essen gives 13.7 points (0.3% and 1.1%). Reading the articles never took out a colliery that the plain rule would have kept. The 24 exclusions by reading were all of candidates that the rule left out anyway.
- The random sites do not match the real ones. 32% of the real sites lie more than 100 m from any populated cell, and fewer people live around them (median 1,695 against 2,691 residents within 500 m in Bochum, 2,046 against 3,168 in Essen).
- Residents near the Essen sites live on average 0.8 km north of the centre, others 0.8 km south. Adding north-south position to the model of Entry 23 lowers the odds ratio from 1.86 to 1.63, and adding areas built up after 1975 as well gives 1.61. In Bochum it stays below 1 (0.87).

Other changes from the review. Every excluded Essen settlement now has its own reason, taken from its article, in `build_site_layer_v23.py` and `colony_decisions.csv`. The Zollvereinsiedlung Heinrich-Lersch-Straße stays out, because a housing company built it, but I name it as a borderline case. The site layer itself did not change, and the script rebuilds the same 104 sites. In the paper, the d result in Section 4.3 now uses the same "reaching it" rule as Table 2 (19.9% and 18.3%, not 80.1% and 81.7%), the titles say "early 20th-century" because the rule selects collieries working in 1900 to 1914, and the version-history notes name the version whose sections they cite. On the dashboard, the background page no longer repeats the v2.2 conclusion and has its own number, the methods page no longer names the old grid bootstrap, and the deprecated Streamlit calls are replaced. `requirements-lock.txt` lists the exact package versions of the run.

No number of the main analysis changed. The headline stays as in Entry 23, with one addition. The Essen gap comes mostly from doctors, doctors look under-mapped in Essen, and without them the gap does not pass the rule. So the Essen result may partly reflect the map rather than the city.
