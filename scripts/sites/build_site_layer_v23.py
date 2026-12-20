"""
build_site_layer_v23.py  --  builds the v2.3 site layer by the written rule (GI_Development_Log.md, Entries 21 and 22).

Collieries. A Wikidata entry whose German name starts with "Zeche", whose coordinate lies inside today's city
boundary and which has a German Wikipedia article. It is in the layer if the article's infobox years overlap
1900-1914 and the article text names a shaft. Where the infobox has no year, or the text clearly says the
colliery was not working in 1900-1914 or had no shaft of its own, the decision was made by reading the article
and is written in OVERRIDES with its reason. The point is the Wikidata coordinate. Where it lies more than 500 m
from the article's own coordinate, the article's is used. Entries less than 100 m apart count as one site.

Colonies. Bochum: settlements in the city's monument list (open data "Bochum - Denkmäler - Siedlung") whose
page on www.bochum.de/denkmal names a colliery, a mining company or the owner of a named colliery as builder
(BOCHUM_COLONIES). Essen: Wikidata settlements inside the city whose Wikipedia article says a colliery or mining
company built them (ESSEN_COLONIES).

Run from the repository root after download_v23_inputs.py and download_v23_articles.py:
    python scripts/sites/build_site_layer_v23.py
Outputs: data/sites_v23/colliery_decisions.csv, colony_decisions.csv, site_layer_v23.csv
"""
import json
import re
import urllib.parse

import geopandas as gpd
import numpy as np
import pandas as pd
from pyproj import Transformer

D = "data/sites_v23/"
T = Transformer.from_crs(4326, 32632, always_xy=True)
SHAFT = re.compile(
    r"Schacht\w*[^.]{0,150}?(abgeteuft|geteuft|niedergebracht|Teufbeginn|in Förderung|Förderung aufgenommen|Förderung begann)"
    r"|(abgeteuft|geteuft|niedergebracht|Abteufen|Teufarbeiten|Teufen)[^.]{0,120}?Schacht"
    r"|Förderschacht|Seigerschacht|seigere[rn]? Schacht|tonnlägige[rn]? Schacht|Tiefbauschacht|Malakow|Schachtanlage")
WINDOW = re.compile(r"\b19(0\d|1[0-4])\b")

