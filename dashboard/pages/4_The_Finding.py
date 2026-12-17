import json
import os
import sys

import streamlit as st

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, footer_caption, card, kicker, stat_card, card_body

apply_custom_style()

page_header("📊", "THE FINDING", "A Legacy That Looks Real, Tested Against Random Places")


def load(name):
    with open(os.path.join(PROJECT_ROOT, "outputs", RESULTS_DIR, name), encoding="utf-8") as f:
        return json.load(f)


# v2.2 main results (corrected site layer): walking network and services extended 2 km beyond the city boundary
RESULTS_DIR = "robustness_buffer2km"


rob, pop = load("robustness_results.json"), load("population_results.json")
A, C = rob["bochum"]["A_null_model"], rob["bochum"]["C_service_definition"]
P = pop["bochum"]


def pct(x):
    return f"{100 * x:.1f}%"


st.markdown("---")
st.markdown("<h3>Step 1. The plain comparison</h3>", unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    stat_card("Street points WITHOUT 15-min access", f"{C['points_only']['mean_dist_low_m']:,.0f} m",
              "average distance to nearest historical site")
with col2:
    stat_card("Street points WITH 15-min access", f"{C['points_only']['mean_dist_high_m']:,.0f} m",
              "average distance to nearest historical site")
card(card_body(
    f"Street points without walking access lie farther from the old mines and colonies "
    f"(Cohen's d = {A['observed_cohens_d']:.3f}). On its own this looks like an industrial legacy, as if "
    "the old mining districts were better served. Version 1 of this project stopped here.",
    large=True,
))

st.markdown("---")
st.markdown("<h3>Step 2. Would random places do the same?</h3>", unsafe_allow_html=True)
card(card_body(
    "This is the test that matters. I drew 1,000 random sets of 17 places from the same street network and "
    f"ran the same comparison. <strong>{pct(A['share_null_d_positive'])}</strong> of the random sets show the same "
    f"pattern, and <strong>{pct(A['share_null_d_ge_observed'])}</strong> do at least as well as the real sites. "
    "Streets without access are mostly at the thinly built edge of the city, so almost any set of places inside "
    "the built-up area looks close to good access. The real sites do worse than the average random set.",
    large=True,
))
img = os.path.join(PROJECT_ROOT, "outputs", RESULTS_DIR, "null_model.png")
if os.path.exists(img):
    st.image(img, use_container_width=True,
             caption="Cohen's d for 1,000 random site sets (bars) and for the real historical sites (line)")

st.markdown("---")
st.markdown("<h3>Step 3. Count people, not street points</h3>", unsafe_allow_html=True)
c1, c2 = st.columns(2)
with c1:
    stat_card("Residents without access", f"{P['points_only']['pct_residents_without_access']:.1f}%",
              "point-mapped services only")
with c2:
    stat_card("Residents without access", f"{P['all_services']['pct_residents_without_access']:.1f}%",
              "all mapped services (incl. hospitals, parks, schools)")
card(card_body(
    "With the Zensus 2022 100 m population grid I compared the real sites with random places where people "
    "live. Random sets do at least as well "
    f"{pct(P['points_only']['share_null_d_ge_observed'])} of the time with point services and "
    f"{pct(P['all_services']['share_null_d_ge_observed'])} with all services. Neither passes the 95% line I set "
    "before this step. With only 17 sites the test cannot rule out a moderate effect, but it does not show a "
    "mining-specific one.",
    large=True,
))
img = os.path.join(PROJECT_ROOT, "outputs", RESULTS_DIR, "null_model_population.png")
if os.path.exists(img):
    st.image(img, use_container_width=True, caption="The same test for residents, both cities")

st.markdown("---")
st.markdown("<h3>What it means</h3>", unsafe_allow_html=True)
card(
    kicker("My answer to the research question")
    + card_body(
        "With the test I set in advance, the old coal-mining sites are <strong>not</strong> linked to walking "
        "access beyond what the general shape of the city explains. The difference in Step 1 is real, but it "
        "is not about mining. What does mark the gaps, in part, is when an area was built. Residents of areas "
        "built up after 1975 lack access more often, but most residents without access still live in older "
        "areas. See <strong>Robustness: Both Cities &amp; Settlement Age</strong>.",
        large=True,
    ),
    dark=True,
)

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE v2.2 · numbers read from outputs/robustness_buffer2km/*.json "
               "(walking network and services extended 2 km beyond the city boundary)")
