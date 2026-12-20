"""
exploratory_v23_adjusted_near.py  --  an extra check that was NOT part of the fixed v2.3 plan (Development Log, Entry 23).

Question: does the gap in full access between residents within 750 m of a site and all other residents stay
once distance to the city centre and local density are in the model?
Also reported, as a description: the share of residents lacking each of the six needs, near the sites and elsewhere.
Model: population-weighted logistic regression, outcome = no full access, terms = within 750 m of a site (0/1),
distance to the centre (km) and log of residents within 500 m. Reported as odds ratios only. No p-values,
because with residents as frequency weights the standard errors treat every resident as independent.

Run from the repository root:   python scripts/analysis/exploratory_v23_adjusted_near.py
Output: outputs/v23/exploratory_adjusted_near.json
"""
import json
import os
import sys

sys.argv = [sys.argv[0], "--buffered"]

import geopandas as gpd
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.spatial import cKDTree

import robustness_v23 as R

sites = pd.read_csv("data/sites_v23/site_layer_v23.csv")
out = {}
for city in ["bochum", "essen"]:
    cfg = R.CITIES[city]
    cxy, pop = R.load_cells(cfg["boundary"])
    _, _, gxy, csr = R.build_network(R.load_graph(R.network_paths(cfg)[0]))
    nearest = cKDTree(gxy).query(cxy)[1]
    svc, sxy = R.load_services(cfg, city)
    reach = {k: R.accessibility(gxy, csr, sxy[rule(svc).values])[nearest] for k, rule in R.NEEDS.items()}
    full = np.vstack(list(reach.values())).min(axis=0)
    c = R.project_lonlat([cfg["center_lonlat"][0]], [cfg["center_lonlat"][1]])[0]
    center = np.hypot(cxy[:, 0] - c[0], cxy[:, 1] - c[1]) / 1000
    tree = cKDTree(cxy)
    residents = np.array([pop[i].sum() for i in tree.query_ball_point(cxy, R.RESIDENT_RADIUS_M)])
    out[city] = {}
    for layer in ["combined", "collieries", "colonies"]:
        d = sites[sites.city == city]
        if layer != "combined":
            d = d[d.layer == {"collieries": "colliery", "colonies": "colony"}[layer]]
        pts = R.xy_of(gpd.GeoDataFrame(geometry=gpd.points_from_xy(d.lon, d.lat), crs=4326).to_crs(R.UTM))
        near = (cKDTree(pts).query(cxy)[0] <= R.NEAR_M).astype(int)
        w = lambda m, v: float(np.average(v[m], weights=pop[m]))
        df = pd.DataFrame(dict(nofull=1 - full, near=near, center=center, logres=np.log1p(residents)))
        res = {"km_to_centre_near": round(w(near == 1, center), 2), "km_to_centre_elsewhere": round(w(near == 0, center), 2),
               "residents_within_500m_near": round(w(near == 1, residents)), "residents_within_500m_elsewhere": round(w(near == 0, residents))}
        for name, f in [("odds_ratio_near_unadjusted", "nofull ~ near"), ("odds_ratio_near_adjusted", "nofull ~ near + center + logres")]:
            m = smf.glm(f, data=df, family=sm.families.Binomial(), freq_weights=pop).fit()
            res[name] = round(float(np.exp(m.params["near"])), 3)
        res["pct_lacking_each_need_near_vs_elsewhere"] = {
            k: [round(100 * float(pop[(near == 1) & (v == 0)].sum() / pop[near == 1].sum()), 2),
                round(100 * float(pop[(near == 0) & (v == 0)].sum() / pop[near == 0].sum()), 2)] for k, v in reach.items()}
        out[city][layer] = res
        print(city, layer, res)

os.makedirs(os.path.join("outputs", "v23"), exist_ok=True)
with open(os.path.join("outputs", "v23", "exploratory_adjusted_near.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print("Saved: outputs/v23/exploratory_adjusted_near.json")
