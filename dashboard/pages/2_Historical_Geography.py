import streamlit as st
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, footer_caption, card, stat_card, card_body

apply_custom_style()

page_header("⛏️", "HISTORICAL GEOGRAPHY", "13 Coal Mines, 4 Worker Colonies — Checked Against Heritage Records")
st.markdown("---")

col1, col2, col3 = st.columns(3)
with col1:
    stat_card("Earliest Mine", "1829", "Vereinigte Engelsburg")
with col2:
    stat_card("Last Mine Closed", "1974", "Holland, Wattenscheid (part of Bochum since 1975)")
with col3:
    stat_card("Data Source", "Heritage record", "Every site checked, see SITE_AUDIT.md")

st.markdown("---")

st.markdown("<h3>The Industrial Skeleton of Bochum</h3>", unsafe_allow_html=True)

image_path = os.path.join(PROJECT_ROOT, "outputs", "plots", "historical_geography.png")
if os.path.exists(image_path):
    st.image(image_path, use_container_width=True)
else:
    st.warning("Historical geography map not found.")

card(card_body(
    "Mines (orange triangles) and worker-housing colonies — Zechensiedlungen (teal squares) — "
    "were compiled independently and kept as two structurally distinct layers by design: a mine "
    "is an extraction site, a colony is residential housing. A proposed steelworker colony "
    "(Stahlhausen) was explicitly excluded during review since it belonged to a different "
    "industry (steel, not coal). Every site was checked against the RVR Route Industriekultur, the monument "
    "list of the City of Bochum and the German Wikipedia articles (after Huske 2006), and two misplaced "
    "colony points were corrected. Zeche Hannover and the Am Rübenkamp houses lie 49 m apart in Hordel and "
    "are shown in the zoomed inset."
))

st.markdown("---")

st.markdown("<h3>The Full Ghost Infrastructure Overlay</h3>", unsafe_allow_html=True)

image_path2 = os.path.join(PROJECT_ROOT, "outputs", "plots", "ghost_infrastructure_overlay.png")
if os.path.exists(image_path2):
    st.image(image_path2, use_container_width=True)
else:
    st.warning("Overlay map not found.")

card(card_body(
    "The same 17 historical sites overlaid on 69,393 present-day street-network nodes, colored "
    "by 15-minute accessibility status (point-mapped services, walking network extended 2 km beyond the "
    "city boundary). Red nodes, without access, sit mostly at the low-density edge of the city; several "
    "historical sites lie next to such areas as well. "
    "The Finding page tests whether the sites differ from random locations."
))

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE — Sources: de.wikipedia (after Huske 2006), RVR, Denkmalliste Stadt Bochum")
