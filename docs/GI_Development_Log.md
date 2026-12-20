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

I called the project Ghost Infrastructure. I wanted to test whether the coal mines and miners' colonies (Zechensiedlungen) of the 19th and 20th century in the Ruhr still decide how well people can walk to services today. That is more than 50 years after the industry declined, and the last mine closed in 1974. At first I also wanted steel factories and old rail lines. But only coal shafts and worker housing had records complete enough for me to digitize them properly. So I put steel factories and rail lines in the future work list of the paper and did not add them half done.

Most writing on the industrial heritage of the Ruhr tells the history, or is about heritage protection or planning. It does not measure anything. And 15-minute city studies usually explain gaps in access with present-day things like income, age and population. They leave out the old industrial map. I wanted to put the two together. I digitized the old industrial sites, built a walking model on the street network and used spatial statistics to see if today's gaps go back to the old industry.

My research question was this. Does the old geography of coal and steel in the Ruhr (mines, worker colonies, rail lines) still predict which neighbourhoods today are outside a 15-minute walk of everyday services?

I made four tasks from it. First, digitize and georeference old industrial maps to find the coal shafts and worker housing. I left the old transport lines for future work. Second, build a walking model on today's streets that gives the network distance to daily services, clinics, food shops, primary schools and parks. Third, use spatial statistics (Local Moran's I, hot spot analysis) to see if areas with poor access cluster near the old industrial sites or just appear at random. Fourth, make a map that puts the old industrial sites over today's access, to test the "ghost infrastructure" idea directly.

I chose Bochum in North Rhine-Westphalia. It was a farming town until it grew into a big coal and steel city from the middle of the 19th century, and it stayed one until the 1950s. The official Route Industriekultur (route-industriekultur.ruhr) gave me a first list of worker colonies inside the city. I set a first search box (51.42°N–51.53°N, 7.13°E–7.30°E) and planned to make it tighter once I had the real map data.

## Entry 2

I built the historical site layer first, because everything else depends on it. I collected the coal mine coordinates from Mindat.org by hand, page by page, because the site has no bulk export. I took the worker colony coordinates from German heritage pages, Wikipedia, the Route Industriekultur portal and ruhr-bauten.de.

I ended up with 13 coal mines and 4 worker colonies, kept as two separate GIS layers because they are different kinds of sites. I left out one steelworker neighbourhood, Stahlhausen, which the Bochumer Verein steel company built. It belongs to steel, not coal. I converted both layers to GeoPackage (EPSG:4326) with GeoPandas so I could use them in QGIS and in the network analysis.

## Entry 3

I downloaded Bochum's walking street network with OSMnx. It has 69,393 nodes and 169,668 edges. From the same source I got 786 service locations. These were hospitals, clinics, pharmacies, primary schools, kindergartens, supermarkets, corner shops and parks.

