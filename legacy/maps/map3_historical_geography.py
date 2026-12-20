"""Figure 2: the 13 coal mines and 4 worker colonies in Bochum, as points on the current city boundary.
Zeche Hannover and the Am Rübenkamp houses lie 49 m apart in Hordel and overlap at city scale,
so they are shown in a zoomed inset.
Run from the repository root:  python legacy/maps/map3_historical_geography.py
"""
import os as _os, sys as _sys
_sys.path[:0] = [_os.path.join(_os.getcwd(), "scripts", "analysis"), _os.path.join(_os.getcwd(), "scripts", "figures")]  # shared code moved there (run from the repository root)
import geopandas as gpd
import matplotlib.patheffects as pe
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from shapely.ops import unary_union
from map_furniture import PROJECTED_CRS, add_north_arrow, add_scale_bar_m, neighbouring_municipalities

BACKGROUND = "#2E3A61"
LAND_COLOR = "#F5EFD8"
NEIGHBOUR_COLOR = "#8D97B5"
MINE_COLOR = "#B65A2A"
COLONY_COLOR = "#2F8F9D"
TEXT_COLOR = "#FFFFFF"
LABEL_COLOR = "#111111"
LABEL_HALO = [pe.withStroke(linewidth=3.5, foreground="white")]  # readable on land and on neighbours
CLUSTER = {"Zeche Hannover", "Am Rübenkamp"}  # shown in the inset

boundary = gpd.read_file("data/boundaries/bochum_city.gpkg").to_crs(PROJECTED_CRS)
mines = gpd.read_file("data/historical_georeferenced/bochum_coal_mines.gpkg").to_crs(PROJECTED_CRS)
colonies = gpd.read_file("data/historical_georeferenced/bochum_zechensiedlungen.gpkg").to_crs(PROJECTED_CRS)
mines["label"] = (mines["mine_name"].str.replace("Zeche ", "", regex=False)
                  .str.replace("Vereinigte ", "", regex=False).str.replace(" & Erbstollen", "", regex=False))
colonies["label"] = colonies["settlement_name"].str.replace("Siedlung ", "", regex=False)
neighbours = neighbouring_municipalities()

# label offsets in points (dx, dy) for the main map; chosen so that no two labels overlap
OFFSETS = {
    "Hannibal": (8, 6), "Constantin der Große": (8, 6), "Holland": (8, 6), "Engelsburg": (8, 6),
    "Friederika": (8, 6), "Dannenbaum": (8, -20), "Mansfeld": (8, 6), "Heinrich Gustav": (-12, 10),
    "Neu-Iserlohn": (-8, 10), "Lothringen": (8, 6), "Hasenwinkel": (8, 6), "General": (-62, 6),
    "Dahlhauser Heide": (8, -16), "Am Schamberge": (8, -16), "Kolonie Hannover": (-10, -18),
}
ALIGN = {"Heinrich Gustav": "right", "Neu-Iserlohn": "right", "Kolonie Hannover": "right"}


def draw_sites(ax, size, labels, offsets=None, fontsize=13):
    colonies.plot(ax=ax, color=COLONY_COLOR, markersize=size, marker="s", edgecolor="white", linewidth=1.5, zorder=3)
    mines.plot(ax=ax, color=MINE_COLOR, markersize=size, marker="^", edgecolor="white", linewidth=1.5, zorder=4)
    if not labels:
        return
    for gdf in (mines, colonies):
        for _, row in gdf.iterrows():
            if offsets is not None and row["label"] not in offsets:
                continue
            dx, dy = (offsets or {}).get(row["label"], (8, 6))
            ax.annotate(row["label"], (row.geometry.x, row.geometry.y), xytext=(dx, dy), textcoords="offset points",
                        fontsize=fontsize, color=LABEL_COLOR, fontweight="bold", zorder=5,
                        ha=ALIGN.get(row["label"], "left"), path_effects=LABEL_HALO)


fig = plt.figure(figsize=(15, 11))
fig.patch.set_facecolor(BACKGROUND)
ax = fig.add_axes([0.02, 0.06, 0.68, 0.82])
ax.set_facecolor(BACKGROUND)
if neighbours is not None:
    neighbours.plot(ax=ax, facecolor=NEIGHBOUR_COLOR, edgecolor="#C9CFE0", linewidth=0.8, alpha=0.35, zorder=1)
boundary.plot(ax=ax, facecolor=LAND_COLOR, edgecolor="#7FB8BE", linewidth=1.5, alpha=0.95, zorder=2)
draw_sites(ax, 260, labels=True, offsets=OFFSETS)