OVERRIDES = {  # (city,label): (in?, reason)
 ('bochum','Zeche Bruchstraße'):(True,'Article: first shaft built from 1872, shafts 2-4 filled after closure in 1962.'),
 ('bochum','Zeche Flora'):(False,'Article: no work between about 1890 and 1925, so not working in 1900-1914.'),
 ('bochum','Zeche Gekrönte Antonia'):(False,'Article: idle after 1865 except briefly in 1880, reopened only in 1921.'),
 ('bochum','Zeche Schwarze Junge'):(False,'Article: closed 1837, field part of Maria Anna Steinbank from 1893, not working on its own in 1900-1914.'),
 ('bochum','Zeche Eulenbaum'):(True,'No infobox years. Article: shaft Eulenbaum sunk 1898 for Dannenbaum II, closed 1918.'),
 ('bochum','Zeche Lothringen'):(True,'No start year in infobox. Article: shaft 1 sunk from 1872, colliery closed 1967.'),
 ('bochum','Zeche Prinz von Preußen'):(True,'No infobox years. Article: shaft Oeynhausen sunk from 1856, joined Caroline 1921.'),
 ('bochum','Zeche Vereinigte General & Erbstollen'):(True,'No start year in infobox. Article: shaft Harz from 1878, closed 1928.'),
 ('bochum','Zeche Vollmond'):(True,'No start year in infobox. Article: shafts Victoria, Gisbert, Caroline, peak output 1907, closed 1926.'),
 ('bochum','Zeche Neuruhrort'):(False,'No infobox years. Article: adit mine, first shaft only in 1920, no work shown for 1900-1914.'),
 ('bochum','Zeche Pfingstblume'):(False,'No infobox years. Article: adit mine, no shaft.'),
 ('bochum','Zeche Christians Erbstollen'):(False,'No infobox years. Article: adit mine, 1768-1898.'),
 ('bochum','Zeche Im Rauendahl'):(False,'No infobox years. Article: small mine 1952-1957.'),
 ('bochum','Zeche Bochum'):(False,'Not a colliery (a music club).'),
 ('essen','Zeche Carl Hugo'):(False,'Article: worked by adit (Stollenbau), no shaft of its own.'),
 ('essen','Zeche Emilie'):(False,'Article: only trial work with an adit in 1909, no shaft.'),
 ('essen','Zeche Flöte'):(False,'Article: no work between 1839 and 1924.'),
 ('essen','Zeche Nottekampsbank I'):(False,'Article: closed 1886, reopened 1921.'),
 ('essen','Zeche Robert'):(False,'Article: adit mine, no work between 1875 and 1915.'),
 ('essen','Zeche Dohm’s Erbstollen'):(False,'Article: adit mine, closed 1868.'),
 ('essen','Zeche Geitling'):(False,'Article (Steele-Horst): closed 1815.'),
 ('essen','Zeche Mühle'):(False,'Article: adit mine (Stollenbau), no shaft.'),
 ('essen','Zeche Gottfried Wilhelm'):(True,'Article: two shafts sunk from 1907, coal from 1909.'),
 ('essen','Zeche Hagenbeck'):(True,'Article: shafts 1 and 2, output 454,066 t in 1905.'),
 ('essen','Zeche Hero'):(True,'Article: shaft Prinz Georg sunk from 1896, closed April 1900.'),
 ('essen','Zeche Vereinigte Himmelsfürster Erbstollen'):(True,'Article: shaft Hoffnung in work, infobox 1831-1908.'),
 ('essen','Zeche Vereinigte Louise'):(False,'Article: coal hoisted through the shaft of Zeche Richradt, no shaft of its own.'),
 ('essen','Zeche Vereinigte Mülheimerglück'):(False,'Article: adits and surface inclines only, no shaft.'),
 ('essen','Zeche Nöckerskottenbank'):(False,'Article: coal hoisted through a shaft of Zeche Paul, no shaft of its own.'),
 ('essen','Zeche Johann Deimelsberg'):(True,'No start year in infobox. Article: shafts Deimelsberg 1 (from 1853) and 2, closed 1928.'),
 ('essen','Zeche Katharina'):(True,'No start year in infobox. Article: shaft Katharina sunk 1899-1901, closed 1972.'),
 ('essen','Zeche Wolfsbank'):(True,'No start year in infobox. Article: shafts Wolfsbank 2/3 and Neuwesel, closed 1966.'),
 ('essen','Zeche Steingatt'):(True,'No infobox years. Article: shafts Laura and Carl, company liquidated 1903.'),
 ('essen','Zeche Richradt'):(True,'No start year in infobox. Article: shaft Dreckbank, about 100,000 t around 1900, closed 1910.'),
 ('essen','Zeche Vereinigte Gewalt & Gottvertraut'):(True,'No start year in infobox. Article: shafts from 1810, worked until 1902.'),
 ('essen','Zeche Pauline'):(True,'No infobox years. Article: shafts Dorothea and Fritz, worked as Pörtingsiepen IV until 1916.'),
 ('essen','Zeche Bredeneyer Crone'):(False,'No infobox years. Article: used the shaft of Langenbrahm, field taken over by Langenbrahm 1893/1900.'),
 ('essen','Zeche Plaetzgesbank'):(False,'No infobox years. Article: not working between 1886 and 1922.'),
 ('essen','Zeche Nierbank'):(False,'No start year in infobox. Article: closed 1856.'),
 ('essen','Zeche Vereinigte Henriette'):(False,'No start year in infobox. Article: closed 1878.'),
 ('essen','Zeche König Wilhelm'):(False,'A company that owned several shaft sites, not a site. Its shaft sites have their own entries.'), ('bochum','Zeche Siebenplaneten'):(True,'Infobox 1875-1955, shafts Eduard and Mathilde. The article text names no year 1900-1914 but describes no stop.'),
 ('essen','Zeche Carl'):(True,'Infobox 1861-1929, shaft from 1855. The article text names no year 1900-1914 but describes no stop.'),
 ('essen','Zeche Christian Levin'):(True,'Infobox 1856-1958, first shaft 1857-1861. The article text names no year 1900-1914 but describes no stop.'),
 ('essen','Zeche Zollverein Schacht 4/5/11'):(True,'Article: coal was mined here from 1893 to 1967.'),
 ('essen','Zeche Übereinkunft'):(True,'Infobox 1834-1923, inclined shaft named. The article describes no stop between 1848 and 1915.'),
}

