"""
download_v23_inputs.py  --  the new inputs for the v2.3 plan (Development Log, Entry 21).

Downloads, for Bochum and Essen:
  1. doctors' practices and bakeries from OpenStreetMap, inside each city boundary buffered by 2 km
     (amenity=doctors, healthcare=doctor, shop=bakery). The other service types are already in
     <city>_essential_services_buffer2km.gpkg.
  2. candidate collieries and colonies from Wikidata: every entry with a coordinate in the box around
     the city whose German name starts with Zeche, Schacht or Bergwerk, or contains Siedlung or Kolonie.
     These are only candidates. The site layer is built from them by the written rule in Entry 21.
  3. for Bochum, the settlements in the city's monument list (open data "Bochum - Denkmäler - Siedlung",
     Stadt Bochum, Datenlizenz Deutschland Namensnennung 2.0).

Run from the repository root:   python scripts/acquisition/download_v23_inputs.py
Needs: data/boundaries/bochum_city.gpkg and essen_city.gpkg (python scripts/acquisition/extract_city_boundaries.py).
Outputs:
  data/osm_network/<city>_extra_services_buffer2km.gpkg
  data/sites_v23/<city>_wikidata_candidates.csv
  data/sites_v23/bochum_denkmal_siedlung.geojson
  data/sites_v23/v23_download_metadata.json      download dates, versions, counts

As in download_network_buffered.py, Overpass requests are retried and then sent to a mirror server,
and files that already exist are not downloaded again.
"""
import datetime
import json
import os
import time

import geopandas as gpd
import osmnx as ox
import pandas as pd
import requests
from shapely.geometry import Point
from shapely.ops import unary_union

BUFFER_M = 2000
UTM = "EPSG:32632"
OSM_OUT = os.path.join("data", "osm_network")
SITES_OUT = os.path.join("data", "sites_v23")
CITIES = {"bochum": "data/boundaries/bochum_city.gpkg", "essen": "data/boundaries/essen_city.gpkg"}
EXTRA_TAGS = {"amenity": ["doctors"], "healthcare": ["doctor"], "shop": ["bakery"]}
OVERPASS_URLS = ["https://overpass-api.de/api", "https://overpass.kumi.systems/api"]
WAITS_S = [30, 60, 120, 240]
WIKIDATA_URL = "https://query.wikidata.org/sparql"
USER_AGENT = "GhostInfrastructure/2.3 (https://github.com/sakshimaske303-commits)"
BOCHUM_SIEDLUNG_URL = ("https://bochum.opendata.ruhr/dataset/da00d19e-2349-4051-a0f1-dbd156ac1a5a/resource/"
                       "53e38f9b-89b2-4ff8-8841-73b975951d3b/download/bochum_denkmal_siedlung.geojson")

SPARQL = """
SELECT ?item ?label ?coord ?inception ?dissolved ?opened ?closed ?typeLabel ?article WHERE {{
  SERVICE wikibase:box {{
    ?item wdt:P625 ?coord .
    bd:serviceParam wikibase:cornerSouthWest "Point({minx} {miny})"^^geo:wktLiteral .
    bd:serviceParam wikibase:cornerNorthEast "Point({maxx} {maxy})"^^geo:wktLiteral .
  }}
  ?item rdfs:label ?label . FILTER(LANG(?label) = "de")
  FILTER(REGEX(?label, "^(Zeche|Schacht|Bergwerk)|Siedlung|Kolonie", "i"))
  OPTIONAL {{ ?item wdt:P571 ?inception }}
  OPTIONAL {{ ?item wdt:P576 ?dissolved }}
  OPTIONAL {{ ?item wdt:P1619 ?opened }}
  OPTIONAL {{ ?item wdt:P3999 ?closed }}
  OPTIONAL {{ ?item wdt:P31 ?type . ?type rdfs:label ?typeLabel . FILTER(LANG(?typeLabel) = "de") }}
  OPTIONAL {{ ?article schema:about ?item ; schema:isPartOf <https://de.wikipedia.org/> }}
}}
"""


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def with_retries(label, fn):
    for url in OVERPASS_URLS:
        ox.settings.overpass_url = url
        for attempt, wait in enumerate([0] + WAITS_S):
            if wait:
                print(f"  waiting {wait} s before retrying {label} ...")
                time.sleep(wait)
            try:
                return fn()
            except Exception as e:
                print(f"  {label}: attempt {attempt + 1} on {url} failed: {type(e).__name__}: {str(e).splitlines()[0][:150]}")
    raise SystemExit(f"{label}: all attempts failed. Wait a while and run the script again; "
                     "files already downloaded are kept.")


def http_get(label, url, **kw):
    for attempt, wait in enumerate([0] + WAITS_S):
        if wait:
            print(f"  waiting {wait} s before retrying {label} ...")
            time.sleep(wait)
        try:
            r = requests.get(url, headers={"User-Agent": USER_AGENT}, timeout=180, **kw)
            r.raise_for_status()
            return r
        except Exception as e:
            print(f"  {label}: attempt {attempt + 1} failed: {type(e).__name__}: {str(e)[:150]}")
    raise SystemExit(f"{label}: all attempts failed. Run the script again later.")


