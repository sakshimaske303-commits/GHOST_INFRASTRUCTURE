"""
robustness_v2_residents_breakdown.py  --  where do residents without 15-minute access live? (v2.1)

Descriptive breakdown that supports the interpretation of analysis E (settlement age) and of the
city-boundary check. No new test and no null model: the units, access definition and settlement-age
classification are exactly those of robustness_v2_population.py and robustness_v2_settlement_age.py.

For each city and service definition it reports:
- residents without access, and the share of them living in pre-1975 vs post-1975 cells
  (a higher RATE in post-1975 cells does not mean that MOST affected residents live there);
- the share of residents without access living within 1,125 m (one 15-minute walk) of the city boundary;
- the pre- vs post-1975 rates for interior cells only (more than 1,125 m from the boundary).

Run from the repository root:   python scripts/analysis/robustness_v2_residents_breakdown.py --buffered
(without --buffered it uses the boundary-clipped network, like the other scripts)
Output: <OUT_DIR>/residents_breakdown_results.json
"""
import json
import os

import geopandas as gpd
import numpy as np
from scipy.spatial import cKDTree

from robustness_v2 import (CITIES, NETWORK, OUT_DIR, UTM, accessibility, build_network, load_graph,
                           network_paths, service_xy)
from robustness_v2_population import load_cells
from robustness_v2_settlement_age import GHSL, MOLLWEIDE, POST_RATIO, read_tile, sample

WALK_M = 1125  # one 15-minute walk, as in the accessibility definition


def share(num, den):
    return round(float(num / den * 100), 2) if den else None


def run_city(name, cfg, tiles):
    cxy, pop = load_cells(cfg["boundary"])
    graph_path, services_path = network_paths(cfg)
    _, _, gxy, csr = build_network(load_graph(graph_path))
    _, pts_xy, all_xy = service_xy(gpd.read_file(services_path))
    nearest = cKDTree(gxy).query(cxy)[1]
    acc = {"points_only": accessibility(gxy, csr, pts_xy)[nearest],
           "all_services": accessibility(gxy, csr, all_xy)[nearest]}

    cells_m = gpd.GeoDataFrame(geometry=gpd.points_from_xy(cxy[:, 0], cxy[:, 1]), crs=UTM).to_crs(MOLLWEIDE)
    mx, my = cells_m.geometry.x.values, cells_m.geometry.y.values
    b1975, b2020 = sample(tiles["1975"], mx, my), sample(tiles["2020"], mx, my)
    ok = np.isfinite(b1975) & np.isfinite(b2020) & (b2020 > 0)
    post = b1975 < POST_RATIO * b2020

    boundary = gpd.read_file(cfg["boundary"]).to_crs(UTM).geometry.iloc[0].boundary
    dist_b = gpd.GeoSeries(gpd.points_from_xy(cxy[:, 0], cxy[:, 1]), crs=UTM).distance(boundary).values
    near_b = dist_b <= WALK_M

    out = {"network": NETWORK, "residents": int(pop.sum()),
           "pct_all_residents_within_1125m_of_boundary": share(pop[near_b].sum(), pop.sum())}
    for key, a in acc.items():
        no = a == 0
        interior = ok & ~near_b
        out[key] = {
            "residents_without_access": int(pop[no].sum()),
            "pct_of_them_in_pre1975_cells": share(pop[no & ok & ~post].sum(), pop[no & ok].sum()),
            "pct_of_them_in_post1975_cells": share(pop[no & ok & post].sum(), pop[no & ok].sum()),
            "pct_of_them_within_1125m_of_boundary": share(pop[no & near_b].sum(), pop[no].sum()),
            "interior_pct_without_access_pre1975": share(pop[interior & ~post & no].sum(), pop[interior & ~post].sum()),
            "interior_pct_without_access_post1975": share(pop[interior & post & no].sum(), pop[interior & post].sum()),
        }
        r = out[key]
        print(f"  {name} {key}: {r['residents_without_access']:,} without access; "
              f"{r['pct_of_them_in_pre1975_cells']}% in pre-1975 cells; "
              f"{r['pct_of_them_within_1125m_of_boundary']}% within 1,125 m of the boundary; "
              f"interior rates pre/post {r['interior_pct_without_access_pre1975']}% / {r['interior_pct_without_access_post1975']}%")
    return out


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    tiles = {y: read_tile(*GHSL[y]) for y in GHSL}
    results = {name: run_city(name, cfg, tiles) for name, cfg in CITIES.items()}
    path = os.path.join(OUT_DIR, "residents_breakdown_results.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(f"Saved: {path}")


if __name__ == "__main__":
    main()
