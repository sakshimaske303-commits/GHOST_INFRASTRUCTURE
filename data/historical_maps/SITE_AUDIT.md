# Historical sites: fact audit (December 2026, v2.2)

**Version 2.3 no longer uses this site list.** It uses a layer built by a written rule, in `data/sites_v23/`, with every decision and its reason in `colliery_decisions.csv` and `colony_decisions.csv` (`docs/GI_Development_Log.md`, Entries 21 to 23). This file records the v2.2 audit and stays for the record.

This file records how every historical site used in the study was checked. It covers names, districts, dates and coordinates. The corrected tables are `data/historical_maps/coal_mines.csv` and `zechensiedlungen.csv` (Bochum) and the `_essen` versions. Each Bochum row has a `source` and an `audit_note` column. The Essen tables have a `source` column only.

## What the site layer is

The study does not use a full register of collieries. Bochum alone had about 287 collieries over its mining history, most of them small adit mines (de.wikipedia, Liste von Bergwerken in Bochum). The layer is a defined subset. It contains 13 large deep-mining collieries (Tiefbauzechen) and 4 colliery housing estates that are documented in the regional and municipal heritage record (RVR Route Industriekultur, Themenroute 29, and the Denkmalliste der Stadt Bochum). Each site is one point. For collieries the point is one shaft of the main shaft complex. For housing estates it is a point inside the estate. Essen uses the same rule with 4 collieries and 4 estates.

This subset favours large, well-documented sites. Many of them are heritage sites today. The paper treats this as a limitation.

## How the checks were done

- Names and districts were checked against the RVR Themenroute 29 guide, the Stadt Bochum Denkmalliste, KuLaDig and the German Wikipedia articles on each colliery, which cite Huske, *Die Steinkohlenzechen im Ruhrrevier* (3rd ed., 2006).
- Dates were checked against the same sources. Where sources disagree, both are given in the audit note.
- Coordinates were compared with the coordinate given in the source. A point within 500 m of the documented location was accepted. A point further away was corrected.
- The Bochum colliery coordinates lie 0 to 23 m from the coordinates in the German Wikipedia articles. Earlier versions named Mindat.org as the source. The attribution now names the articles and the sources they cite.

## Result for Bochum

| Site | Name | Dates | Coordinate | Action |
|---|---|---|---|---|
| Zeche Hannover | ok | ok (1857–1973) | 23 m from shaft 1 | name in German form |
| Zeche Vereinigte Constantin der Große | was "Constantin der Grosse" | closure 1967, was 1973 | 0 m | name and closure corrected, district set to Riemke |
| Zeche Hannibal | ok | ok | 1 m | none |
| Zeche Vereinigte Engelsburg | was "Utd. Engelsburg" | ok | 1 m | name corrected |
| Zeche Vereinigte General & Erbstollen | was "General" | ok (closure 1928) | 2 m | full name |
| Zeche Hasenwinkel | ok | closure 1923, was 1926 | not independently confirmed | closure corrected |
| Zeche Friederika | was "Friederica" | opening 1868, was 1869 | 0 m from article, 413 m from GD NRW geotope | name and opening corrected, district set to Wiemelhausen |
| Zeche Lothringen | ok | ok | 0 m | district set to Gerthe |
| Zeche Dannenbaum | ok | closure disputed (1958 or 1960) | 0 m | dispute noted |
| Zeche Neu-Iserlohn | ok | closure 1955, was 1968 | 1 m | closure corrected |
| Zeche Heinrich Gustav | ok | ok | 0 m | none |
| Zeche Mansfeld | ok | ok | 1 m (shaft Colonia) | none |
| Zeche Holland | ok | ok (1856–1974) | 0 m | note that Wattenscheid was separate until 1975 |
| Siedlung Dahlhauser Heide | ok | ok | 143 m | none |
| Kolonie Hannover | ok | ok | **1.29 km off** | **coordinate corrected** to the listed estate in Günnigfeld |
| Am Rübenkamp | was "Am Ruebenkamp" | ok | not independently confirmed | umlaut restored |
| Siedlung Am Schamberge | ok | ok | **2.06 km off** | **coordinate corrected** to the listed estate in Linden |

## Result for Essen

All four estates match their source coordinates (0 m). Zeche Carl Funke (173 m) and Zeche Zollverein (191 m from the colliery coordinate, the point is Schacht XII) are within the tolerance. Two collieries had several shaft sites, and their points do not match the shaft given in the German Wikipedia infobox. The point for Zeche Vereinigte Helene & Amalie lies 2.8 km from that shaft and is taken from the KuLaDig record cited in the table. The point for Zeche Pörtingsiepen lies 1.4 km from it and is taken from the Essen historical portal. I have not yet checked these two points against the cited records themselves, so both are marked as unverified. The dates in the Essen tables match the sources. The development log gave 1972 for the closure of Zeche Pörtingsiepen. The correct year is 1973, as in the table (noted in Entry 20 of the development log).

## Closure of the last colliery

The last colliery within the city of Bochum as it was before 1975 was Zeche Hannover, closed in 1973 (LWL-Industriemuseum, de.wikipedia). Zeche Holland in Wattenscheid closed on 15 January 1974. Wattenscheid became part of Bochum on 1 January 1975 under the North Rhine-Westphalia municipal reorganisation law. So "the last colliery in today's Bochum closed in 1974" is correct only for today's city area.

## Sources

- Regionalverband Ruhr. *Route Industriekultur, Themenroute 29. Bochum, Industriekultur im Herzen des Reviers*. Deposit copy at https://e-pflicht.ulb.hhu.de/download/pdf/386568
- Stadt Bochum. Denkmalliste der Stadt Bochum, Siedlungen. https://www.bochum.de/Denkmalschutz-/-Denkmalpflege/Denkmalliste-der-Stadt-Bochum/Siedlungen
- LWL-Industriemuseum. Zeche Hannover, history. https://zeche-hannover.lwl.org/en/his/
- Geologischer Dienst NRW. Geotop GK-4509-019, Geologischer Garten Bochum. https://www.gd.nrw.de/wms_html/geotope/GK-4509-019.pdf
- KuLaDig. Zeche Holland 3/4/6 in Wattenscheid. https://www.kuladig.de/Objektansicht/Drucken/O-89701-20140406-51
- Bezirksregierung Arnsberg. Betriebschronik der Wasserhaltung Zollverein (closures of Hannover 1973 and Holland 1974). https://www.bra.nrw.de/system/files/media/document/file/betriebschronik_der_wasserhaltung_zollverein.pdf
- Gesetz zur Neugliederung der Gemeinden und Kreise des Neugliederungsraumes Ruhrgebiet (GV. NW. 1974 S. 256). https://recht.nrw.de/lrgv/gesetz/01072012-gesetz-zur-neugliederung-der-gemeinden-und-kreise-des-neugliederungsraumes/
- German Wikipedia articles on each colliery, which cite J. Huske, *Die Steinkohlenzechen im Ruhrrevier. Daten und Fakten von den Anfängen bis 2005*, 3rd ed., Deutsches Bergbau-Museum Bochum, 2006.
