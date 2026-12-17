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
    "Are residents who live near the historical coal-mining sites of Bochum and Essen more or less likely "
    "than other residents to lack full 15-minute walking access, beyond what comparable sets of places would "
    "show, and which places lack access?",
    large=True,
))

st.markdown("---")

st.markdown("<h3>Study Area</h3>", unsafe_allow_html=True)

study_area_path = os.path.join(PROJECT_ROOT, "outputs", "plots", "study_area_bochum.png")
if os.path.exists(study_area_path):
    st.image(study_area_path, use_container_width=True)
    footer_caption("Bochum with its neighbouring cities and the 2 km buffer of the walking network (Figure 1 of the paper).")

st.markdown("---")

st.markdown("<h3>Three-Step Methodology</h3>", unsafe_allow_html=True)

m1, m2, m3 = st.columns(3)
with m1:
    card(
        kicker("Step 1") + card_title("Historical Sites")
        + card_body(
            "I chose the sites by a written rule. Every colliery in today's city that was working at some time "
            "in 1900 to 1914 and had a shaft, and every colony built by a colliery or mining company. That gives "
            "44 sites in Bochum and 60 in Essen."
        )
    )
with m2:
    card(
        kicker("Step 2") + card_title("Full Access")
        + card_body(
            "I took the OpenStreetMap walking network with OSMnx and extended it 2 km past each city boundary. "
            "A resident has full access if a food shop, a doctor, a pharmacy, a school, a kindergarten and a park "
            "are all within 1,125 m along the network. Residents come from the Zensus 2022 100 m grid."
        )
    )
with m3:
    card(
        kicker("Step 3") + card_title("Testing")
        + card_body(
            "I compared the share without full access within 750 m of the sites with the share elsewhere. Then I "
            "did the same for 1,000 random site sets, twice, once with single random places and once with the real "
            "clusters of sites moved as a whole. I fixed all of this before downloading the new data."
        )
    )

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE · Bochum and Essen, Ruhr, Germany")