bounds = boundary.total_bounds
pad = 1200
ax.set_xlim(bounds[0] - pad, bounds[2] + pad)
ax.set_ylim(bounds[1] - pad, bounds[3] + pad)
ax.set_aspect("equal")

# Hordel: frame on the main map, zoom in the inset
cl = gpd.GeoSeries(list(mines.geometry[mines["mine_name"].isin(CLUSTER)]) +
                   list(colonies.geometry[colonies["settlement_name"].isin(CLUSTER)]), crs=PROJECTED_CRS)
c = unary_union(list(cl)).centroid
half = 300
ax.add_patch(Rectangle((c.x - half, c.y - half), 2 * half, 2 * half, fill=False, edgecolor="#E4D28C",
                       linewidth=2, zorder=6))
ax.annotate("Hordel\n(see inset)", (c.x - half, c.y + half), xytext=(-10, 8), textcoords="offset points",
            ha="right", fontsize=12, color=LABEL_COLOR, fontweight="bold", zorder=6, path_effects=LABEL_HALO)
ax.set_axis_off()
add_scale_bar_m(ax, km=2, loc=(0.05, 0.05))
add_north_arrow(ax)

inset = fig.add_axes([0.72, 0.47, 0.26, 0.36])
inset.set_facecolor(BACKGROUND)
boundary.plot(ax=inset, facecolor=LAND_COLOR, edgecolor="#7FB8BE", linewidth=1.5, zorder=2)
if neighbours is not None:
    neighbours.plot(ax=inset, facecolor=NEIGHBOUR_COLOR, edgecolor="#C9CFE0", linewidth=0.8, alpha=0.35, zorder=1)
draw_sites(ax=inset, size=340, labels=False)
INSET_LABELS = {"Hannover": ((-12, 10), "right"), "Am Rübenkamp": ((12, -22), "left")}
for gdf in (mines, colonies):
    for _, row in gdf.iterrows():
        if row["label"] in INSET_LABELS:
            (dx, dy), ha = INSET_LABELS[row["label"]]
            inset.annotate(row["label"], (row.geometry.x, row.geometry.y), xytext=(dx, dy), textcoords="offset points",
                           fontsize=12, color=LABEL_COLOR, fontweight="bold", zorder=5, ha=ha, path_effects=LABEL_HALO)
inset.set_xlim(c.x - half, c.x + half)
inset.set_ylim(c.y - half, c.y + half)
inset.set_aspect("equal")
inset.set_xticks([])
inset.set_yticks([])
inset.set_xlabel("")
inset.set_ylabel("")
for side in inset.spines.values():
    side.set_edgecolor("#E4D28C")
    side.set_linewidth(2)
inset.set_title("Hordel (600 m × 600 m): Zeche Hannover and\nAm Rübenkamp lie 49 m apart", color=TEXT_COLOR, fontsize=11)
add_scale_bar_m(inset, km=0.1, loc=(0.08, 0.06), fontsize=9)

handles = [
    plt.Line2D([0], [0], marker="^", color="w", markerfacecolor=MINE_COLOR, markersize=14, label="Coal mine (1829–1974), 13", linestyle="None"),
    plt.Line2D([0], [0], marker="s", color="w", markerfacecolor=COLONY_COLOR, markersize=14, label="Worker colony (1870–1915), 4", linestyle="None"),
]
if neighbours is not None:
    handles.append(plt.Rectangle((0, 0), 1, 1, facecolor=NEIGHBOUR_COLOR, alpha=0.5, label="Neighbouring cities"))
fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.72, 0.40), fontsize=13, frameon=True,
           facecolor="#253250", edgecolor="#7FB8BE", framealpha=0.95, labelcolor=TEXT_COLOR)

fig.text(0.5, 0.955, "BOCHUM'S INDUSTRIAL GEOGRAPHY", fontsize=24, fontweight="bold", color=TEXT_COLOR, ha="center")
fig.text(0.5, 0.92, "Coal mines (1829–1974) and worker colonies (1870–1915), plotted as points on today's city boundary",
         fontsize=13, color="#B0BEC5", ha="center")
plt.figtext(0.5, 0.02, "GHOST INFRASTRUCTURE — Sources: GADM v4.1, de.wikipedia (after Huske 2006), RVR Route Industriekultur, Denkmalliste Stadt Bochum. "
            "Projection: ETRS89 / UTM zone 32N (EPSG:25832)", ha="center", fontsize=9, color="#7FB8BE")

plt.savefig("outputs/plots/historical_geography.png", dpi=300, facecolor=BACKGROUND, bbox_inches="tight")
plt.close()
print("Saved: outputs/plots/historical_geography.png")
