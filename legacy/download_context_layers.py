"""
download_context_layers.py  --  extra control layers for the v2.3 urban-form check.

Downloads from OpenStreetMap, for Bochum and Essen:
  1. city districts (Stadtbezirke, boundary=administrative + admin_level=9) inside each city,
  2. town halls (amenity=townhall) inside each city, used to place one centre per district,
  3. rail, light-rail and tram stops (railway=station / halt / tram_stop) inside each city boundary
     buffered by 2 km, so stops just across the boundary count for streets near it.

Run from the repository root:   python legacy/download_context_layers.py
Needs: data/boundaries/bochum_city.gpkg and essen_city.gpkg (python scripts/acquisition/extract_city_boundaries.py).
Outputs (data/context/):
  <city>_districts.gpkg, <city>_townhalls.gpkg, <city>_rail_tram_stops_buffer2km.gpkg
  context_download_metadata.json      download date, OSMnx version, counts (the OSM snapshot record)

As in download_network_buffered.py, each request is retried with increasing waits and then sent to a
mirror server, and files that already exist are not downloaded again.
"""
import datetime
import json
import os
import time

import geopandas as gpd
import osmnx as ox
from shapely.ops import unary_union

BUFFER_M = 2000
UTM = "EPSG:32632"
OUT = os.path.join("data", "context")
OVERPASS_URLS = ["https://overpass-api.de/api", "https://overpass.kumi.systems/api"]
WAITS_S = [30, 60, 120, 240]
CITIES = {"bochum": "data/boundaries/bochum_city.gpkg", "essen": "data/boundaries/essen_city.gpkg"}
LAYERS = {
    # name: (tags, use the 2 km buffer?, columns to keep)
    "districts": ({"boundary": "administrative", "admin_level": "9"}, False, ["name", "admin_level", "boundary"]),
    "townhalls": ({"amenity": "townhall"}, False, ["name", "amenity", "townhall:type", "addr:street", "addr:city"]),
    "rail_tram_stops": ({"railway": ["station", "halt", "tram_stop"]}, True,
                        ["name", "railway", "station", "train", "light_rail", "tram", "subway", "network"]),
}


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


def main():
    os.makedirs(OUT, exist_ok=True)
    meta_path = os.path.join(OUT, "context_download_metadata.json")
    meta = {"osmnx_version": ox.__version__, "buffer_m_for_stops": BUFFER_M,
            "layers": {k: v[0] for k, v in LAYERS.items()}, "cities": {}}
    if os.path.exists(meta_path):
        with open(meta_path, encoding="utf-8") as f:
            meta["cities"] = json.load(f).get("cities", {})

    for city, path in CITIES.items():
        print(f"\n=== {city} ===")
        city_poly = unary_union(list(gpd.read_file(path).to_crs(UTM).geometry))
        rec = meta["cities"].setdefault(city, {})
        for layer, (tags, buffered, keep) in LAYERS.items():
            suffix = f"_buffer{BUFFER_M // 1000}km" if buffered else ""
            out_path = os.path.join(OUT, f"{city}_{layer}{suffix}.gpkg")
            if os.path.exists(out_path) and f"{layer}_downloaded_utc" in rec:
                print(f"{layer}: already downloaded ({rec[f'{layer}_downloaded_utc']})")
                continue
            poly = city_poly.buffer(BUFFER_M) if buffered else city_poly
            poly_ll = gpd.GeoSeries([poly], crs=UTM).to_crs("EPSG:4326").iloc[0]
            feats = with_retries(layer, lambda: ox.features_from_polygon(poly_ll, tags))
            if layer == "districts":  # keep only polygons of the right level
                feats = feats[feats.geometry.geom_type.isin(["Polygon", "MultiPolygon"])]
                if "admin_level" in feats.columns:
                    feats = feats[feats["admin_level"].astype(str) == "9"]
            clean = feats[["geometry"]].copy()
            for col in keep:
                if col in feats.columns:
                    clean[col] = feats[col].astype(str)
            clean = clean.reset_index()  # OSM element type and id (names differ between OSMnx versions)
            for col in ["element", "id", "element_type", "osmid"]:
                if col in clean.columns:
                    clean[col] = clean[col].astype(str)
            clean.to_file(out_path, driver="GPKG")
            rec.update({f"{layer}_features": len(clean), f"{layer}_downloaded_utc": now_utc(),
                        f"{layer}_overpass_url": ox.settings.overpass_url})
            with open(meta_path, "w", encoding="utf-8") as f:
                json.dump(meta, f, indent=2)
            print(f"{layer}: {len(clean):,} features; saved {out_path}")

    print("\nDone. Send the printed counts back, then the analysis can be run.")


if __name__ == "__main__":
    main()
