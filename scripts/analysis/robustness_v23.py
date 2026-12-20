"""
robustness_v23.py  --  the fixed v2.3 plan (GI_Development_Log.md, Entry 21).

Unit: residents (Zensus 2022 100 m cells with residents, centre inside the city boundary). A cell takes the
access of the street node nearest to its centre, on the walk network buffered 2 km beyond the boundary.

Outcome. Full access = all six everyday needs within 1,125 m on the network: food shop (supermarket,
convenience, bakery), doctor (amenity=doctors or healthcare=doctor), pharmacy, school, kindergarten, park.
Polygons count at their centroid. Also reported: number of the six reached, and the old any-one outcome.

Statistic. Share of residents without full access within 750 m (straight line) of a site minus the share
among all other residents (risk difference, percentage points). Second statistic: population-weighted
Cohen's d of the distance to the nearest site, as in v2.2.

Nulls. (1) 1,000 random sets of populated cells (as in v2.2, seed 42). (2) 1,000 cluster-keeping draws:
sites within 1 km of each other (chained) form a cluster, and each cluster is turned at random and moved as a
whole to a random populated cell, staying inside the boundary (Entry 22; the whole-pattern null planned in
Entry 21 could not be drawn, only 73 of 1,000 draws fit Bochum in 20 million tries). Two-sided: the real
value counts as unusual if it lies below the 2.5% or above the 97.5% point of a null.
Decision rule: H1 is supported for a city only if the real risk difference is unusual in both nulls.
Reported for the combined layer (headline), collieries alone and colonies alone.

Power. Planted outcomes in which the true difference between residents within 750 m of the real sites and
all others is exactly 2, 5, 10 or 15 points (outcomes near the sites flipped at random, far outcomes kept).
200 planted outcomes per size, 500 draws per null, same rule, own seed (43). Power = share detected.

Settlement age (H2) and the urban-form model of v2.2 are run again with full access as the outcome.

Run from the repository root:   python scripts/analysis/robustness_v23.py
Input site layer: data/sites_v23/site_layer_v23.csv (city, layer, name, lat, lon), built by
build_site_layer_v23.py. For a code test only:  python scripts/analysis/robustness_v23.py --sites <other csv> --out <folder>
Outputs: outputs/v23/results_v23.json and outputs/v23/null_draws_v23.npz
"""
import argparse
import json
import os
import sys
import time

sys.argv = [sys.argv[0], "--buffered"] + sys.argv[1:]  # the v2 helpers read the network mode from argv

import geopandas as gpd
import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy.spatial import cKDTree
import shapely
from shapely import contains_xy
from shapely.ops import unary_union

from robustness_v2 import CITIES, MAX_DIST_M, SEED, UTM, accessibility, build_network, load_graph, network_paths, project_lonlat, xy_of
from robustness_v2_population import RESIDENT_RADIUS_M, load_cells, weighted_d
from robustness_v2_settlement_age import GHSL, MOLLWEIDE, POST_RATIO, read_tile, sample

N_NULL = 1000
N_NULL_POWER = 500
N_PLANT = 200
PLANT_SIZES = [0.02, 0.05, 0.10, 0.15]
NEAR_M = 750
CLUSTER_M = 1000  # Entry 22: replaces the whole-pattern null of Entry 21, which could not be drawn
NEEDS = {
    "food": lambda s: s["shop"].isin(["supermarket", "convenience", "bakery"]),
    "doctor": lambda s: (s["amenity"] == "doctors") | (s["healthcare"] == "doctor"),
    "pharmacy": lambda s: s["amenity"] == "pharmacy",
    "school": lambda s: s["amenity"] == "school",
    "kindergarten": lambda s: s["amenity"] == "kindergarten",
    "park": lambda s: s["leisure"] == "park",
}
ANY_ONE = lambda s: s["amenity"].isin(["hospital", "clinic", "pharmacy", "school", "kindergarten"]) | \
    s["shop"].isin(["supermarket", "convenience"]) | (s["leisure"] == "park")  # the v2.2 outcome


def load_services(cfg, city):
    base = gpd.read_file(network_paths(cfg)[1])
    extra = gpd.read_file(f"data/osm_network/{city}_extra_services_buffer2km.gpkg")
    s = pd.concat([base, extra], ignore_index=True)
    for col in ["amenity", "shop", "leisure", "healthcare"]:
        s[col] = s[col].astype(str) if col in s.columns else ""
    s = gpd.GeoDataFrame(s, geometry="geometry", crs=base.crs).to_crs(UTM)
    return s, xy_of(gpd.GeoDataFrame(geometry=s.geometry.centroid, crs=UTM))