BOCHUM_COLONIES = { # ID: (include, builder/reason from the city's page www.bochum.de/denkmal/<page>)
'A059':(True,'Built by the Krupp building office for the workforce of Zeche Hannover (Krupp owned the colliery).'),
'A118':(True,'Built in the 1880s by the building department of Zeche Friedlicher Nachbar, a miners settlement.'),
'A221':(False,'Built by the Bochumer Verein for its steelworks staff.'),
'A243':(False,'The page names no builder.'),
'A254':(False,'The page names no builder.'),
'A259':(False,'The page names no builder.'),
'A278':(False,'The page names no builder (only that it lies near the former colliery).'),
'A298':(True,'Builder was Zeche Hasenwinkel.'),
'A305':(True,'Built around 1910 by the mining company Prinz Regent for its employees.'),
'A307':(True,'Built around 1880 by Zeche Hasenwinkel for its miners.'),
'A351':(False,'Built for a civil servants housing association.'),
'A425':(False,'Built 1888-1892 by three private builders, bought later by Zeche Hannover.'),
'A453':(True,'Planned and built by the building department of Zeche Friedlicher Nachbar.'),
'A456':(False,'Built by Dr. C. Otto & Co., a coke-oven firm, not a mining company.'),
'A515':(True,'Built 1910-1914 by the Bochumer Verein, owner of Zeche Engelsburg, for officials of the colliery.'),
'A552':(True,'Builder was the mining company AG Steinkohlenbergwerk Nordstern, for officials of Zeche Holland.'),
'A554':(True,'Builder was Zeche Holland (1922).'),
'A556':(False,'A camp of 1943/44 for workers of Zeche Constantin. The page names no builder.'),
'A615':(False,'A camp of about 1940 for forced labourers at Lothringen. The page names no builder.'),
'A646':(False,'Built by the Bochumer Verein for its steelworks staff.'),
'A650':(False,'Builder was Dr. C. Otto & Co., a coke-oven firm, not a mining company.'),
'A707':(False,'Built for a housing cooperative.'),
'A708':(False,'Built for a non-profit housing association.'),
}

ESSEN_COLONIES = {'Kolonie Hegemannshof':'Article: planned by the building office of Zeche Zollverein.',
'Kolonie Ottekampshof':'Article: colony of Zeche Zollverein, south of shaft 4/5/11.',
'Kolonie Zollverein III':'Article: begun in 1880 with shaft III of Zeche Zollverein.',
'Siedlung Theobaldstraße':'Article: the last settlement built by the Zollverein colliery builders themselves.',
'Mathias-Stinnes-Siedlung':'Article: built 1890-1910 for the miners of Zeche Mathias Stinnes.',
'Siedlung Carl Funke':'Article: built 1900-1901 by the Rheinische Anthrazit-Kohlenwerke AG for the miners of Zeche Carl Funke.'}


def load_articles(city):
    with open(D + f"raw/{city}_dewiki_articles.json", encoding="utf-8") as f:
        return json.load(f)


def clean(w):
    w = re.sub(r"\{\{Infobox Bergwerk.*?\n\}\}", "", w, flags=re.S)
    w = re.sub(r"<ref[^>]*/>", "", w)
    w = re.sub(r"<ref[^>/]*>.*?</ref>", "", w, flags=re.S)
    w = re.sub(r"<!--.*?-->", "", w, flags=re.S)
    w = re.sub(r"\[\[(?:Datei|File|Bild):[^\]]*\]\]", "", w)
    w = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", w)
    w = w.split("== Literatur")[0].split("== Einzelnachweise")[0].split("== Weblinks")[0]
    return re.sub(r"\s+", " ", w)


def infobox(w, key):
    m = re.search(r"\{\{Infobox Bergwerk(.*?)\n\}\}", w, re.S)
    if not m:
        return ""
    m2 = re.search(r"\|\s*" + key + r"\s*=([^\n|]*)", m.group(1))
    return m2.group(1).strip() if m2 else ""


def year(s):
    s = re.sub(r"<ref.*", "", s)
    m = re.findall(r"1[5-9]\d\d|20\d\d", s)
    return int(m[0]) if m else None


def degrees(s):
    s = s.strip()
    if not s:
        return np.nan
    if "/" in s:
        v, f = 0.0, 1.0
        for q in [x.strip() for x in s.split("/") if x.strip()]:
            if re.match(r"^[0-9.]+$", q):
                v += float(q) / f
                f *= 60
        return v
    m = re.match(r"^[0-9.]+", s)
    return float(m.group(0)) if m else np.nan