def wikidata_candidates(city_poly_utc):
    box = gpd.GeoSeries([city_poly_utc.buffer(1000)], crs=UTM).to_crs("EPSG:4326").total_bounds
    q = SPARQL.format(minx=box[0], miny=box[1], maxx=box[2], maxy=box[3])
    r = http_get("Wikidata", WIKIDATA_URL, params={"query": q, "format": "json"})
    rows = []
    for b in r.json()["results"]["bindings"]:
        lon, lat = b["coord"]["value"].replace("Point(", "").replace(")", "").split()
        rows.append({"qid": b["item"]["value"].rsplit("/", 1)[-1], "label": b["label"]["value"],
                     "lat": float(lat), "lon": float(lon),
                     **{k: b[k]["value"][:10] if k in b else "" for k in ["inception", "dissolved", "opened", "closed"]},
                     "type": b.get("typeLabel", {}).get("value", ""),
                     "dewiki": b.get("article", {}).get("value", "")})
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    # one row per entry: join the instance-of labels, keep the first non-empty value of every date
    df = df.replace("", pd.NA)
    agg = {c: "first" for c in ["label", "lat", "lon", "inception", "dissolved", "opened", "closed", "dewiki"]}
    agg["type"] = lambda s: "|".join(sorted({t for t in s if isinstance(t, str) and t}))
    df = df.groupby("qid", as_index=False).agg(agg).fillna("")
    pts = gpd.GeoSeries([Point(xy) for xy in zip(df["lon"], df["lat"])], crs="EPSG:4326").to_crs(UTM)
    df["inside_boundary"] = pts.within(city_poly_utc).values
    return df.sort_values("label").reset_index(drop=True)


def main():
    os.makedirs(OSM_OUT, exist_ok=True)
    os.makedirs(SITES_OUT, exist_ok=True)
    meta_path = os.path.join(SITES_OUT, "v23_download_metadata.json")
    meta = {"osmnx_version": ox.__version__, "extra_tags": EXTRA_TAGS, "buffer_m": BUFFER_M, "cities": {}}
    if os.path.exists(meta_path):
        with open(meta_path, encoding="utf-8") as f:
            meta["cities"] = json.load(f).get("cities", {})

    def save_meta():
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2, ensure_ascii=False)

    for city, path in CITIES.items():
        print(f"\n=== {city} ===")
        city_poly = unary_union(list(gpd.read_file(path).to_crs(UTM).geometry))
        rec = meta["cities"].setdefault(city, {})

        svc_path = os.path.join(OSM_OUT, f"{city}_extra_services_buffer{BUFFER_M // 1000}km.gpkg")
        if os.path.exists(svc_path) and "extra_services_downloaded_utc" in rec:
            print(f"extra services: already downloaded ({rec['extra_services_downloaded_utc']})")
        else:
            poly_ll = gpd.GeoSeries([city_poly.buffer(BUFFER_M)], crs=UTM).to_crs("EPSG:4326").iloc[0]
            feats = with_retries("extra services", lambda: ox.features_from_polygon(poly_ll, EXTRA_TAGS))
            clean = feats[["geometry"]].copy()
            for col in ["amenity", "healthcare", "healthcare:speciality", "shop", "name"]:
                if col in feats.columns:
                    clean[col] = feats[col].astype(str)
            clean = clean.reset_index()
            for col in ["element", "id", "element_type", "osmid"]:
                if col in clean.columns:
                    clean[col] = clean[col].astype(str)
            clean.to_file(svc_path, driver="GPKG")
            inside = clean.to_crs(UTM).geometry.representative_point().within(city_poly)
            doc = (clean.get("amenity", "") == "doctors") | (clean.get("healthcare", "") == "doctor")
            bak = clean.get("shop", "") == "bakery"
            rec.update({"extra_services_features": len(clean),
                        "doctors_inside_city": int((doc & inside).sum()), "bakeries_inside_city": int((bak & inside).sum()),
                        "extra_services_downloaded_utc": now_utc(), "extra_services_overpass_url": ox.settings.overpass_url})
            save_meta()
            print(f"extra services: {len(clean):,} features, inside the city {rec['doctors_inside_city']} doctors "
                  f"and {rec['bakeries_inside_city']} bakeries; saved {svc_path}")

        cand_path = os.path.join(SITES_OUT, f"{city}_wikidata_candidates.csv")
        if os.path.exists(cand_path) and "wikidata_downloaded_utc" in rec:
            print(f"Wikidata candidates: already downloaded ({rec['wikidata_downloaded_utc']})")
        else:
            df = wikidata_candidates(city_poly)
            df.to_csv(cand_path, index=False, encoding="utf-8")
            rec.update({"wikidata_entries": len(df), "wikidata_inside_city": int(df["inside_boundary"].sum()) if len(df) else 0,
                        "wikidata_downloaded_utc": now_utc()})
            save_meta()
            print(f"Wikidata candidates: {len(df)} entries, {rec['wikidata_inside_city']} inside the city; saved {cand_path}")

    sied_path = os.path.join(SITES_OUT, "bochum_denkmal_siedlung.geojson")
    rec = meta["cities"].setdefault("bochum", {})
    if os.path.exists(sied_path) and "denkmal_siedlung_downloaded_utc" in rec:
        print(f"\nBochum monument list: already downloaded ({rec['denkmal_siedlung_downloaded_utc']})")
    else:
        r = http_get("Bochum monument list", BOCHUM_SIEDLUNG_URL)
        with open(sied_path, "wb") as f:
            f.write(r.content)
        n = len(gpd.read_file(sied_path))
        rec.update({"denkmal_siedlung_features": n, "denkmal_siedlung_url": BOCHUM_SIEDLUNG_URL,
                    "denkmal_siedlung_downloaded_utc": now_utc()})
        save_meta()
        print(f"\nBochum monument list: {n} features; saved {sied_path}")

    print("\nDone. Send the printed counts back.")


if __name__ == "__main__":
    main()