def risk_diff(near, nofull, w):
    """near: (cells,) or (draws, cells) bool. Returns percentage points."""
    near = np.atleast_2d(near).astype(float)
    wy = w * nofull
    nw, ny = near @ w, near @ wy
    fw, fy = w.sum() - nw, wy.sum() - ny
    with np.errstate(invalid="ignore", divide="ignore"):
        return 100 * (ny / nw - fy / fw)


def two_sided(obs, null):
    null = null[np.isfinite(null)]
    lo, hi = float((null <= obs).mean()), float((null >= obs).mean())
    return {"share_null_le_observed": round(lo, 3), "share_null_ge_observed": round(hi, 3),
            "null_2_5": round(float(np.percentile(null, 2.5)), 3), "null_97_5": round(float(np.percentile(null, 97.5)), 3),
            "null_mean": round(float(null.mean()), 3), "unusual": bool(lo < 0.025 or hi < 0.025), "n_draws": int(len(null))}


def iid_draws(cxy, n_sites, n, rng):
    return [cxy[rng.choice(len(cxy), n_sites, replace=False)] for _ in range(n)]


def cluster_draws(sites, poly, cxy, n, rng, max_tries_per_cluster=100_000):
    """Cluster-keeping null (Development Log, Entry 22). Sites closer than CLUSTER_M to each other, chained, form
    one cluster. In each draw every cluster is turned by a random angle around its own centre and its centre is
    moved to a randomly chosen populated cell. A cluster's move is kept only if all its sites stay inside the city
    boundary, otherwise that cluster is drawn again. The shape of each cluster is kept, the clusters move independently."""
    from scipy.sparse.csgraph import connected_components
    from scipy.spatial.distance import cdist
    _, lab = connected_components(cdist(sites, sites) < CLUSTER_M, directed=False)
    groups = [sites[lab == k] - sites[lab == k].mean(axis=0) for k in np.unique(lab)]
    out, tries = [], 0
    for _ in range(n):
        pts = []
        for rel in groups:
            for t in range(max_tries_per_cluster):
                tries += 1
                a = rng.uniform(0, 2 * np.pi)
                cand = rel @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]]) + cxy[rng.integers(len(cxy))]
                if contains_xy(poly, cand[:, 0], cand[:, 1]).all():
                    pts.append(cand)
                    break
            else:
                raise RuntimeError("cluster null: a cluster could not be placed inside the boundary")
        out.append(np.vstack(pts))
    return out, tries, int(len(groups))


def near_masks(draws, tree_cells, n_cells):
    m = np.zeros((len(draws), n_cells), dtype=bool)
    for i, pts in enumerate(draws):
        idx = tree_cells.query_ball_point(pts, NEAR_M)
        m[i, np.unique(np.concatenate([np.asarray(j, dtype=int) for j in idx]))] = True
    return m


def test_layer(sites, cxy, pop, nofull, poly, rng, ctree):
    dist = cKDTree(sites).query(cxy)[0]
    near = dist <= NEAR_M
    obs_rd = float(risk_diff(near, nofull, pop)[0])
    obs_d = weighted_d(dist, 1 - nofull, pop)[0]
    draws_iid = iid_draws(cxy, len(sites), N_NULL, rng)
    shapely.prepare(poly)
    draws_cfg, tries, n_clusters = cluster_draws(sites, poly, cxy, N_NULL, rng)
    res = {"n_sites": int(len(sites)), "residents_within_750m": int(pop[near].sum()),
           "pct_residents_within_750m": round(float(pop[near].sum() / pop.sum() * 100), 2),
           "pct_without_full_near": round(float(pop[near & (nofull == 1)].sum() / pop[near].sum() * 100), 2) if near.any() else None,
           "pct_without_full_elsewhere": round(float(pop[~near & (nofull == 1)].sum() / pop[~near].sum() * 100), 2) if (~near).any() else None,
           "risk_difference_pp": round(obs_rd, 3), "weighted_d": round(obs_d, 3),
           "n_clusters_1km": n_clusters, "cluster_null_placements_tried": int(tries)}
    nulls = {}
    for name, draws in (("iid", draws_iid), ("cluster", draws_cfg)):
        rd = risk_diff(near_masks(draws, ctree, len(cxy)), nofull, pop)
        d = np.array([weighted_d(cKDTree(p).query(cxy)[0], 1 - nofull, pop)[0] for p in draws])
        res[f"rd_{name}"] = two_sided(obs_rd, rd)
        res[f"d_{name}"] = two_sided(obs_d, d)
        nulls[name] = {"rd": rd, "d": d}
    res["H1_supported"] = bool(res["rd_iid"]["unusual"] and res["rd_cluster"]["unusual"])
    return res, nulls