ESSEN_EXCLUDED = {  # Entry 24: each excluded Essen settlement with its own reason, from its article
    "Arbeiterkolonie Baumhof": "Article: built in 1871 by the firm Krupp for its workers. Not a colliery or mining company.",
    "Arbeiterkolonie Kronenberg": "Article: built mostly 1871-1874 by the firm Fried. Krupp for its workers. Not a colliery or mining company.",
    "Arbeiterkolonie Nordhof": "Article: built in 1871 by the firm Krupp for its workers. Not a colliery or mining company.",
    "Arbeiterkolonie Schederhof": "Article: built in 1873 by the firm Krupp for its workers. Not a colliery or mining company.",
    "Arbeiterkolonie Westend": "Article: the first works settlement of the firm Krupp in Essen, from 1863. Not a colliery or mining company.",
    "Eyhofsiedlung": "Article: an early Weimar-era settlement planned for the Gemeinnütziger Bauverein Essen-Stadtwald, for the middle class. Not a colliery or mining company.",
    "Siedlung Alfredshof": "Article: a workers' settlement of the firm Krupp, planned from 1891. Not a colliery or mining company.",
    "Siedlung Brandenbusch": "Article: laid out by the Friedrich Krupp AG for staff of the Villa Hügel, from 1885. Not a colliery or mining company.",
    "Siedlung Breilsort": "Article: built from 1916 through the Margarethe-Krupp-Stiftung für Wohnungsfürsorge. Not a colliery or mining company.",
    "Siedlung Feldhaushof": "Article: the first settlement of the Allgemeiner Bauverein Essen AG (Allbau), founded by the City of Essen in 1919. Not a colliery or mining company.",
    "Siedlung Friedrichshof": "Article: a workers' settlement for the Krupp steelworks, from the 1890s. Not a colliery or mining company.",
    "Siedlung Luisenhof": "Article: 151 works flats built 1910-1912 and 140 more in 1916-1917 for Krupp workers. Not a colliery or mining company.",
    "Siedlung Margarethenhöhe": "No German Wikipedia article is linked to this Wikidata entry in the download, so the rule cannot be applied. Left out.",
    "Siedlung Pottgießerhof": "Article: a Krupp housing settlement built in the mid-1930s. Not a colliery or mining company.",
    "Verwaltungsgebäude des Siedlungsverbands Ruhrkohlenbezirk": "An administration building, not a settlement, and no German Wikipedia article is linked to it in the download. Left out.",
    "Zollvereinsiedlung Heinrich-Lersch-Straße": "Article: built 1921-1931 by the housing company Bergmannsiedlung Essen-Nord, not by the colliery itself, although tenancy stayed tied to work at Zeche Zollverein. The builder rule is not met, so it is left out. A borderline case.",
}


def title_of(url):
    return urllib.parse.unquote(url.rsplit("/wiki/", 1)[-1]).replace("_", " ")


def collieries():
    rows = []
    for city in ["bochum", "essen"]:
        arts = load_articles(city)
        c = pd.read_csv(D + f"{city}_wikidata_candidates.csv").fillna("")
        c = c[(c.inside_boundary.astype(str) == "True") & c.label.str.match(r"^Zeche")]
        for _, r in c.iterrows():
            t = title_of(r.dewiki) if r.dewiki else ""
            if t not in arts:
                rows.append(dict(city=city, qid=r.qid, label=r.label, lat=r.lat, lon=r.lon, article=False))
                continue
            w = arts[t]["wikitext"]
            txt = clean(w)
            y0, y1 = year(infobox(w, "BETRIEBSJAHRE_VON")), year(infobox(w, "BETRIEBSJAHRE_BIS"))
            span = y0 is not None and y1 is not None and y0 <= 1914 and y1 >= 1900
            mention = bool(WINDOW.search(txt)) or (y0 is not None and 1900 <= y0 <= 1914) or (y1 is not None and 1900 <= y1 <= 1914)
            rows.append(dict(city=city, qid=r.qid, label=r.label, title=t, revid=arts[t]["revid"], lat=r.lat, lon=r.lon,
                             article=True, y0=y0, y1=y1, shaft=bool(SHAFT.search(txt)), period=span and mention,
                             ib_lat=degrees(infobox(w, "BREITENGRAD")), ib_lon=degrees(infobox(w, "LÄNGENGRAD"))))
    d = pd.DataFrame(rows)
    d["include"] = d.article & d.period.fillna(False).astype(bool) & d.shaft.fillna(False).astype(bool)
    d["reason"] = np.where(d.include, "Rule met: infobox working years overlap 1900-1914 and the article names a shaft.", "Rule not met.")
    for (city, label), (inc, why) in OVERRIDES.items():
        m = (d.city == city) & (d.label == label)
        assert m.sum() >= 1, (city, label)
        d.loc[m, "include"] = inc
        d.loc[m, "reason"] = why
    d.loc[~d.article.astype(bool), "reason"] = "No German Wikipedia article."
    x, y = T.transform(d.lon.values, d.lat.values)
    xi, yi = T.transform(d.ib_lon.values, d.ib_lat.values)
    d["dist_to_article_coord_m"] = np.round(np.hypot(x - xi, y - yi), 0)
    d.to_csv(D + "colliery_decisions.csv", index=False)
    return d


