"""
plot_v23_figures.py  --  the three v2.3 figures of the paper (Figures 2 to 4).

Run from the repository root after robustness_v23.py:   python scripts/figures/plot_v23_figures.py
Outputs:
  outputs/v23/fig2_site_layer_v23.png        the rule-based site layer in both cities
  outputs/v23/fig3_full_access_v23.png       residents without full access, with the sites and their 750 m zones
  outputs/v23/fig4_null_models_v23.png       the risk difference of the real sites against both nulls
"""
import os
import sys

sys.argv = [sys.argv[0], "--buffered"]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "analysis"))  # robustness_v23 is in scripts/analysis

import geopandas as gpd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from scipy.spatial import cKDTree

import robustness_v23 as R

plt.rcParams.update({"font.size": 9, "axes.titlesize": 9, "axes.labelsize": 9, "legend.fontsize": 8,
                     "xtick.labelsize": 7, "ytick.labelsize": 7, "axes.spines.top": False,
                     "axes.spines.right": False, "legend.frameon": False, "savefig.dpi": 400,
                     "savefig.bbox": "tight", "pdf.fonttype": 42})
COLLIERY, COLONY, GAP, OK = "#1f3a5f", "#d55e00", "#7b3294", "#e6e6e6"
CITY_NAME = {"bochum": "Bochum", "essen": "Essen"}
sites = pd.read_csv("data/sites_v23/site_layer_v23.csv")


def boundary(city):
    return gpd.read_file(R.CITIES[city]["boundary"]).to_crs(R.UTM)


def site_points(city):
    d = sites[sites.city == city]
    return gpd.GeoDataFrame(d, geometry=gpd.points_from_xy(d.lon, d.lat), crs=4326).to_crs(R.UTM)


def map_axes(ax, b):
    b.boundary.plot(ax=ax, color="black", linewidth=0.6)
    ax.set_axis_off()
    ax.set_aspect("equal")
    ax.set_anchor("N")
    x0, y0, x1, y1 = b.total_bounds
    ax.plot([x1 - 5000, x1], [y0 - 900, y0 - 900], color="black", linewidth=1.2)
    ax.text(x1 - 2500, y0 - 1200, "5 km", ha="center", va="top", fontsize=7)


def draw_sites(ax, p):
    p[p.layer == "colliery"].plot(ax=ax, marker="^", color=COLLIERY, markersize=14, linewidth=0, zorder=4)
    p[p.layer == "colony"].plot(ax=ax, marker="s", color=COLONY, markersize=12, edgecolor="black", linewidth=0.4, zorder=5)


# Figure 2: the site layer
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.6))
for ax, city in zip(axes, ["bochum", "essen"]):
    b, p = boundary(city), site_points(city)
    map_axes(ax, b)
    draw_sites(ax, p)
    n_m, n_c = int((p.layer == "colliery").sum()), int((p.layer == "colony").sum())
    ax.set_title(f"{CITY_NAME[city]}: {n_m} collieries, {n_c} colonies", loc="left")
handles = [Line2D([], [], marker="^", color=COLLIERY, linestyle="", markersize=6, label="Colliery working in 1900–1914"),
           Line2D([], [], marker="s", color=COLONY, markeredgecolor="black", markeredgewidth=0.4, linestyle="", markersize=5,
                  label="Colony built by a colliery or mining company")]
fig.legend(handles=handles, loc="lower center", ncol=2, bbox_to_anchor=(0.5, -0.02))
fig.savefig("outputs/v23/fig2_site_layer_v23.png")
plt.close(fig)

# Figure 3: residents without full access
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.8))
for ax, city in zip(axes, ["bochum", "essen"]):
    cfg = R.CITIES[city]
    b, p = boundary(city), site_points(city)
    cxy, pop = R.load_cells(cfg["boundary"])
    _, _, gxy, csr = R.build_network(R.load_graph(R.network_paths(cfg)[0]))
    nearest = cKDTree(gxy).query(cxy)[1]
    svc, sxy = R.load_services(cfg, city)
    full = np.vstack([R.accessibility(gxy, csr, sxy[rule(svc).values])[nearest] for rule in R.NEEDS.values()]).min(axis=0)
    cells = gpd.GeoDataFrame({"full": full}, geometry=gpd.points_from_xy(cxy[:, 0], cxy[:, 1]), crs=R.UTM)
    cells["geometry"] = cells.buffer(50, cap_style=3)
    cells[cells.full == 1].plot(ax=ax, color=OK, linewidth=0)
    cells[cells.full == 0].plot(ax=ax, color=GAP, linewidth=0)
    gpd.GeoSeries(p.buffer(R.NEAR_M).union_all(), crs=R.UTM).boundary.plot(ax=ax, color="black", linewidth=0.5, linestyle="--")
    map_axes(ax, b)
    draw_sites(ax, p)
    share = 100 * pop[full == 0].sum() / pop.sum()
    ax.set_title(f"{CITY_NAME[city]}: {share:.1f}% of residents lack full access", loc="left")
handles = [Patch(color=GAP, label="Populated cell without full access"), Patch(color=OK, label="Populated cell with full access"),
           Line2D([], [], color="black", linestyle="--", linewidth=0.8, label="750 m around the sites"),
           Line2D([], [], marker="^", color=COLLIERY, linestyle="", markersize=6, label="Colliery"),
           Line2D([], [], marker="s", color=COLONY, markeredgecolor="black", markeredgewidth=0.4, linestyle="", markersize=5, label="Colony")]
fig.legend(handles=handles, loc="lower center", ncol=3, bbox_to_anchor=(0.5, -0.06))
fig.savefig("outputs/v23/fig3_full_access_v23.png")
plt.close(fig)

# Figure 4: null models
arr = np.load("outputs/v23/null_draws_v23.npz")
import json
res = json.load(open("outputs/v23/results_v23.json"))
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8), sharey=True)
bins = np.arange(-40, 30, 2)
for ax, city in zip(axes, ["bochum", "essen"]):
    obs = res[city]["test_combined"]["risk_difference_pp"]
    ax.hist(arr[f"{city}_combined_iid_rd"], bins=bins, histtype="stepfilled", color="#bdbdbd", label="Random cells")
    ax.hist(arr[f"{city}_combined_cluster_rd"], bins=bins, histtype="step", color="#2166ac", linewidth=1.2, label="Moved clusters")
    ax.axvline(obs, color="black", linewidth=1.5)
    ax.text(obs + 1, ax.get_ylim()[1] * 0.92, f"real sites\n{obs:+.1f} points", fontsize=8, va="top")
    ax.set_title(f"{CITY_NAME[city]} (1,000 draws per null)", loc="left")
    ax.set_xlabel("Difference in share without full access,\nnear sites minus elsewhere (points)")
axes[0].set_ylabel("Random site sets")
axes[0].legend(loc="upper left")
fig.tight_layout()
fig.savefig("outputs/v23/fig4_null_models_v23.png")
plt.close(fig)
print("Saved fig2, fig3 and fig4 in outputs/v23/")
