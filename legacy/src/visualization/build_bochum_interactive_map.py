"""build_bochum_interactive_map.py — folium map of Bochum: historical sites (corrected v2.2 layer) and a heatmap of
street nodes without 15-minute access to a point-mapped service. Access is computed as in the main results
(robustness_v2.py --buffered): walking network and services extended 2 km beyond the city boundary.
Run from the repository root:  python src/visualization/build_bochum_interactive_map.py
"""
import os
import sys

import os as _os, sys as _sys
_sys.path[:0] = [_os.path.join(_os.getcwd(), "scripts", "analysis"), _os.path.join(_os.getcwd(), "scripts", "figures")]  # shared code moved there (run from the repository root)
import folium
import geopandas as gpd
import numpy as np
from folium.plugins import HeatMap
from scipy.spatial import cKDTree

sys.path.insert(0, os.getcwd())  # repository root, for the shared accessibility code
from robustness_v2 import CITIES, accessibility, build_network, load_graph, service_xy, xy_of  # noqa: E402

OUT = "outputs/maps/bochum_interactive_map.html"

TILE_URL = "https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Dark_Gray_Base/MapServer/tile/{z}/{y}/{x}"
TILE_ATTR = "Tiles &copy; Esri &mdash; Esri, HERE, Garmin, &copy; OpenStreetMap contributors"
BOUNDARY_STYLE = {"color": "#7FB8BE", "fillColor": "#F5EFD8", "fillOpacity": 0.06, "weight": 2}


def load_layers():
    boundary = gpd.read_file("data/boundaries/gadm41_DEU.gpkg", layer="ADM_ADM_4")
    boundary = boundary[boundary["NAME_4"] == "Bochum"][["NAME_4", "geometry"]]

    cfg = CITIES["bochum"]
    nodes = gpd.read_file(cfg["nodes"])
    xy = xy_of(nodes.to_crs("EPSG:32632"))
    gids, gpos, gxy, csr = build_network(load_graph(cfg["graph_buffered"]))
    order = np.array([gpos.get(str(k), -1) for k in nodes["osmid"]])
    if (order < 0).any():
        order[order < 0] = cKDTree(gxy).query(xy[order < 0])[1]
    _, pts_xy, _ = service_xy(gpd.read_file(cfg["services_buffered"]))
    access = accessibility(gxy, csr, pts_xy)[order]
    low_access = nodes[access == 0].to_crs(4326)

    mines = gpd.read_file("data/historical_georeferenced/bochum_coal_mines.gpkg").to_crs(4326)
    colonies = gpd.read_file("data/historical_georeferenced/bochum_zechensiedlungen.gpkg").to_crs(4326)

    return boundary, low_access, mines, colonies


def build():
    boundary, low_access, mines, colonies = load_layers()

    center = boundary.geometry.iloc[0].centroid
    m = folium.Map(location=[center.y, center.x], zoom_start=12, tiles=None)
    folium.TileLayer(TILE_URL, attr=TILE_ATTR, min_zoom=0, max_zoom=20, max_native_zoom=16).add_to(m)

    folium.GeoJson(
        boundary.__geo_interface__,
        name="Bochum City Boundary",
        style_function=lambda f: BOUNDARY_STYLE,
    ).add_to(m)

    heat_data = [[pt.y, pt.x] for pt in low_access.geometry]
    HeatMap(heat_data, name=f"No 15-min access, point services (heatmap, n={len(heat_data):,} street nodes)").add_to(m)

    mine_years = f"{int(mines['opening_year'].min())}-{int(mines['closing_year'].max())}"
    mines_group = folium.FeatureGroup(name=f"Coal Mines ({mine_years})")
    for _, row in mines.iterrows():
        popup_html = (
            f"<b>{row['mine_name']}</b><br>"
            f"District: {row['district']}<br>"
            f"Active: {int(row['opening_year'])}–{int(row['closing_year'])}<br>"
            f"<small>Source: {row['source']}</small>"
        )
        folium.Marker(
            [row.geometry.y, row.geometry.x],
            tooltip=row["mine_name"],
            popup=folium.Popup(popup_html, max_width=280),
            icon=folium.Icon(color="orange", icon="industry", prefix="fa"),
        ).add_to(mines_group)
    mines_group.add_to(m)

    col_years = f"{int(colonies['construction_start'].min())}-{int(colonies['construction_end'].max())}"
    colonies_group = folium.FeatureGroup(name=f"Worker Colonies ({col_years})")
    for _, row in colonies.iterrows():
        popup_html = (
            f"<b>{row['settlement_name']}</b><br>"
            f"Associated Mine: {row['associated_mine']}<br>"
            f"District: {row['district']}<br>"
            f"Built: {int(row['construction_start'])}–{int(row['construction_end'])}<br>"
            f"<small>Source: {row['source']}</small>"
        )
        folium.Marker(
            [row.geometry.y, row.geometry.x],
            tooltip=row["settlement_name"],
            popup=folium.Popup(popup_html, max_width=280),
            icon=folium.Icon(color="lightblue", icon="home", prefix="fa"),
        ).add_to(colonies_group)
    colonies_group.add_to(m)

    folium.LayerControl(collapsed=False).add_to(m)

    m.save(OUT)
    print("Saved:", OUT)
    print(f"Coal mines: {len(mines)} | Worker colonies: {len(colonies)} | Low-access heatmap points: {len(heat_data):,}")


if __name__ == "__main__":
    build()