def colonies():
    rows = []
    g = gpd.read_file(D + "bochum_denkmal_siedlung.geojson")
    g["id"] = g.denkmal_ei.str.rsplit("/", n=1).str[-1].str.replace(".pdf", "", regex=False)
    u = g.to_crs(32632).dissolve("id", aggfunc="first").reset_index()
    p = gpd.GeoSeries(u.geometry.representative_point(), crs=32632).to_crs(4326)
    for i, r in u.iterrows():
        inc, why = BOCHUM_COLONIES[r.id]
        rows.append(dict(city="bochum", layer="colony", name=r.bezeichnun, source_id=r.id,
                         source="Stadt Bochum, Denkmäler - Siedlung (open data) and " + r.merkmale,
                         lat=round(p.iloc[i].y, 6), lon=round(p.iloc[i].x, 6), include=inc, reason=why))
    c = pd.read_csv(D + "essen_wikidata_candidates.csv").fillna("")
    c = c[(c.inside_boundary.astype(str) == "True") & c.label.str.contains("Siedlung|Kolonie", case=False)]
    for _, r in c.iterrows():
        rows.append(dict(city="essen", layer="colony", name=r.label, source_id=r.qid, source=r.dewiki, lat=r.lat, lon=r.lon,
                         include=r.label in ESSEN_COLONIES,
                         reason=ESSEN_COLONIES.get(r.label, ESSEN_EXCLUDED.get(r.label, "Not checked."))))
    col = pd.DataFrame(rows)
    col.to_csv(D + "colony_decisions.csv", index=False)
    return col


def main():
    m = collieries()
    m = m[m.include].copy()
    far = m.dist_to_article_coord_m > 500
    m["use_lat"] = np.where(far, m.ib_lat, m.lat)
    m["use_lon"] = np.where(far, m.ib_lon, m.lon)
    m["coord_note"] = np.where(far, "Article coordinate used (Wikidata point " + m.dist_to_article_coord_m.astype(str) + " m away).",
                               np.where(m.ib_lat.isna(), "No coordinate in the article, Wikidata point used.",
                                        "Wikidata point, within " + m.dist_to_article_coord_m.fillna(0).astype(int).astype(str) + " m of the article coordinate."))
    rows = []
    for city in ["bochum", "essen"]:
        s = m[m.city == city].sort_values("label").reset_index(drop=True)
        x, y = T.transform(s.use_lon.values, s.use_lat.values)
        P = np.c_[x, y]
        grp = list(range(len(s)))
        for i in range(len(s)):
            for j in range(i):
                if np.hypot(*(P[i] - P[j])) < 100:
                    grp[i] = grp[j]
        s["group"] = grp
        yr = lambda v: "?" if pd.isna(v) else str(int(v))
        for _, d in s.groupby("group"):
            rows.append(dict(city=city, layer="colliery", name=" / ".join(d.label), source_id=" / ".join(d.qid),
                             source=" / ".join("https://de.wikipedia.org/wiki/" + d.title.str.replace(" ", "_")
                                               + " (revision " + d.revid.astype(int).astype(str) + ")"),
                             lat=round(d.use_lat.iloc[0], 6), lon=round(d.use_lon.iloc[0], 6),
                             years=" / ".join(yr(a) + "-" + yr(b) for a, b in zip(d.y0, d.y1)),
                             reason=" | ".join(d.reason), coord_note=" | ".join(d.coord_note)))
    col = colonies()
    col = col[col.include].drop(columns="include").assign(coord_note="Point inside the listed area (Bochum) or Wikidata point (Essen).")
    layer = pd.concat([pd.DataFrame(rows), col], ignore_index=True)
    layer.to_csv(D + "site_layer_v23.csv", index=False)
    print(layer.groupby(["city", "layer"]).size().to_string())


if __name__ == "__main__":
    main()
