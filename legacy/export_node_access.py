"""Export street-node access (point services, buffered network) and distance to the nearest historical site
for the dashboard's Explore Trends page. Access is computed exactly as in robustness_v2.py --buffered.
Output: outputs/robustness_buffer2km/bochum_node_access.csv.gz (osmid, access, dist_to_site_m).
Run from the repository root:  python legacy/export_node_access.py
"""
import os as _os, sys as _sys
_sys.path[:0] = [_os.path.join(_os.getcwd(), "scripts", "analysis"), _os.path.join(_os.getcwd(), "scripts", "figures")]  # shared code moved there (run from the repository root)
import geopandas as gpd
import numpy as np
import pandas as pd
from scipy.spatial import cKDTree

from robustness_v2 import CITIES, accessibility, build_network, load_graph, service_xy, xy_of

cfg = CITIES["bochum"]
nodes = gpd.read_file(cfg["nodes"])
xy = xy_of(nodes.to_crs("EPSG:32632"))
gids, gpos, gxy, csr = build_network(load_graph(cfg["graph_buffered"]))
order = np.array([gpos.get(str(k), -1) for k in nodes["osmid"]])
if (order < 0).any():
    order[order < 0] = cKDTree(gxy).query(xy[order < 0])[1]
_, pts_xy, _ = service_xy(gpd.read_file(cfg["services_buffered"]))
access = accessibility(gxy, csr, pts_xy)[order]

sites = pd.concat([gpd.read_file(cfg["mines"]).geometry, gpd.read_file(cfg["colonies"]).geometry])
sites_xy = xy_of(gpd.GeoDataFrame(geometry=sites, crs=4326).to_crs("EPSG:32632"))
dist = cKDTree(sites_xy).query(xy)[0]

out = pd.DataFrame({"osmid": nodes["osmid"], "access": access.astype(int), "dist_to_site_m": dist.round(1)})
out.to_csv("outputs/robustness_buffer2km/bochum_node_access.csv.gz", index=False)
print(f"Saved: outputs/robustness_buffer2km/bochum_node_access.csv.gz  ({len(out):,} nodes, "
      f"{100 * (1 - out['access'].mean()):.1f}% without access, mean distance low/high "
      f"{out.loc[out.access == 0, 'dist_to_site_m'].mean():,.1f} / {out.loc[out.access == 1, 'dist_to_site_m'].mean():,.1f} m)")
