import streamlit as st
import streamlit.components.v1 as components
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, lead, footer_caption, card, kicker, card_body

apply_custom_style()

page_header("🗺️", "INTERACTIVE MAPS", "Explore the Historical and Accessibility Data Live")
st.markdown("---")

lead(
    "Interactive Python (folium) maps of Bochum's and Essen's historical industrial sites "
    "and present-day accessibility networks. The statistical results are on The Finding and "
    "Robustness pages."
)

st.markdown("---")

st.markdown("<h3>Bochum — Interactive Map (Python / folium)</h3>", unsafe_allow_html=True)

lead(
    "Built directly in Python (folium) rather than QGIS. Historical sites are clickable markers "
    "with name, dates and source. The 9,329 street nodes without 15-minute access to a point-mapped "
    "service (walking network extended 2 km beyond the city boundary) are shown as a heatmap rather "
    "than individual points, since that many live markers would overwhelm a browser."
)

bochum_map_path = os.path.join(PROJECT_ROOT, "outputs", "maps", "bochum_interactive_map.html")
if os.path.exists(bochum_map_path):
    with open(bochum_map_path, "r", encoding="utf-8") as f:
        bochum_map_html = f.read()
    components.html(bochum_map_html, height=650, scrolling=True)
else:
    st.warning("Bochum interactive map not found.")

card(
    kicker("Map Legend")
    + card_body(
        "Orange Marker — Coal Mine (click for name, dates, source) &nbsp;|&nbsp; "
        "Light-Blue Marker — Worker Colony (click for name, associated mine, dates, source) &nbsp;|&nbsp; "
        "Heatmap — No 15-min access (n=9,329 of 69,393 nodes) &nbsp;|&nbsp; "
        "Use the layer control (top-right) to toggle layers on/off",
        large=True,
    )
)

st.markdown("---")

st.markdown("<h3>Essen — Interactive Map (Python / folium)</h3>", unsafe_allow_html=True)

lead(
    "Built directly in Python (folium) rather than QGIS. Historical sites are clickable markers "
    "with full detail; the 8,267 low-accessibility nodes (point services, boundary-clipped network of v2.0) "
    "are rendered as a heatmap layer rather "
    "than individual points, since that many live markers would overwhelm a browser."
)

essen_map_path = os.path.join(PROJECT_ROOT, "outputs", "maps", "essen_interactive_map.html")
if os.path.exists(essen_map_path):
    with open(essen_map_path, "r", encoding="utf-8") as f:
        essen_map_html = f.read()
    components.html(essen_map_html, height=650, scrolling=True)
else:
    st.warning("Essen interactive map not found.")

card(
    kicker("Map Legend")
    + card_body(
        "Orange Marker — Coal Mine (click for name, dates, source) &nbsp;|&nbsp; "
        "Light-Blue Marker — Worker Colony (click for name, dates, source) &nbsp;|&nbsp; "
        "Heatmap — Low 15-Min Accessibility (n=8,267 of 72,027 nodes) &nbsp;|&nbsp; "
        "Use the layer control (top-right) to toggle layers on/off",
        large=True,
    )
)

st.markdown("---")

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE — Bochum and Essen maps built directly in Python (folium)")
