import json
import os
import sys

import streamlit as st

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, lead, footer_caption, card, stat_card, card_body

apply_custom_style()

page_header("🚶", "ACCESSIBILITY ANALYSIS", "Six Everyday Needs Within a 15-Minute Walk")
st.markdown("---")

with open(os.path.join(PROJECT_ROOT, "outputs", "v23", "results_v23.json"), encoding="utf-8") as f:
    RES = json.load(f)
B, E = RES["bochum"], RES["essen"]

lead(
    "I downloaded the walking network and the services from OpenStreetMap with OSMnx. Both run 2 km past each "
    "city boundary, so a street near the boundary can reach a shop in the next town. I set 15 minutes as "
    "1,125 m along the network, at 75 m a minute, and used Dijkstra's shortest-path search to find every street "
    "point within that distance of each kind of service."
)

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)
with col1:
    stat_card("Residents", f"{B['n_residents']:,}", "Bochum, Zensus 2022")
with col2:
    stat_card("Full Access", f"{B['pct_residents_full_access']:.1f}%", "Bochum, all six needs")
with col3:
    stat_card("Residents", f"{E['n_residents']:,}", "Essen, Zensus 2022")
with col4:
    stat_card("Full Access", f"{E['pct_residents_full_access']:.1f}%", "Essen, all six needs")

st.markdown("---")

st.markdown("<h3>What Counts as Full Access</h3>", unsafe_allow_html=True)
card(card_body(
    "The 15-minute city means that all daily needs are close, not just one. So a resident has full access only "
    "if all six of these are within 15 minutes.<br><br>"
    "<strong>Food shop</strong> (supermarket, convenience store or bakery) · <strong>Doctor</strong> · "
    "<strong>Pharmacy</strong> · <strong>School</strong> · <strong>Kindergarten</strong> · <strong>Park</strong><br><br>"
    "In earlier versions one service of any kind was enough, so a single park counted as access. With that measure "
    f"only {B['pct_residents_without_anyone_access']:.2f}% of Bochum's and {E['pct_residents_without_anyone_access']:.2f}% "
    "of Essen's residents seemed to lack access. Polygons, like parks and schools, count at their centre.",
    large=True,
))

st.markdown("---")

st.markdown("<h3>Each Need on Its Own</h3>", unsafe_allow_html=True)
names = {"food": "Food shop", "doctor": "Doctor", "pharmacy": "Pharmacy", "school": "School",
         "kindergarten": "Kindergarten", "park": "Park"}
rows = [{"Need": names[k], "Bochum": f"{B['pct_residents_reaching'][k]:.1f}%", "Essen": f"{E['pct_residents_reaching'][k]:.1f}%",
         "Mapped in Bochum + 2 km": B["service_counts_in_buffer"][k], "Mapped in Essen + 2 km": E["service_counts_in_buffer"][k]}
        for k in names]
st.table(rows)
st.caption("Share of residents who reach each need within 15 minutes, and the number of mapped places in and around each city.")
card(card_body(
    "Most residents without full access miss only one or two needs. In Bochum the pharmacy and the doctor are "
    "missed most often, in Essen the doctor. Doctors are also the service whose mapping in OpenStreetMap I trust "
    "least, and I have not checked it against an official register."
))

st.markdown("---")

st.markdown("<h3>Why Distance Along Streets, Not a Circle</h3>", unsafe_allow_html=True)
card(card_body(
    "A straight-line circle makes access look better than it is. It ignores rivers, rail lines, dead-end "
    "streets and blocks that a person has to walk around. So I measured the shortest walking path along "
    "the street network from every service.",
    large=True,
))

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE v2.3 · numbers read from outputs/v23/results_v23.json · © OpenStreetMap contributors")
