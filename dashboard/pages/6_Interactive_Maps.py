import os
import sys

import streamlit as st
import streamlit.components.v1 as components

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, lead, footer_caption, card, kicker, card_body

apply_custom_style()

page_header("🗺️", "INTERACTIVE MAPS", "The Historical Sites and Full Access, on a Map")
st.markdown("---")

lead(
    "I made these maps in Python with folium (`scripts/figures/build_interactive_maps_v23.py`). They show the v2.3 site layer, "
    "the 750 m zone around the sites, and where residents without full access live. The tests are on The Finding "
    "and Robustness pages."
)

st.markdown("---")

for city in ["bochum", "essen"]:
    st.markdown(f"<h3>{city.capitalize()}</h3>", unsafe_allow_html=True)
    path = os.path.join(PROJECT_ROOT, "outputs", "v23", f"map_{city}_v23.html")
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as f:
            html = f.read()
        if hasattr(st, "iframe"):
            st.iframe(html, height=620)  # components.html is deprecated in recent Streamlit
        else:
            components.html(html, height=620, scrolling=True)
    else:
        st.warning(f"{city.capitalize()} map not found. Run scripts/figures/build_interactive_maps_v23.py.")
    st.markdown("---")

card(
    kicker("Map Legend")
    + card_body(
        "Dark circle: colliery &nbsp;|&nbsp; Orange square: colony &nbsp;|&nbsp; Dashed line: 750 m around the sites "
        "&nbsp;|&nbsp; Heatmap: residents without full access, weighted by the number of residents in each 100 m cell "
        "&nbsp;|&nbsp; Click a marker for the site's name, working years and source. Layers can be switched on and "
        "off at the top right.",
        large=True,
    )
)

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE v2.3 · maps made in Python with folium · © OpenStreetMap contributors")
