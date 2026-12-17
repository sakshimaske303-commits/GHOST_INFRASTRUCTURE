import streamlit as st
import streamlit.components.v1 as components
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, lead, footer_caption, card, kicker, card_title, card_body

apply_custom_style()

page_header("🏛️", "STUDY DESIGN", "Why Bochum, What I Asked, and How I Tested It")
st.markdown("---")

lead(
    "Path dependence is the idea that old decisions about where things were built keep shaping a city "
    "long after the reason for them is gone. It is easy to claim and hard to test. Here I put the old "
    "coal-mining sites of Bochum next to a present-day measure, whether people can walk to everyday "
    "services within 15 minutes, and test whether the two are linked."
)

st.markdown("---")

st.markdown("<h3>Why Bochum</h3>", unsafe_allow_html=True)

card(card_body(
    "Bochum grew into an industrial city with coal and steel from the middle of the 19th century. "
    "The last colliery in the old city, Zeche Hannover, closed in 1973. The last one in today's Bochum, "
    "Zeche Holland in Wattenscheid, closed in 1974. Wattenscheid became part of Bochum in 1975.",
    large=True,
))

st.markdown("---")

st.markdown("<h3>The Research Question</h3>", unsafe_allow_html=True)

card(card_body(
    "Is present-day 15-minute walking access in Bochum and Essen associated with the location of "
    "historical coal-mining sites, beyond what general urban form explains, and, if not, what does "
    "distinguish the places where access is missing?",
    large=True,
))

st.markdown("---")

st.markdown("<h3>Study Area</h3>", unsafe_allow_html=True)

interactive_map_path = os.path.join(PROJECT_ROOT, "outputs", "plots", "study_area_bochum.html")
if os.path.exists(interactive_map_path):
    with open(interactive_map_path, "r", encoding="utf-8") as f:
        components.html(f.read(), height=520)
    footer_caption("Hover the boundary for the city name.")
else:
    study_area_path = os.path.join(PROJECT_ROOT, "outputs", "plots", "study_area_bochum.png")
    if os.path.exists(study_area_path):
        st.image(study_area_path, use_container_width=True)

st.markdown("---")

st.markdown("<h3>Three-Step Methodology</h3>", unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
with m1:
    card(
        kicker("Step 1") + card_title("Historical Sites")
        + card_body(
            "I compiled 13 coal mines and 4 worker colonies from the heritage record and checked each one "
            "against its sources."
        )
    )
with m2:
    card(
        kicker("Step 2") + card_title("Walking Access")
        + card_body(
            "I took the OpenStreetMap walking network with OSMnx (69,393 street points inside Bochum) and "
            "extended it 2 km past the city boundary. A street point has access if an essential service is "
            "within 1,125 m along the network. I use two definitions, point-mapped services only and all services."
        )
    )
with m3:
    card(
        kicker("Step 3") + card_title("Testing")
        + card_body(
            "First a plain comparison (Welch's t-test, Cohen's d, logistic regression). Then the real sites "
            "against 1,000 random site sets, for street points and for residents (Zensus 2022). Last, "
            "settlement age from GHSL satellite data."
        )
    )

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE · Bochum and Essen, Ruhr, Germany")