I built the access model on real network distance (Dijkstra's algorithm) and not on straight-line buffers. A straight line makes walking look easier than it is, because it ignores buildings and blocks. For each node the model takes the real walking distance to the nearest service. [Correction, Entry 17: of the 786 features downloaded, only the 248 mapped as points were used.]

## Entry 4

With the historical sites done (17 locations) and the full access model (69,393 nodes), I ran the main test. It was a Welch's t test of the distance to the nearest historical site, for nodes with low access against nodes with high access.

The result went the other way from my hypothesis. The difference was highly significant (t=42.887, p<0.00001), but nodes with low access were farther from the historical sites (mean 1,984 m) than nodes with high access (mean 1,450 m). So being close to an old coal mining site went with better access today, not worse.

I decided to write this up as the main finding and not throw it away as an error. My thinking was that the industry needed dense worker housing around it, and that dense, central layout still seems to keep more services and better connected streets than the outer areas. I called it a "path dependency of centrality", not a "path dependency of neglect".

## Entry 5

Before I accepted the reversed result, I checked the obvious confound. The old mines might just lie close to Bochum's centre, which has good walking access anyway. Then the "historical site" effect would only be standing in for the centre.

The correlation between distance to a historical site and distance to the centre was low (r=0.063), so the two are mostly independent. I also ran a logistic regression of access on both distances together. The historical site effect stayed significant (coefficient=-0.0005, p<0.001) with the centre distance in the model. So at that point the site effect looked like a real signal of its own and not just the known centre advantage.

## Entry 6

I went back to a task I had planned but not done. My scope included a Local Moran's I and hot spot analysis to see if areas with low access cluster in space. The tests in Entries 4 and 5 only ask whether the average distance differs between groups, not whether the difference is clustered.

I built a k nearest neighbour weights matrix (k=8, row standardized) over all 69,393 nodes. Then I computed Local Moran's I on the yes-or-no access flag with 99 permutations (`libpysal`, `esda`, seed=42, significance at p<0.05).

The mean local I was 0.923. 10,266 of the 69,393 nodes (14.8%) were in significant clusters. Of these, 9,568 were Low Low (cold spots) and 698 were High Low (outliers). There were no significant High High or Low High clusters. Nodes in significant Low Low clusters were on average 1,992.3 m from the nearest historical site, against 1,447.1 m for the other nodes. 97.1% of all low access nodes were inside a significant Low Low cluster.

I took this as a second, independent method that backed up Entry 4. Low access is not scattered at random. [Correction, Entry 17: on a binary outcome built from service catchments, this clustering follows mechanically from how the variable is constructed, so it is not independent corroboration.] It forms connected clusters that lie farther from the historical sites. I saved the cluster map and `spatial_clustering_lisa.py` to the repository and wrote the results into Section 4.4 of `GI_Research_Paper.md`.

## Entry 7

My first overlay map (all 69,393 nodes by access, with the mine and colony points on top) came out as a blank canvas with one point in the corner. The cause was a mismatch of coordinate systems. I had saved the street network in EPSG:32632 (UTM Zone 32N) for the earlier distance calculations in metres, but the historical sites were still in EPSG:4326. When I plotted both without putting them in the same system, the small degree values collapsed into one pixel next to the much larger UTM values. I reprojected all layers to EPSG:4326 before drawing, and that fixed it.

When I looked closer I saw two more strange things. Only 12 of the 13 mine markers were visible, and 2 of the 4 colony markers seemed to sit on top of each other. I did not assume it was a bug. I checked the coordinates themselves. The Mansfeld and Heinrich Gustav mines (Langendreer and Werne) are 1.75 km apart, close enough to merge when the whole city is in view. The Kolonie Hannover and Am Rübenkamp colonies are 0.33 km apart. They were built next to each other for the same Hannover shafts, in building phases that overlapped (1874–1892). I confirmed both with a Haversine distance between the coordinate pairs. Bochum is about 14 km across, so both cases are real places that are close together. Neither is a data error or a drawing error, so I did not change any code.

This gave me a rule I kept for the rest of the project. I do not assume an unexpected result (Entry 4) is right, and I do not assume it is a bug. I check it with a second method first (Entry 5). And when a map looks strange I check the raw coordinates first, and I only call it real geography once that check backs it up.

## Entry 8

I finished the core analysis (tests, confound checks, cluster maps and figures) and built the Streamlit dashboard (`app.py`). It had pages for the study design, historical maps, access results, the main finding, trends, interactive maps and the method. I finished the research paper, the project report and `README.md`, and pushed the repository to GitHub.

## Entry 9

I came back to this project to widen it and work on the limits I had written down. I picked it first among my projects because it needs no Google Earth Engine, only OSMnx, OpenStreetMap and the GADM boundaries, and it already had a future work list.

The first extension was a check of the walking threshold, which the original paper listed as not done. I wrote `threshold_sensitivity.py`. It runs the whole access classification, the distances, the Welch's t test and the logistic regression again at 10 minutes (750 m) and 20 minutes (1,500 m). It reuses the Bochum network and distances, so nothing new had to be downloaded.

The reversed result held at both thresholds and was a bit stronger at the wider one. At 10 minutes t=47.062, p<0.00001, d=0.413 (against t=42.887, d=0.589 at 15 minutes). At 20 minutes t=32.150, d=0.661. The odds ratio per 100 m closer to a historical site stayed about the same at all three thresholds (4.24%, 4.88%, 4.49%). So the 15-minute result did not depend on that one threshold. I wrote this into Section 4.5 of `GI_Research_Paper.md`.

## Entry 10

For a second city I chose Essen, as my future work list said. It lies about 15 km west of Bochum [corrected in Entry 17, originally written as "northeast"], has the same 19th century coal history and good heritage records.

At first I could not collect the data. OpenStreetMap's Overpass API and Nominatim were down, so were Wikidata's live endpoints, and Mindat.org (my source for the Bochum mines) gave a 403 error. KuLaDig, the state heritage database of North Rhine-Westphalia, still worked and gave WGS84 coordinates for the big listed mine shafts. The German Wikipedia articles on worker colonies also had coordinates, which the articles on the shafts mostly did not.

I digitized 4 coal mines. These were Zeche Zollverein Schacht XII in Katernberg (the shaft worked 1932–1986 and is part of the larger Zollverein colliery founded 1847/51), Zeche Carl Funke in Heisingen (1804–1973), Zeche Vereinigte Helene & Amalie in Altendorf (1843/44–1968) and Zeche Pörtingsiepen in Fischlaken (1779–1972). I also digitized 4 worker colonies, Siedlung Carl Funke (1900), Mathias-Stinnes-Siedlung in Karnap (1890), Kolonie Zollverein III in Katernberg (1880) and Kolonie Beisen (1902). I checked all 8 points against the GADM v4.1 boundary of Germany to make sure they are inside Essen.

8 sites in Essen is much less than Bochum's 17, and Essen's official history portal lists more than 1,700 places linked to mining. So I wrote it up as a clear limitation. It is not the full picture. I started with 3 mines and 3 colonies (6 sites). When the first checks (Entry 11) looked unstable because the sample was so small, I added 2 more sites and got to the 8 sites I have now.

I downloaded Essen's walking network with a new script, `download_network_essen.py`, which works like the Bochum download against the Overpass API. It has 72,027 nodes, 188,198 edges and 1,410 raw service points. With the same point filter I used for Bochum, 366 services were left.

## Entry 11

I ran the Essen replication with a new script, `run_essen_pipeline.py`, which does exactly what I did for Bochum in Entries 3 to 6. It uses the 1,125 m network threshold, Welch's t test, Essen Hauptbahnhof as the centre and Local Moran's I with k=8, 99 permutations and seed 42.

88.5% of Essen's 72,027 nodes are within a 15-minute walk of at least one service (85.8% in Bochum). The reversed result came out again. Low access nodes (n=8,267) are on average 3,693 m from the nearest historical site and high access nodes (n=63,760) 3,130 m. Welch's t=24.731, p<0.00001, Cohen's d=0.338. That is smaller than Bochum's 0.589, but in the same direction and highly significant. Local Moran's I also looked the same. The mean local I was 0.917 (0.923 in Bochum), 95.5% of low access nodes were in significant Low Low clusters (97.1% in Bochum), and neither city had significant High High clusters.

The confound check did not come out the same. In Essen the correlation between distance to a historical site and distance to the centre is r=0.405, much higher than Bochum's r=0.063. In the logistic regression with both distances, the sign of the site coefficient flipped. It was +0.0001 (p<0.00001) in Essen and -0.0005 in Bochum. So in Essen, once the centre is in the model, being farther from a historical site goes with better odds of access, not worse.

I checked if this was about the size of the dataset. With the first 6 sites the same correlation was r=0.475, and with 8 sites it dropped to r=0.405, but the sign still flipped. So the sample size seems to change how big the correlation is, but it does not fully explain the flip.

## Entry 12

When this unexpected result came up, I did what I did in Entry 7. I looked into it and did not throw it away or force my favourite explanation on it. I tested two possible explanations side by side, not just the one that fit the story better.

The first was that Essen's mining sites might simply lie closer to its centre than Bochum's, which are more spread out. The second was that the small Essen sample (8 sites against Bochum's 17) makes this correlation jump around more.

The change from 6 to 8 sites (r=0.475 to r=0.405) shows that the sample size moves the size of the correlation, but it does not explain the whole sign flip. So I wrote both explanations into Sections 4.6 and 7 of `GI_Research_Paper.md`, side by side, and did not pick only one cause. I put a bigger Essen dataset in future work, because finding exact coordinates for the other, less documented sites was not possible in this scope.

My conclusion from the two cities at that time was that the core finding replicates in both. Low access clusters in space and goes with distance from the historical industrial sites. [Superseded, Entries 17–18: against the random-site null model, the Essen result does not replicate, and the Bochum result is not specific to mining sites.] The further claim, that this effect is fully separate from the city centre, holds in Bochum but not in Essen. So I wrote that part up as true for Bochum only, until more data says otherwise.

## Entry 13

I noticed the two cities' interactive maps were made in different ways. The Bochum map was still an old QGIS2Web export from early in the project, but I had built the Essen map directly in Python with Folium. I rebuilt `outputs/maps/bochum_interactive_map.html` from the GeoPackage files (access results, mine and colony coordinates, GADM boundary) in the same style as Essen. It has dark CartoDB base tiles, orange markers for mines and light blue markers for colonies, and the popups show the site name, district and working years.

Bochum has 9,858 low access nodes. Drawing each one as a marker would be too much for a browser, so I show them as a heatmap layer. Essen's 8,267 such nodes are shown the same way. Both city boundaries use the same teal and cream colours.

One difference stays between the popups. The Essen popups have a source link (KuLaDig or Wikipedia) that I saved while digitizing. My Bochum data never had a source field, so the Bochum popups show only the name, district and working years. I did not change any coordinate or date in this rebuild. The data underneath (the digitized mines and colonies, the 69,393 node network and the boundary) stayed the same. Only the way the map is drawn changed. The QGIS2Web export was replaced by one HTML file made directly from my own GeoPackages. I updated `dashboard/pages/6_Interactive_Maps.py` to embed the new map with `components.html`, like the Essen page, and took the QGIS2Web mentions out of `README.md`.

## Entry 14

I went back to the Local Moran's I analysis of Entry 6, which used 99 permutations. That was fine then, but low for a stable p value with 69,393 nodes. I changed `PERMUTATIONS` in `spatial_clustering_lisa.py` from 99 to 999 and ran it again.

The results hardly moved. 10,273 nodes were significant (10,266 before), with 9,571 Low Low and 702 High Low (9,568 and 698 before). The mean local I stayed 0.923 and the 97.1% stayed the same. So the 99 permutation result was already stable and needed no fix.

I also tried another way of defining neighbours. In place of the 8 nearest nodes by straight line, `spatial_clustering_lisa_network.py` counts as neighbours all nodes within 750 m along the streets. This gave a very different result. 96.9% of nodes were significant (14.8% with the 8 nearest), and High High hot spots now dominated (53,421 of 67,210 significant nodes), not Low Low cold spots. I think the reason is that a fixed 750 m network distance gives each node a very different number of neighbours, maybe hundreds in dense areas, while the other method keeps it at 8. This is not a fair comparison with the original result, so I did not use it as a finding. I recorded it as an unfinished side experiment. A fair comparison would need a network distance that gives about 8 neighbours per node on average.

Next I dealt with the fact that nodes next to each other on a street are not independent. I wrote `network_block_bootstrap.py`. It splits the network into 2,598 connected blocks, each grown out from a random start node toward a target of 500 connected nodes. Then it resamples whole blocks with replacement 999 times and fits the difference of means and the logistic regression again each time. The observed distance difference (534.25 m) had a 95% bootstrap interval of [199.90, 885.16] m, which does not include 0. Both logistic regression coefficients also had intervals without 0. So here the resampling unit is the connected structure of the network itself, not each of the 69,393 nodes as if they were independent, and the result held. I added this to Section 7 (Limitations) of `GI_Research_Paper.md`, next to the note on node non-independence. I listed the network distance LISA attempt and a check of the block size under Section 8 (Future Work) as unfinished.

## Entry 15

I did the block size check that I had listed as future work. I wrote `network_block_bootstrap_sensitivity.py`, which runs the bootstrap of Entry 14 again with target block sizes of 250 and 1,000 nodes next to the original 500. I wanted to see if the interval only held for the 500 node choice.

With 250 nodes the interval was [292.21, 803.04]. With 500 nodes it was [199.90, 885.16], the same as Entry 14, as it should be with the same 500 node target and seed. With 1,000 nodes it was [135.78, 884.20]. None of the three includes 0, and the site coefficient keeps the same sign in all. The interval gets a bit wider with bigger blocks, which makes sense with fewer, larger resampling units. I moved this from Future Work into Section 7 as a finished robustness result. (Correction: I first reported different numbers here that I could not reproduce. The reason was that `make_network_blocks()` drew its random start node from an unsorted Python set. The order of that set depends on the string hash seed of the process, which changes from run to run whatever the numpy seed is. So the blocks themselves were not reproducible. I fixed it by sorting the node IDs before the random draw in both `network_block_bootstrap.py` and `network_block_bootstrap_sensitivity.py`. The numbers above are from the fixed, reproducible run.)

I also fixed a wording mistake in the Limitations section, which said the bootstrap blocks had about 500 nodes each on average. The script's own output shows the real average is about 27 nodes per block. I thought then that the many small, disconnected pieces of the walking network stop most blocks from growing near 500. [Correction, Entry 17: the network is one connected component, and blocks stay small because they are hemmed in by earlier blocks.] I added a note in Section 3.3 that the access flag is one yes-or-no indicator, at least one service of any kind within 15 minutes. It is not a score per category or a weighted score. The original text had not made this clear enough.

## Entry 16

The paper, this log and `essen_results.json` all said Essen had "8 sites, 4 mines + 4 colonies". While reviewing that number I opened `essen_coal_mines.gpkg` and `essen_zechensiedlungen.gpkg` themselves and found only 6 sites (3 mines and 3 colonies). Zeche Pörtingsiepen and Kolonie Beisen, which I had digitized and named in Section 3.7 of the paper, were missing. Most likely I had saved an earlier export over the final one without noticing. `essen_accessibility_with_distance.gpkg` and `essen_results.json` still held the right 8 site numbers from the last full run, so the numbers in the paper were never wrong. But if anyone had run `run_essen_pipeline.py` on the repository as it was then, they would have got the old 6 site result (r=0.475), not the 8 site result I reported (r=0.405).

I checked where both missing sites are again. Zeche Pörtingsiepen is in Fischlaken (51.394868°N, 7.043953°E, from German Wikipedia and historischesportal.essen.de) and Kolonie Beisen in Katernberg (51.49247°N, 7.06959°E, from KuLaDig, linked to Zeche Zollverein). I added both back into the two GeoPackage files with the same columns as the other rows. Then I ran the distance, correlation, logistic regression and Local Moran's I steps of `run_essen_pipeline.py` again on the corrected 8 sites. I got mean_dist_low=3,693.4 m, mean_dist_high=3,129.9 m, t=24.732, d=0.338, r=0.4048, logistic coefficient=+0.000114, mean local I=0.917, and 95.5% of low access nodes in significant Low Low clusters. These match the paper and `essen_results.json` almost exactly, so these are the right 2 sites and not a rough guess. I made `essen_accessibility_with_distance.gpkg` and `essen_results.json` again from the corrected files. Now the whole pipeline can be run again from the data in the repository. It no longer depends on an old output that could not be reproduced.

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
