"""Figure 3: Bochum street nodes with and without 15-minute walking access to a point-mapped service,
with the historical sites. Accessibility is computed as in the main results (v2.1): on the walking
network and services extended 2 km beyond the city boundary (download_network_buffered.py).
Only street nodes inside the city are drawn.
Run from the repository root:  python legacy/maps/map1_ghost_infrastructure.py
"""
import os
import sys

import os as _os, sys as _sys
_sys.path[:0] = [_os.path.join(_os.getcwd(), "scripts", "analysis"), _os.path.join(_os.getcwd(), "scripts", "figures")]  # shared code moved there (run from the repository root)
import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
from map_furniture import PROJECTED_CRS, add_north_arrow, add_scale_bar_m, neighbouring_municipalities
from scipy.spatial import cKDTree

sys.path.insert(0, os.getcwd())  # repository root, for the shared accessibility code
from robustness_v2 import CITIES, accessibility, build_network, load_graph, service_xy, xy_of  # noqa: E402

BACKGROUND = "#0E1A1F"
HISTORICAL_COLOR = "#F57C00"
COLONY_COLOR = "#FFD54F"
LOW_ACCESS_COLOR = "#E53935"
HIGH_ACCESS_COLOR = "#2E7D32"
NEIGHBOUR_COLOR = "#26343B"
TEXT_COLOR = "#F5F7FA"

cfg = CITIES["bochum"]
nodes = gpd.read_file(cfg["nodes"])

# --- accessibility exactly as in robustness_v2.py --buffered (point services)
nodes_utm = nodes.to_crs("EPSG:32632")
xy = xy_of(nodes_utm)
gids, gpos, gxy, csr = build_network(load_graph(cfg["graph_buffered"]))
order = np.array([gpos.get(str(k), -1) for k in nodes["osmid"]])
if (order < 0).any():
    order[order < 0] = cKDTree(gxy).query(xy[order < 0])[1]
_, pts_xy, _ = service_xy(gpd.read_file(cfg["services_buffered"]))
access = accessibility(gxy, csr, pts_xy)[order]
pct_without = 100 * (1 - access.mean())
print(f"street nodes without 15-min access (point services, buffered network): {pct_without:.1f}%")

nodes = nodes.to_crs(PROJECTED_CRS)
boundary = gpd.read_file(cfg["boundary"]).to_crs(PROJECTED_CRS)
mines = gpd.read_file(cfg["mines"]).to_crs(PROJECTED_CRS)
colonies = gpd.read_file(cfg["colonies"]).to_crs(PROJECTED_CRS)
neighbours = neighbouring_municipalities()

fig, ax = plt.subplots(figsize=(16, 14))
fig.patch.set_facecolor(BACKGROUND)
ax.set_facecolor(BACKGROUND)
if neighbours is not None:
    neighbours.plot(ax=ax, facecolor=NEIGHBOUR_COLOR, edgecolor="#4A5A63", linewidth=0.8, zorder=0)
nodes[access == 1].plot(ax=ax, color=HIGH_ACCESS_COLOR, markersize=0.5, alpha=0.15, zorder=1)
nodes[access == 0].plot(ax=ax, color=LOW_ACCESS_COLOR, markersize=1.5, alpha=0.6, zorder=2)
boundary.boundary.plot(ax=ax, color="#9FB3BC", linewidth=1.2, zorder=3)
colonies.plot(ax=ax, color=COLONY_COLOR, markersize=180, marker="s", edgecolor="white", linewidth=1.5, zorder=4)
mines.plot(ax=ax, color=HISTORICAL_COLOR, markersize=180, marker="^", edgecolor="white", linewidth=1.5, zorder=5)

bounds = boundary.total_bounds
pad = 800
ax.set_xlim(bounds[0] - pad, bounds[2] + pad)
ax.set_ylim(bounds[1] - pad, bounds[3] + pad)
ax.set_aspect("equal")
ax.set_axis_off()
add_scale_bar_m(ax, km=2, loc=(0.72, 0.05))
add_north_arrow(ax)

handles = [
    plt.Line2D([0], [0], marker="^", color="w", markerfacecolor=HISTORICAL_COLOR, markersize=14, label="Historical coal mine (1829–1974)", linestyle="None"),
    plt.Line2D([0], [0], marker="s", color="w", markerfacecolor=COLONY_COLOR, markersize=14, label="Worker colony (1870–1915)", linestyle="None"),
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=LOW_ACCESS_COLOR, markersize=10, label=f"No 15-min access ({pct_without:.1f}% of street nodes)", linestyle="None"),
    plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=HIGH_ACCESS_COLOR, markersize=10, label="15-min access", linestyle="None"),
    plt.Line2D([0], [0], color="#9FB3BC", linewidth=1.2, label="City boundary"),
]
if neighbours is not None:
    handles.append(plt.Rectangle((0, 0), 1, 1, facecolor=NEIGHBOUR_COLOR, edgecolor="#4A5A63", label="Neighbouring cities"))
ax.legend(handles=handles, loc="upper left", fontsize=11, frameon=True,
          facecolor="#141A22", edgecolor="#00ACC1", framealpha=0.9, labelcolor=TEXT_COLOR)

fig.text(0.5, 0.95, "BOCHUM: HISTORICAL MINING SITES AND 15-MINUTE WALKING ACCESS", fontsize=22,
         fontweight="bold", color=TEXT_COLOR, ha="center")
fig.text(0.5, 0.92, "Street nodes inside the city; access to a point-mapped essential service within 1,125 m, "
         "on a walking network extended 2 km beyond the boundary", fontsize=12, color="#B0BEC5", ha="center")
plt.figtext(0.5, 0.02, "GHOST INFRASTRUCTURE — Sources: de.wikipedia (after Huske 2006), RVR, Denkmalliste Stadt Bochum, © OpenStreetMap "
            "contributors (ODbL), GADM v4.1. Projection: ETRS89 / UTM zone 32N (EPSG:25832)",
            ha="center", fontsize=9, color="#888888")

plt.tight_layout(rect=[0, 0.03, 1, 0.9])
plt.savefig("outputs/plots/ghost_infrastructure_overlay.png", dpi=300, facecolor=BACKGROUND, bbox_inches="tight")
plt.close()
print("Saved: outputs/plots/ghost_infrastructure_overlay.png")
