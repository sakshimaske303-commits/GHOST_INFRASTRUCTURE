"""
export_cell_access_v23.py  --  one row per populated 100 m cell, for the dashboard and the v2.3 maps.

Run from the repository root:   python scripts/analysis/export_cell_access_v23.py
Output: outputs/v23/cell_access_v23.csv.gz with city, x, y (EPSG:32632), lon, lat, residents, full access (0/1),
needs reached (0-6), one 0/1 column per need, and the straight-line distance to the nearest v2.3 site in metres.
Uses the same access computation as robustness_v23.py.
"""
import os
import sys

sys.argv = [sys.argv[0], "--buffered"]

import geopandas as gpd
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

import robustness_v23 as R

sites = pd.read_csv("data/sites_v23/site_layer_v23.csv")
rows = []
for city in ["bochum", "essen"]:
    cfg = R.CITIES[city]
    cxy, pop = R.load_cells(cfg["boundary"])
    _, _, gxy, csr = R.build_network(R.load_graph(R.network_paths(cfg)[0]))
    nearest = cKDTree(gxy).query(cxy)[1]
    svc, sxy = R.load_services(cfg, city)
    reach = {k: R.accessibility(gxy, csr, sxy[rule(svc).values])[nearest].astype(int) for k, rule in R.NEEDS.items()}
    M = np.vstack(list(reach.values()))
    d = sites[sites.city == city]
    pts = R.xy_of(gpd.GeoDataFrame(geometry=gpd.points_from_xy(d.lon, d.lat), crs=4326).to_crs(R.UTM))
    ll = gpd.GeoSeries(gpd.points_from_xy(cxy[:, 0], cxy[:, 1]), crs=R.UTM).to_crs(4326)
    df = pd.DataFrame({"city": city, "x": cxy[:, 0].round(1), "y": cxy[:, 1].round(1), "lon": ll.x.round(6), "lat": ll.y.round(6),
                       "residents": pop.astype(int), "full_access": M.min(axis=0), "needs_reached": M.sum(axis=0),
                       **reach, "dist_to_site_m": cKDTree(pts).query(cxy)[0].round(0)})
    rows.append(df)
    print(city, len(df), "cells,", f"{100 * df.residents[df.full_access == 0].sum() / df.residents.sum():.2f}% without full access")

os.makedirs(os.path.join("outputs", "v23"), exist_ok=True)
pd.concat(rows).to_csv(os.path.join("outputs", "v23", "cell_access_v23.csv.gz"), index=False)
print("Saved: outputs/v23/cell_access_v23.csv.gz")