def power(sites, cxy, pop, nofull, poly, rng, ctree):
    """Planted outcomes in which the true difference between residents within 750 m of the real sites and all
    other residents is exactly each planted size. Residents far from the sites keep their real outcome. Near the
    sites, outcomes are flipped at random (either way) until the expected near rate equals the far rate plus the
    planted size. (Entry 23: the first version added the size on top of the real difference.)"""
    near = cKDTree(sites).query(cxy)[0] <= NEAR_M
    m_iid = near_masks(iid_draws(cxy, len(sites), N_NULL_POWER, rng), ctree, len(cxy))
    m_cfg = near_masks(cluster_draws(sites, poly, cxy, N_NULL_POWER, rng)[0], ctree, len(cxy))
    w_near = pop[near].sum()
    r_near = pop[near & (nofull == 1)].sum() / w_near
    r_far = pop[~near & (nofull == 1)].sum() / pop[~near].sum()
    out = {"real_rate_near_pct": round(100 * r_near, 2), "real_rate_far_pct": round(100 * r_far, 2)}
    for size in PLANT_SIZES:
        target = r_far + size
        if target >= r_near:
            pool, p, new = near & (nofull == 0), (target - r_near) / (1 - r_near), 1
        else:
            pool, p, new = near & (nofull == 1), (r_near - target) / r_near, 0
        hits, diffs = 0, []
        for _ in range(N_PLANT):
            y = nofull.copy()
            y[pool & (rng.random(len(y)) < p)] = new
            obs = float(risk_diff(near, y, pop)[0])
            diffs.append(obs)
            a, b = two_sided(obs, risk_diff(m_iid, y, pop)), two_sided(obs, risk_diff(m_cfg, y, pop))
            hits += a["unusual"] and b["unusual"]
        out[f"{int(size * 100)}pp"] = {"power": round(hits / N_PLANT, 3), "flip_probability": round(float(p), 4),
                                       "mean_planted_difference_pp": round(float(np.mean(diffs)), 3)}
    ok = [k for k in [f"{int(s * 100)}pp" for s in PLANT_SIZES] if out[k]["power"] >= 0.8]
    out["minimum_detectable_pp_at_80pct"] = ok[0] if ok else "above 15pp"
    return out


