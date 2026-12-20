"""
exploratory_v23_review_checks.py  --  extra checks that were NOT part of the fixed v2.3 plan (Development Log, Entry 24).

They answer questions raised in an independent review of v2.3. All are exploratory and are reported as such.

1. Mapped services inside each city boundary, per 10,000 residents. Are doctors mapped much less in Essen?
2. Full access without doctors (five needs). Does the Essen gap remain when doctors are left out?
3. Other zone sizes (500, 1,000 and 1,250 m instead of 750 m).
4. Rule-only collieries. Leaves out the collieries that were added by reading the article.
5. How the real sites differ from random populated cells. Distance to the nearest populated cell and
   residents within 500 m.
6. The extra model of Entry 23 with two more terms, north-south position (km north of the centre) and
   areas built up mostly after 1975 (GHSL).

Every random test uses the same two nulls as robustness_v23.py (1,000 draws each, seed 42 with a new generator
for each check), and the same two-sided rule.

Run from the repository root:   python scripts/analysis/exploratory_v23_review_checks.py
Output: outputs/v23/exploratory_review_checks.json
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
from shapely import contains_xy
from shapely.ops import unary_union

import robustness_v23 as R

SEED = 42


def to_xy(d):
    return R.xy_of(gpd.GeoDataFrame(geometry=gpd.points_from_xy(d.lon, d.lat), crs=4326).to_crs(R.UTM))


def near_of(pts, cxy, radius):
    return cKDTree(pts).query(cxy)[0] <= radius


def masks(draws, ctree, n, radius):
    m = np.zeros((len(draws), n), dtype=bool)
    for i, pts in enumerate(draws):
        idx = ctree.query_ball_point(pts, radius)
        m[i, np.unique(np.concatenate([np.asarray(j, dtype=int) for j in idx]))] = True
    return m


def random_test(pts, cxy, pop, y, poly, ctree, radius=R.NEAR_M):
    rng = np.random.default_rng(SEED)
    obs = float(R.risk_diff(near_of(pts, cxy, radius), y, pop)[0])
    iid = R.risk_diff(masks(R.iid_draws(cxy, len(pts), R.N_NULL, rng), ctree, len(cxy), radius), y, pop)
    clu = R.risk_diff(masks(R.cluster_draws(pts, poly, cxy, R.N_NULL, rng)[0], ctree, len(cxy), radius), y, pop)
    a, b = R.two_sided(obs, iid), R.two_sided(obs, clu)
    near = near_of(pts, cxy, radius)
    return {"n_sites": int(len(pts)),
            "pct_without_near": round(100 * float(pop[near & (y == 1)].sum() / pop[near].sum()), 2),
            "pct_without_elsewhere": round(100 * float(pop[~near & (y == 1)].sum() / pop[~near].sum()), 2),
            "difference_pp": round(obs, 2),
            "reach_iid_pct": round(100 * min(a["share_null_le_observed"], a["share_null_ge_observed"]), 1),
            "reach_cluster_pct": round(100 * min(b["share_null_le_observed"], b["share_null_ge_observed"]), 1),
            "null_iid_2_5_97_5": [a["null_2_5"], a["null_97_5"]], "null_cluster_2_5_97_5": [b["null_2_5"], b["null_97_5"]],
            "unusual_in_both": bool(a["unusual"] and b["unusual"])}


def main():
    sites = pd.read_csv("data/sites_v23/site_layer_v23.csv")
    tiles = {k: R.read_tile(*v) for k, v in R.GHSL.items()}
    out = {}
    for city in ["bochum", "essen"]:
        cfg = R.CITIES[city]
        poly = unary_union(list(gpd.read_file(cfg["boundary"]).to_crs(R.UTM).geometry))
        cxy, pop = R.load_cells(cfg["boundary"])
        ctree = cKDTree(cxy)
        _, _, gxy, csr = R.build_network(R.load_graph(R.network_paths(cfg)[0]))
        nearest = cKDTree(gxy).query(cxy)[1]
        svc, sxy = R.load_services(cfg, city)
        reach = {k: R.accessibility(gxy, csr, sxy[rule(svc).values])[nearest] for k, rule in R.NEEDS.items()}
        full6 = np.vstack(list(reach.values())).min(axis=0)
        full5 = np.vstack([v for k, v in reach.items() if k != "doctor"]).min(axis=0)
        y6, y5 = (1 - full6).astype(float), (1 - full5).astype(float)
        d = sites[sites.city == city]
        pts = to_xy(d)
        res = {}

        # 1. mapped services inside the city boundary, per 10,000 residents
        inside = contains_xy(poly, sxy[:, 0], sxy[:, 1])
        res["services_inside_city"] = {k: int((rule(svc).values & inside).sum()) for k, rule in R.NEEDS.items()}
        res["services_per_10000_residents"] = {k: round(v / pop.sum() * 1e4, 2) for k, v in res["services_inside_city"].items()}
        res["residents"] = int(pop.sum())
        print(city, "services per 10,000:", res["services_per_10000_residents"])

        # 2. five needs, doctors left out
        res["six_needs_750m"] = random_test(pts, cxy, pop, y6, poly, ctree)
        res["five_needs_no_doctor_750m"] = random_test(pts, cxy, pop, y5, poly, ctree)
        res["pct_without_five_needs_overall"] = round(100 * float(pop[full5 == 0].sum() / pop.sum()), 2)
        print(city, "six:", res["six_needs_750m"]["difference_pp"], "five:", res["five_needs_no_doctor_750m"])

        # 3. other zone sizes, six needs
        res["zone_sizes"] = {}
        for r in [500, 1000, 1250]:
            res["zone_sizes"][f"{r}m"] = random_test(pts, cxy, pop, y6, poly, ctree, radius=r)
            print(city, r, res["zone_sizes"][f"{r}m"]["difference_pp"], res["zone_sizes"][f"{r}m"]["reach_iid_pct"],
                  res["zone_sizes"][f"{r}m"]["reach_cluster_pct"])

        # 4. rule-only sites: collieries met the rule directly, colonies unchanged
        keep = (d.layer == "colony") | d.reason.str.startswith("Rule met")
        res["rule_only_sites_750m"] = random_test(to_xy(d[keep]), cxy, pop, y6, poly, ctree)
        res["rule_only_sites_750m"]["n_collieries_left_out"] = int((~keep).sum())
        print(city, "rule-only:", res["rule_only_sites_750m"]["difference_pp"])

        # 5. real sites against random populated cells
        dist_cell = ctree.query(pts)[0]
        resid500 = lambda p: np.array([pop[i].sum() for i in ctree.query_ball_point(p, R.RESIDENT_RADIUS_M)])
        res["site_vs_cells"] = {
            "pct_sites_more_than_100m_from_a_populated_cell": round(100 * float((dist_cell > 100).mean()), 1),
            "median_residents_within_500m_of_sites": int(np.median(resid500(pts))),
            "median_residents_within_500m_of_populated_cells": int(np.median(resid500(cxy)))}
        print(city, res["site_vs_cells"])

        # 6. extra model of Entry 23 with north-south position and settlement age
        c = R.project_lonlat([cfg["center_lonlat"][0]], [cfg["center_lonlat"][1]])[0]
        cm = gpd.GeoDataFrame(geometry=gpd.points_from_xy(cxy[:, 0], cxy[:, 1]), crs=R.UTM).to_crs(R.MOLLWEIDE)
        b75 = R.sample(tiles["1975"], cm.geometry.x.values, cm.geometry.y.values)
        b20 = R.sample(tiles["2020"], cm.geometry.x.values, cm.geometry.y.values)
        ok = np.isfinite(b75) & np.isfinite(b20) & (b20 > 0)
        df = pd.DataFrame(dict(nofull=y6, near=near_of(pts, cxy, R.NEAR_M).astype(int),
                               center=np.hypot(cxy[:, 0] - c[0], cxy[:, 1] - c[1]) / 1000,
                               north=(cxy[:, 1] - c[1]) / 1000, logres=np.log1p(resid500(cxy)),
                               post1975=(b75 < R.POST_RATIO * b20).astype(int)))[ok]
        w = pop[ok]
        models = {"near + centre + density (Entry 23)": "nofull ~ near + center + logres",
                  "+ north-south position": "nofull ~ near + center + logres + north",
                  "+ north-south position + built up after 1975": "nofull ~ near + center + logres + north + post1975"}
        res["odds_ratio_near"] = {}
        for name, f in models.items():
            m = smf.glm(f, data=df, family=sm.families.Binomial(), freq_weights=w).fit()
            res["odds_ratio_near"][name] = round(float(np.exp(m.params["near"])), 3)
        res["km_north_of_centre_near_vs_elsewhere"] = [round(float(np.average(df.north[df.near == 1], weights=w[df.near == 1])), 2),
                                                       round(float(np.average(df.north[df.near == 0], weights=w[df.near == 0])), 2)]
        print(city, res["odds_ratio_near"], res["km_north_of_centre_near_vs_elsewhere"])
        out[city] = res

    os.makedirs(os.path.join("outputs", "v23"), exist_ok=True)
    with open(os.path.join("outputs", "v23", "exploratory_review_checks.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print("Saved: outputs/v23/exploratory_review_checks.json")


if __name__ == "__main__":
    main()
