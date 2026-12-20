"""
build_interactive_maps_v23.py  --  the v2.3 interactive maps for the dashboard (one per city).

Run from the repository root after export_cell_access_v23.py:   python scripts/figures/build_interactive_maps_v23.py
Outputs: outputs/v23/map_bochum_v23.html and outputs/v23/map_essen_v23.html

Each map shows the city boundary, a heatmap of residents without full access (weighted by residents),
the 750 m zones around the sites, and one marker per site with its name, years and source.
"""
import html

import folium
import geopandas as gpd
import pandas as pd
from folium.plugins import HeatMap

import os
import sys
sys.argv = [sys.argv[0], "--buffered"]
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "analysis"))  # robustness_v23 is in scripts/analysis
import robustness_v23 as R

cells = pd.read_csv("outputs/v23/cell_access_v23.csv.gz")
sites = pd.read_csv("data/sites_v23/site_layer_v23.csv")
CENTER = {"bochum": [51.47, 7.22], "essen": [51.44, 7.01]}

for city in ["bochum", "essen"]:
    m = folium.Map(location=CENTER[city], zoom_start=11, tiles="OpenStreetMap", control_scale=True)
    b = gpd.read_file(R.CITIES[city]["boundary"]).to_crs(4326)
    folium.GeoJson(b.__geo_interface__, name="City boundary",
                   style_function=lambda f: {"color": "#222222", "weight": 2, "fill": False}).add_to(m)
    c = cells[(cells.city == city) & (cells.full_access == 0)]
    HeatMap(c[["lat", "lon", "residents"]].values.tolist(), name="Residents without full access",
            radius=9, blur=12, min_opacity=0.25).add_to(m)
    s = sites[sites.city == city]
    pts = gpd.GeoDataFrame(s, geometry=gpd.points_from_xy(s.lon, s.lat), crs=4326).to_crs(R.UTM)
    zone = gpd.GeoSeries([pts.buffer(R.NEAR_M).union_all()], crs=R.UTM).to_crs(4326)
    folium.GeoJson(zone.__geo_interface__, name="750 m around the sites",
                   style_function=lambda f: {"color": "#444444", "weight": 1, "dashArray": "4 4", "fill": False}).add_to(m)
    fg_m = folium.FeatureGroup(name="Collieries")
    fg_c = folium.FeatureGroup(name="Colonies")
    for _, r in s.iterrows():
        years = "" if pd.isna(r.get("years")) else f"<br>Working years: {html.escape(str(r['years']))}"
        src = html.escape(str(r["source"]).split(" / ")[0])
        popup = f"<b>{html.escape(r['name'])}</b>{years}<br><small>{src}</small>"
        if r.layer == "colliery":
            folium.CircleMarker([r.lat, r.lon], radius=6, color="#1f3a5f", fill=True, fill_opacity=0.9,
                                popup=folium.Popup(popup, max_width=320)).add_to(fg_m)
        else:
            folium.RegularPolygonMarker([r.lat, r.lon], number_of_sides=4, radius=7, color="#000000", weight=1,
                                        fill_color="#d55e00", fill_opacity=0.95,
                                        popup=folium.Popup(popup, max_width=320)).add_to(fg_c)
    fg_m.add_to(m)
    fg_c.add_to(m)
    folium.LayerControl(collapsed=False).add_to(m)
    out = f"outputs/v23/map_{city}_v23.html"
    m.save(out)
    print("Saved:", out, len(c), "cells without full access,", len(s), "sites")
