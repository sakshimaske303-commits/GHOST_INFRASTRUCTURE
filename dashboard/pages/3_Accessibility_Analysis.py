import streamlit as st
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, lead, footer_caption, card, stat_card, card_body

apply_custom_style()

page_header("🚶", "ACCESSIBILITY ANALYSIS", "15-Minute Walking Access, Measured Along Real Streets")
st.markdown("---")

lead(
    "I downloaded Bochum's walking network and the essential services from OpenStreetMap with OSMnx. "
    "Since version 2.1 both run 2 km past the city boundary, so a street near the boundary can reach a "
    "shop in the next town. I set 15 minutes as 1,125 m along the network, at 75 m a minute, and used "
    "Dijkstra's shortest-path search to find every street point within that distance of a service."
)

st.markdown("---")

col1, col2, col3, col4 = st.columns(4)
with col1:
    stat_card("Street Points", "69,393", "inside Bochum")
with col2:
    stat_card("Network Extends", "2 km", "beyond the city boundary")
with col3:
    stat_card("Point Services", "426", "in and around Bochum")
with col4:
    stat_card("15-Min Access", "86.6%", "of street points, point services")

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
    "<strong>Two definitions.</strong> I asked OpenStreetMap for these 8 categories. In the summer 2026 "
    "download Bochum had 786 features, but only 248 of them are mapped as <em>points</em>. The point-services "
    "definition uses only those. The all-services definition uses every feature, with each polygon at its "
    "centre. In Bochum every hospital and every park, and most schools, are mapped as polygons, so they only "
    "count in the all-services definition. The 248 points are 75 pharmacies, 75 supermarkets, 58 kindergartens, "
    "26 convenience stores, 11 schools and 3 clinics."
))

st.markdown("---")

st.markdown("<h3>Why Distance Along Streets, Not a Circle</h3>", unsafe_allow_html=True)

card(card_body(
    "A straight-line circle makes access look better than it is. It ignores rivers, rail lines, dead-end "
    "streets and blocks that a person has to walk around. So I measured the shortest walking path along "
    "the street network from every service, and a street point counts only if that path is 1,125 m or less.",
    large=True,
))

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE · Source: © OpenStreetMap contributors, via OSMnx")