def run_city(city, cfg, sites_df, tiles):
    t0 = time.time()
    rng = np.random.default_rng(SEED)
    print(f"\n==================== {city.upper()} (v2.3) ====================")
    poly = unary_union(list(gpd.read_file(cfg["boundary"]).to_crs(UTM).geometry))
    cxy, pop = load_cells(cfg["boundary"])
    ctree = cKDTree(cxy)
    _, _, gxy, csr = build_network(load_graph(network_paths(cfg)[0]))
    nearest = cKDTree(gxy).query(cxy)[1]
    svc, sxy = load_services(cfg, city)
    reach = {}
    for need, rule in NEEDS.items():
        m = rule(svc).values
        reach[need] = accessibility(gxy, csr, sxy[m])[nearest]
    anyone = accessibility(gxy, csr, sxy[ANY_ONE(svc).values])[nearest]
    R = np.vstack([reach[k] for k in NEEDS])
    full = R.min(axis=0)
    ncat = R.sum(axis=0)
    nofull = (1 - full).astype(float)
    W = pop.sum()
    out = {"n_cells": int(len(cxy)), "n_residents": int(W),
           "service_counts_in_buffer": {k: int(r(svc).sum()) for k, r in NEEDS.items()},
           "pct_residents_reaching": {k: round(float(pop[v == 1].sum() / W * 100), 2) for k, v in reach.items()},
           "pct_residents_full_access": round(float(pop[full == 1].sum() / W * 100), 2),
           "pct_residents_without_full_access": round(float(pop[full == 0].sum() / W * 100), 2),
           "mean_needs_reached_popweighted": round(float(np.average(ncat, weights=pop)), 3),
           "pct_residents_by_needs_reached": {int(k): round(float(pop[ncat == k].sum() / W * 100), 2) for k in range(7)},
           "pct_residents_without_anyone_access": round(float(pop[anyone == 0].sum() / W * 100), 2)}

    layers = {"combined": sites_df, "collieries": sites_df[sites_df.layer == "colliery"],
              "colonies": sites_df[sites_df.layer == "colony"]}
    xy = {k: xy_of(gpd.GeoDataFrame(geometry=gpd.points_from_xy(v.lon, v.lat), crs="EPSG:4326").to_crs(UTM)) for k, v in layers.items()}
    nulls = {}
    for name, sxy_l in xy.items():
        if len(sxy_l) < 2:
            out[f"test_{name}"] = {"n_sites": int(len(sxy_l)), "note": "fewer than 2 sites, not tested"}
            continue
        out[f"test_{name}"], nulls[name] = test_layer(sxy_l, cxy, pop, nofull, poly, rng, ctree)
        r = out[f"test_{name}"]
        print(f"  {name}: tested ({r['n_sites']} sites)")
    out["power_combined"] = power(xy["combined"], cxy, pop, nofull, poly, np.random.default_rng(SEED + 1), ctree)
    print(f"  power: done")

    # settlement age (H2) and urban-form model with the new outcome
    cm = gpd.GeoDataFrame(geometry=gpd.points_from_xy(cxy[:, 0], cxy[:, 1]), crs=UTM).to_crs(MOLLWEIDE)
    b75, b20 = sample(tiles["1975"], cm.geometry.x.values, cm.geometry.y.values), sample(tiles["2020"], cm.geometry.x.values, cm.geometry.y.values)
    ok = np.isfinite(b75) & np.isfinite(b20) & (b20 > 0)
    post = (b75 < POST_RATIO * b20).astype(int)
    hist = cKDTree(xy["combined"]).query(cxy)[0]
    c = project_lonlat([cfg["center_lonlat"][0]], [cfg["center_lonlat"][1]])[0]
    center = np.hypot(cxy[:, 0] - c[0], cxy[:, 1] - c[1])
    logres = np.log1p(np.array([pop[i].sum() for i in ctree.query_ball_point(cxy, RESIDENT_RADIUS_M)]))
    w = pop[ok]
    sa = {}
    for lab, m in (("pre1975", post[ok] == 0), ("post1975", post[ok] == 1)):
        sa[f"pct_without_full_{lab}"] = round(float(w[m & (full[ok] == 0)].sum() / w[m].sum() * 100), 2)
        sa[f"residents_{lab}"] = int(w[m].sum())
    sa["rate_ratio_post_vs_pre"] = round(sa["pct_without_full_post1975"] / sa["pct_without_full_pre1975"], 2)
    sa["pct_of_residents_without_full_in_pre1975_cells"] = round(float(w[(post[ok] == 0) & (full[ok] == 0)].sum() / w[full[ok] == 0].sum() * 100), 2)
    df = pd.DataFrame({"access": full[ok], "hist": hist[ok], "center": center[ok], "logres": logres[ok], "post1975": post[ok]})
    fit = smf.glm("access ~ hist + center + logres + post1975", data=df, family=sm.families.Binomial(), freq_weights=w).fit()
    sa["odds_ratio_post1975_adjusted"] = round(float(np.exp(fit.params["post1975"])), 3)
    out["settlement_age"] = sa
    # urban-form model (v2.2 population formula) with the iid null on the site coefficient
    dfa = pd.DataFrame({"access": full, "hist": hist, "center": center, "logres": logres})
    coef = float(smf.glm("access ~ hist + center + logres", data=dfa, family=sm.families.Binomial(), freq_weights=pop).fit().params["hist"])
    nc = []
    for pts in iid_draws(cxy, len(xy["combined"]), N_NULL, rng):
        h = cKDTree(pts).query(cxy)[0]
        nc.append(float(smf.glm("access ~ hist + center + logres", data=dfa.assign(hist=h), family=sm.families.Binomial(), freq_weights=pop).fit().params["hist"]))
    out["urban_form_model"] = {"coef_hist": coef, **two_sided(coef, np.array(nc))}
    out["runtime_s"] = round(time.time() - t0, 1)
    return out, nulls


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--buffered", action="store_true")
    ap.add_argument("--sites", default="data/sites_v23/site_layer_v23.csv")
    ap.add_argument("--out", default=os.path.join("outputs", "v23"))
    ap.add_argument("--cities", default="bochum,essen")
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    sites = pd.read_csv(args.sites)
    tiles = {k: read_tile(*v) for k, v in GHSL.items()}
    results, arrays = {"settings": {"near_m": NEAR_M, "max_walk_m": MAX_DIST_M, "seed": SEED, "n_null": N_NULL,
                                    "n_null_power": N_NULL_POWER, "n_plant": N_PLANT, "plant_sizes_pp": [int(s * 100) for s in PLANT_SIZES],
                                    "site_file": args.sites}}, {}
    for city in args.cities.split(","):
        results[city], nulls = run_city(city, CITIES[city], sites[sites.city == city], tiles)
        for lay, d in nulls.items():
            for nm, v in d.items():
                for stat, arr in v.items():
                    arrays[f"{city}_{lay}_{nm}_{stat}"] = arr
        with open(os.path.join(args.out, "results_v23.json"), "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2)
    np.savez_compressed(os.path.join(args.out, "null_draws_v23.npz"), **arrays)
    print(f"\nSaved: {args.out}/results_v23.json and null_draws_v23.npz")


if __name__ == "__main__":
    main()
