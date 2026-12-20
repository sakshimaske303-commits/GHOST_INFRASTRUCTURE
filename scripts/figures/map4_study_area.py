"""Figure 1: study area. Bochum with its neighbouring cities (the city lies in a continuous urban
region, which is why the walking network extends 2 km beyond its boundary) and a locator inset.
Run from the repository root:  python scripts/figures/map4_study_area.py
Needs data/boundaries/bochum_city.gpkg and, for neighbours and locator, data/boundaries/gadm41_DEU.gpkg.
"""
import os

import geopandas as gpd
import matplotlib.pyplot as plt
from shapely.geometry import box
from map_furniture import GADM, PROJECTED_CRS, add_north_arrow, add_scale_bar_m, neighbouring_municipalities

BACKGROUND = "#2E3A61"
LAND_COLOR = "#F5EFD8"
NEIGHBOUR_COLOR = "#8D97B5"
TEXT_COLOR = "#FFFFFF"
BUFFER_M = 2000

boundary = gpd.read_file("data/boundaries/bochum_city.gpkg").to_crs(PROJECTED_CRS)
neighbours = neighbouring_municipalities()

fig = plt.figure(figsize=(15, 10))
fig.patch.set_facecolor(BACKGROUND)
ax = fig.add_axes([0.02, 0.07, 0.68, 0.80])  # main map; locator and legend sit in the panel on the right
ax.set_facecolor(BACKGROUND)

if neighbours is not None:
    neighbours.plot(ax=ax, facecolor=NEIGHBOUR_COLOR, edgecolor="#C9CFE0", linewidth=0.8, alpha=0.35, zorder=1)
boundary.plot(ax=ax, facecolor=LAND_COLOR, edgecolor="#7FB8BE", linewidth=2, alpha=0.95, zorder=2)
gpd.GeoSeries(boundary.geometry.buffer(BUFFER_M).boundary, crs=PROJECTED_CRS).plot(
    ax=ax, color="#E4D28C", linewidth=1.2, linestyle="--", zorder=3)

bounds = boundary.buffer(BUFFER_M + 1500).total_bounds
ax.set_xlim(bounds[0], bounds[2])
ax.set_ylim(bounds[1], bounds[3])
ax.set_aspect("equal")

if neighbours is not None:
    x0, x1 = ax.get_xlim()
    y0, y1 = ax.get_ylim()
    city = boundary.geometry.iloc[0]
    for _, row in neighbours.iterrows():
        part = row.geometry.difference(city.buffer(300))  # label inside the visible part, away from Bochum
        clip = part.intersection(box(x0, y0, x1, y1))
        if clip.is_empty:
            continue
        p = clip.representative_point()
        ax.text(p.x, p.y, row["NAME_4"], color=TEXT_COLOR, fontsize=11, ha="center", va="center", zorder=4,
                fontstyle="italic", alpha=0.9)

ax.set_axis_off()
add_scale_bar_m(ax, km=2, loc=(0.05, 0.05))
add_north_arrow(ax)

handles = [plt.Rectangle((0, 0), 1, 1, facecolor=LAND_COLOR, edgecolor="#7FB8BE", label="Bochum (study area)"),
           plt.Line2D([0], [0], color="#E4D28C", linestyle="--", label="City boundary + 2 km (extent of the walking network)")]
if neighbours is not None:
    handles.insert(1, plt.Rectangle((0, 0), 1, 1, facecolor=NEIGHBOUR_COLOR, alpha=0.5, label="Neighbouring cities"))
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.72, 0.40), fontsize=11, frameon=True,
           facecolor="#253250", edgecolor="#7FB8BE", framealpha=0.95, labelcolor=TEXT_COLOR)

# locator inset: Germany, North Rhine-Westphalia and Bochum
if os.path.exists(GADM):
    germany = gpd.read_file(GADM, layer="ADM_ADM_0").to_crs(PROJECTED_CRS)
    states = gpd.read_file(GADM, layer="ADM_ADM_1").to_crs(PROJECTED_CRS)
    nrw = states[states["NAME_1"] == "Nordrhein-Westfalen"]
    inset = fig.add_axes([0.73, 0.45, 0.24, 0.40])
    inset.set_facecolor(BACKGROUND)
    germany.plot(ax=inset, facecolor="#3F4C78", edgecolor="#C9CFE0", linewidth=0.5)
    nrw.plot(ax=inset, facecolor="#7FB8BE", edgecolor="#C9CFE0", linewidth=0.5)
    c = boundary.geometry.iloc[0].centroid
    inset.plot(c.x, c.y, marker="o", markersize=7, color="#B65A2A", markeredgecolor="white")
    inset.set_axis_off()
    inset.set_title("Location in Germany\n(North Rhine-Westphalia highlighted)", color=TEXT_COLOR, fontsize=11)

fig.text(0.5, 0.955, "STUDY AREA: BOCHUM", fontsize=22, fontweight="bold", color=TEXT_COLOR, ha="center")
fig.text(0.5, 0.915, "North Rhine-Westphalia, Germany — a city inside the continuous Ruhr urban region",
         fontsize=12, color="#B0BEC5", ha="center")
plt.figtext(0.5, 0.025, "GHOST INFRASTRUCTURE — Boundaries: GADM v4.1. Projection: ETRS89 / UTM zone 32N (EPSG:25832)",
            ha="center", fontsize=9, color="#7FB8BE")

plt.savefig("outputs/plots/study_area_bochum.png", dpi=300, facecolor=BACKGROUND, bbox_inches="tight")
plt.close()
print("Saved: outputs/plots/study_area_bochum.png")
