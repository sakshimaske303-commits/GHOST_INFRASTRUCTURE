"""Essen equivalent of map4_study_area.py (Bochum). Written to close a reproducibility
gap: the original outputs/plots/study_area_essen.png had no generating script in the repo.
Modeled directly on map4_study_area.py, same style/palette, Essen boundary data.
"""
import os as _os, sys as _sys
_sys.path[:0] = [_os.path.join(_os.getcwd(), "scripts", "analysis"), _os.path.join(_os.getcwd(), "scripts", "figures")]  # shared code moved there (run from the repository root)
import geopandas as gpd
import matplotlib.pyplot as plt
from map_furniture import add_north_arrow, add_scale_bar

BACKGROUND = "#2E3A61"
LAND_COLOR = "#F5EFD8"
TEXT_COLOR = "#FFFFFF"

boundary = gpd.read_file("data/boundaries/essen_city.gpkg")
boundary = boundary.to_crs("EPSG:4326")

fig, ax = plt.subplots(figsize=(12, 10))
fig.patch.set_facecolor(BACKGROUND)
ax.set_facecolor(BACKGROUND)

boundary.plot(ax=ax, facecolor=LAND_COLOR, edgecolor="#7FB8BE", linewidth=2, alpha=0.9, zorder=1)

bounds = boundary.total_bounds
x_pad = (bounds[2] - bounds[0]) * 0.1
y_pad = (bounds[3] - bounds[1]) * 0.1
ax.set_xlim(bounds[0] - x_pad, bounds[2] + x_pad)
ax.set_ylim(bounds[1] - y_pad, bounds[3] + y_pad)
ax.set_axis_off()
add_scale_bar(ax, km=2)
add_north_arrow(ax)

fig.text(0.5, 0.94, "STUDY AREA: ESSEN", fontsize=22, fontweight="bold", color=TEXT_COLOR, ha="center")
fig.text(0.5, 0.905, "North Rhine-Westphalia, Germany — Ruhr Valley (Multi-City Comparison Case)",
          fontsize=12, color="#B0BEC5", ha="center")

plt.figtext(0.5, 0.03, "GHOST INFRASTRUCTURE — Boundary: GADM v4.1",
            ha="center", fontsize=9, color="#7FB8BE")

plt.tight_layout(rect=[0, 0.03, 1, 0.9])
plt.savefig("outputs/plots/study_area_essen.png", dpi=300, facecolor=BACKGROUND, bbox_inches="tight")
plt.close()
print("Saved: outputs/plots/study_area_essen.png")
