import streamlit as st
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, lead, footer_caption, card, stat_card, card_body

apply_custom_style()

page_header("🚶", "ACCESSIBILITY ANALYSIS", "The 15-Minute City, Measured by Real Street Networks")
st.markdown("---")

lead(
    "Bochum's complete pedestrian street network was acquired via OSMnx from OpenStreetMap, "
    "along with essential-service points of interest. Since version 2.1 the network and services extend "
    "2 km beyond the city boundary, so streets near the boundary can reach services in the neighbouring town. A 15-minute walking threshold was "
    "operationalized as 1,125 meters of true network distance (at 75 meters/minute walking speed) — "
    "computed via Dijkstra's shortest-path algorithm, not a simple straight-line radius."
)

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)
with col1:
    stat_card("Network Nodes", "69,393")
with col2:
    stat_card("Network Extends", "2 km", "beyond the city boundary")
with col3:
    stat_card("Point Services", "426", "in and around Bochum")
with col4:
    stat_card("15-Min Coverage", "86.6%", "of street nodes, point services")

st.markdown("---")

st.markdown("<h3>What Counts as an Essential Service</h3>", unsafe_allow_html=True)

s1, s2, s3 = st.columns(3)
with s1:
    card(card_body("<strong>Health</strong><br>Hospitals, clinics, pharmacies"))
with s2:
    card(card_body("<strong>Education</strong><br>Schools, kindergartens"))
with s3:
    card(card_body("<strong>Daily Needs</strong><br>Supermarkets, convenience stores, parks"))
card(card_body(
    "<strong>Important:</strong> these 8 categories were requested from OpenStreetMap. Inside Bochum the "
    "summer 2026 download had 786 features, of which only the 248 mapped as <em>points</em> enter the "
    "point-services definition; the all-services definition uses every feature (polygons as centroids). In Bochum every "
    "hospital and every park, and most schools, are mapped as polygons, so they are only in the "
    "all-services definition. The 248 points are 75 pharmacies, 75 supermarkets, 58 kindergartens, "
    "26 convenience stores, 11 schools and 3 clinics."
))

st.markdown("---")

st.markdown("<h3>Why Network Distance, Not a Straight-Line Radius</h3>", unsafe_allow_html=True)

card(card_body(
    "A straight-line \"as the crow flies\" radius overstates real accessibility — it ignores "
    "rivers, rail lines, dead-end streets, and blocks a pedestrian would actually have to walk "
    "around. Dijkstra's algorithm computes the true shortest walking path along the actual street "
    "network from every essential-service location, giving a genuinely walkable 15-minute "
    "catchment rather than an idealized circle.",
    large=True,
))

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE — Source: OpenStreetMap via OSMnx")
