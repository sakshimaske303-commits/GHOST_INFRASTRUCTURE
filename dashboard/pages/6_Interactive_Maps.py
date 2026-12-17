import streamlit as st
import streamlit.components.v1 as components
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, lead, footer_caption, card, kicker, card_body

apply_custom_style()

page_header("🗺️", "INTERACTIVE MAPS", "The Historical Sites and Walking Access, on a Map")
st.markdown("---")

lead(
    "I made these maps in Python with folium. They show the historical sites of Bochum and Essen and "
    "the street points without walking access today. The tests are on The Finding and Robustness pages."
)

st.markdown("---")

st.markdown("<h3>Bochum</h3>", unsafe_allow_html=True)

lead(
    "Click a marker to see the site's name, dates and source. The heatmap shows the 9,329 street points "
    "without 15-minute access to a point-mapped service, on the walking network that runs 2 km past the "
    "city boundary. I used a heatmap because that many single markers would slow the browser down."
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
        "Orange marker: coal mine &nbsp;|&nbsp; Light-blue marker: worker colony &nbsp;|&nbsp; "
        "Heatmap: no 15-min access (9,329 of 69,393 street points) &nbsp;|&nbsp; "
        "Layers can be switched on and off at the top right",
        large=True,
    )
)

st.markdown("---")

st.markdown("<h3>Essen</h3>", unsafe_allow_html=True)

lead(
    "Click a marker for the site's details. This map is still from the earlier network that stops at the "
    "city boundary. Its heatmap shows the 8,267 street points without access to a point-mapped service "
    "on that network."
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
        "Orange marker: coal mine &nbsp;|&nbsp; Light-blue marker: worker colony &nbsp;|&nbsp; "
        "Heatmap: no 15-min access (8,267 of 72,027 street points, earlier network) &nbsp;|&nbsp; "
        "Layers can be switched on and off at the top right",
        large=True,
    )
)

st.markdown("---")

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE · maps made in Python with folium")
