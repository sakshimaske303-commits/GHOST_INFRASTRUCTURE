"""
download_network_buffered.py  --  fix for the city-boundary edge effect (review issue A1).

The original networks (download_network.py, download_network_essen.py) stop exactly at the city
boundary, so a street near the boundary cannot reach a service a few hundred metres away in the
neighbouring city (Herne, Gelsenkirchen, Witten, Muelheim, ...). This script downloads the walk
network and the same eight service categories for each city boundary buffered by BUFFER_M.

The analysis units do not change: only street nodes and Zensus cells INSIDE the city boundary are
analysed. The buffer only lets their 15-minute walks continue across the boundary.

Run from the repository root:   python scripts/acquisition/download_network_buffered.py
Needs: data/boundaries/bochum_city.gpkg and essen_city.gpkg (python scripts/acquisition/extract_city_boundaries.py).
Outputs (data/osm_network/):
  <city>_walk_network_buffer2km.graphml.gz      gzip-compressed GraphML (keeps the file under GitHub's limit)
  <city>_essential_services_buffer2km.gpkg
  buffer2km_download_metadata.json               download date, OSMnx version, counts (the OSM snapshot record)
Then run the analyses with the --buffered flag (see README).

The public Overpass server is often at capacity (HTTP 502/504/429). Each request is therefore retried
with increasing waits and, if that fails, sent to a mirror server. Files that already exist are not
downloaded again, so the script can simply be re-run after a failure.
"""
import datetime
import gzip
import json
import os
import shutil
import tempfile
import time

import geopandas as gpd
import osmnx as ox
from shapely.ops import unary_union

BUFFER_M = 2000
UTM = "EPSG:32632"
OUT = os.path.join("data", "osm_network")
TAGS = {  # identical to download_network.py
    "amenity": ["hospital", "clinic", "pharmacy", "school", "kindergarten"],
    "shop": ["supermarket", "convenience"],
    "leisure": ["park"],
}
OVERPASS_URLS = ["https://overpass-api.de/api", "https://overpass.kumi.systems/api"]  # main server, then mirror
WAITS_S = [30, 60, 120, 240]  # waits between retries on each server
CITIES = {"bochum": "data/boundaries/bochum_city.gpkg", "essen": "data/boundaries/essen_city.gpkg"}


def now_utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def with_retries(label, fn):
    """Calls fn(); on failure waits and retries, first on the main Overpass server, then on the mirror."""
    for url in OVERPASS_URLS:
        ox.settings.overpass_url = url
        for attempt, wait in enumerate([0] + WAITS_S):
            if wait:
                print(f"  waiting {wait} s before retrying {label} ...")
                time.sleep(wait)
            try:
                return fn()
            except Exception as e:  # Overpass busy (502/504/429), timeout or connection error
                print(f"  {label}: attempt {attempt + 1} on {url} failed: {type(e).__name__}: {str(e).splitlines()[0][:150]}")
    raise SystemExit(f"{label}: all attempts failed. Wait a while (e.g. 30-60 minutes) and run the script again; "
                     "files already downloaded are kept.")


def main():
    os.makedirs(OUT, exist_ok=True)
    meta_path = os.path.join(OUT, f"buffer{BUFFER_M // 1000}km_download_metadata.json")
    meta = {"buffer_m": BUFFER_M, "osmnx_version": ox.__version__, "tags": TAGS, "cities": {}}
    if os.path.exists(meta_path):  # keep the record of files downloaded in an earlier run
        with open(meta_path, encoding="utf-8") as f:
            meta["cities"] = json.load(f).get("cities", {})

    def save_meta():
        with open(meta_path, "w", encoding="utf-8") as f:
            json.dump(meta, f, indent=2)

    for city, path in CITIES.items():
        print(f"\n=== {city}: boundary buffered by {BUFFER_M} m ===")
        poly = unary_union(list(gpd.read_file(path).to_crs(UTM).geometry)).buffer(BUFFER_M)
        poly_ll = gpd.GeoSeries([poly], crs=UTM).to_crs("EPSG:4326").iloc[0]
        rec = meta["cities"].setdefault(city, {})

        gz_path = os.path.join(OUT, f"{city}_walk_network_buffer{BUFFER_M // 1000}km.graphml.gz")
        if os.path.exists(gz_path) and "network_downloaded_utc" in rec:
            print(f"network already downloaded ({rec['network_downloaded_utc']}): {gz_path}")
        else:
            G = with_retries("walk network", lambda: ox.graph_from_polygon(poly_ll, network_type="walk"))
            print(f"network: {len(G.nodes):,} nodes, {len(G.edges):,} edges")
            with tempfile.TemporaryDirectory() as tmp:
                tmp_file = os.path.join(tmp, "g.graphml")
                ox.save_graphml(G, tmp_file)
                with open(tmp_file, "rb") as src, gzip.open(gz_path, "wb") as dst:
                    shutil.copyfileobj(src, dst)
            rec.update({"nodes": len(G.nodes), "edges": len(G.edges), "network_downloaded_utc": now_utc(),
                        "network_overpass_url": ox.settings.overpass_url})
            save_meta()
            print(f"saved: {gz_path}")

        svc_path = os.path.join(OUT, f"{city}_essential_services_buffer{BUFFER_M // 1000}km.gpkg")
        if os.path.exists(svc_path) and "services_downloaded_utc" in rec:
            print(f"services already downloaded ({rec['services_downloaded_utc']}): {svc_path}")
        else:
            pois = with_retries("services", lambda: ox.features_from_polygon(poly_ll, TAGS))
            pois_clean = pois[["geometry"]].copy()
            for col in ["amenity", "shop", "leisure", "name"]:
                if col in pois.columns:
                    pois_clean[col] = pois[col]
            pois_clean.to_file(svc_path, driver="GPKG")
            n_point = int((pois_clean.geometry.geom_type == "Point").sum())
            rec.update({"service_features": len(pois_clean), "service_points": n_point,
                        "services_downloaded_utc": now_utc(), "services_overpass_url": ox.settings.overpass_url})
            save_meta()
            print(f"services: {len(pois_clean):,} features ({n_point:,} points); saved: {svc_path}")

    print("\nDone. Next: python scripts/analysis/robustness_v2.py --buffered  (then the population and settlement-age scripts)")


if __name__ == "__main__":
    main()
