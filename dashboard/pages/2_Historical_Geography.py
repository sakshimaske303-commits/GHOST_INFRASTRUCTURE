import os
import sys

import pandas as pd
import streamlit as st

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, footer_caption, card, stat_card, card_body

apply_custom_style()

page_header("⛏️", "HISTORICAL GEOGRAPHY", "Collieries and Colonies, Chosen by a Written Rule")
st.markdown("---")

sites = pd.read_csv(os.path.join(PROJECT_ROOT, "data", "sites_v23", "site_layer_v23.csv"))
n = sites.groupby(["city", "layer"]).size()

col1, col2, col3 = st.columns(3)
with col1:
    stat_card("Bochum", f"{n['bochum', 'colliery']} + {n['bochum', 'colony']}", "collieries + colonies")
with col2:
    stat_card("Essen", f"{n['essen', 'colliery']} + {n['essen', 'colony']}", "collieries + colonies")
with col3:
    stat_card("Last Mine Closed", "1974", "Holland, Wattenscheid (part of Bochum since 1975)")

st.markdown("---")

st.markdown("<h3>The Rule</h3>", unsafe_allow_html=True)
card(card_body(
    "In earlier versions I picked 17 well-known sites in Bochum and 8 in Essen by hand. A reviewer pointed out "
    "that no written rule gives that list, and that famous collieries like Prinz Regent and Präsident were "
    "missing. So in version 2.3 I wrote the rule down first and let it choose.<br><br>"
    "<strong>Collieries.</strong> Every colliery with a Wikidata entry inside today's city and a German Wikipedia "
    "article, that was working at some time in 1900 to 1914 and had a shaft. The window keeps out the small "
    "post-war mines and the early adit mines.<br>"
    "<strong>Colonies.</strong> In Bochum, every settlement in the city's monument list whose page names a "
    "colliery or mining company as the builder. In Essen, every Wikidata settlement whose Wikipedia article says "
    "a colliery or mining company built it. Krupp's steelworks settlements and the housing cooperatives are out.<br><br>"
    "Every decision, with its reason and source, is in <code>data/sites_v23/</code>, and "
    "<code>build_site_layer_v23.py</code> rebuilds the whole layer.",
    large=True,
))

st.markdown("---")

st.markdown("<h3>Where the Sites Are</h3>", unsafe_allow_html=True)
img = os.path.join(PROJECT_ROOT, "outputs", "v23", "fig2_site_layer_v23.png")
if os.path.exists(img):
    st.image(img, use_container_width=True)
card(card_body(
    "Collieries are dark triangles and colonies are orange squares. Each site is one point, so a large colony "
    "counts the same as a single house. Sites less than 100 m apart count as one."
))

st.markdown("---")

st.markdown("<h3>The Site List</h3>", unsafe_allow_html=True)
city = st.radio("City", ["Bochum", "Essen"], horizontal=True)
show = sites[sites.city == city.lower()][["layer", "name", "years", "reason"]].fillna("")
show.columns = ["Type", "Name", "Working years (infobox)", "Why it is in"]
st.dataframe(show, use_container_width=True, hide_index=True)

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE v2.3 · Sources: Wikidata, German Wikipedia, Stadt Bochum (Denkmäler - Siedlung)")
