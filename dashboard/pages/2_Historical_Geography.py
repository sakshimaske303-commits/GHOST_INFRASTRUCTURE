import streamlit as st
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, footer_caption, card, stat_card, card_body

apply_custom_style()

page_header("⛏️", "HISTORICAL GEOGRAPHY", "13 Coal Mines and 4 Worker Colonies, Each Checked Against Its Sources")
st.markdown("---")

col1, col2, col3 = st.columns(3)
with col1:
    stat_card("Earliest Mine", "1829", "Vereinigte Engelsburg")
with col2:
    stat_card("Last Mine Closed", "1974", "Holland, Wattenscheid (part of Bochum since 1975)")
with col3:
    stat_card("Sources", "Heritage record", "Every site checked, see SITE_AUDIT.md")

st.markdown("---")

st.markdown("<h3>Where the Mines and Colonies Were</h3>", unsafe_allow_html=True)

image_path = os.path.join(PROJECT_ROOT, "outputs", "plots", "historical_geography.png")
if os.path.exists(image_path):
    st.image(image_path, use_container_width=True)
else:
    st.warning("Historical geography map not found.")

card(card_body(
    "Mines are orange triangles and worker colonies (Zechensiedlungen) are teal squares. I kept them as "
    "two separate layers, because a mine is a place of work and a colony is housing. I left out the "
    "Stahlhausen colony, because it was built for steel workers, not miners. I checked every site against "
    "the RVR Route Industriekultur, the monument list of the City of Bochum and the German Wikipedia "
    "article on each colliery (after Huske 2006). Two colony points were in the wrong place, and I "
    "corrected them. Zeche Hannover and the Am Rübenkamp houses are only 49 m apart in Hordel, so the "
    "inset shows them up close."
))

st.markdown("---")

st.markdown("<h3>The Sites and Walking Access Today</h3>", unsafe_allow_html=True)

image_path2 = os.path.join(PROJECT_ROOT, "outputs", "plots", "ghost_infrastructure_overlay.png")
if os.path.exists(image_path2):
    st.image(image_path2, use_container_width=True)
else:
    st.warning("Overlay map not found.")

card(card_body(
    "The same 17 sites on top of 69,393 street points inside Bochum. Green points can reach a "
    "point-mapped service within a 15-minute walk, red points cannot. The walking network runs 2 km past "
    "the city boundary. Many red points are at the thinly built edge of the city, and some of the old "
    "sites sit next to red areas too. The Finding page tests whether the sites differ from random places."
))

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE · Sources: de.wikipedia (after Huske 2006), RVR, Denkmalliste Stadt Bochum")
