import json
import os
import sys

import streamlit as st

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, footer_caption, card, kicker, stat_card, card_body

apply_custom_style()

page_header("📊", "THE FINDING", "Residents Near the Old Sites, Tested Against Random Sites")


def load(name):
    with open(os.path.join(PROJECT_ROOT, "outputs", "v23", name), encoding="utf-8") as f:
        return json.load(f)


RES, EXP = load("results_v23.json"), load("exploratory_adjusted_near.json")
tb, te = RES["bochum"]["test_combined"], RES["essen"]["test_combined"]


def reach(t, null):
    x = t[f"rd_{null}"]
    return 100 * min(x["share_null_le_observed"], x["share_null_ge_observed"])


st.markdown("---")
st.markdown("<h3>Step 1. Near the sites and elsewhere</h3>", unsafe_allow_html=True)
c1, c2 = st.columns(2)
with c1:
    stat_card("Bochum, without full access", f"{tb['pct_without_full_near']:.1f}% vs {tb['pct_without_full_elsewhere']:.1f}%",
              "within 750 m of a site vs elsewhere")
with c2:
    stat_card("Essen, without full access", f"{te['pct_without_full_near']:.1f}% vs {te['pct_without_full_elsewhere']:.1f}%",
              "within 750 m of a site vs elsewhere")
card(card_body(
    f"In Bochum the difference is {tb['risk_difference_pp']:+.1f} points, so living near an old site makes no "
    f"difference. In Essen it is {te['risk_difference_pp']:+.1f} points. On its own that could still be chance, "
    "or something any set of places would show. So the next step is the real test.",
    large=True,
))

st.markdown("---")
st.markdown("<h3>Step 2. Would random sites do the same?</h3>", unsafe_allow_html=True)
card(card_body(
    "I made 1,000 random site sets in two ways. In the first, I placed the same number of sites one by one in "
    "populated cells. In the second, I kept the real clusters of sites and moved each cluster as a whole to a "
    "random place in the city. For each set I worked out the same difference. My rule, written down before I "
    "downloaded any new data, was that the real value has to be outside the middle 95% of both.<br><br>"
    f"<strong>Bochum.</strong> Random sets reach the real value {reach(tb, 'iid'):.1f}% and {reach(tb, 'cluster'):.1f}% "
    "of the time. Nothing unusual.<br>"
    f"<strong>Essen.</strong> Random sets reach it only {reach(te, 'iid'):.1f}% and {reach(te, 'cluster'):.1f}% of the time. "
    "The rule is met.",
    large=True,
))
img = os.path.join(PROJECT_ROOT, "outputs", "v23", "fig4_null_models_v23.png")
if os.path.exists(img):
    st.image(img, use_container_width=True, caption="The difference for the real sites (line) against 1,000 random site sets in each test")

st.markdown("---")
st.markdown("<h3>Step 3. What is behind the Essen result</h3>", unsafe_allow_html=True)
x = EXP["essen"]["combined"]
need = x["pct_lacking_each_need_near_vs_elsewhere"]
card(card_body(
    f"<strong>Not the centre, not density.</strong> I first thought the old collieries sit at the edge of the city. "
    f"I checked, and they do not. Residents near the sites live {x['km_to_centre_near']:.2f} km from the centre on "
    f"average, against {x['km_to_centre_elsewhere']:.2f} km for everyone else. With distance to the centre and local "
    f"density in the model, the odds ratio for living near a site goes from {x['odds_ratio_near_unadjusted']:.2f} to "
    f"{x['odds_ratio_near_adjusted']:.2f}. This check was not in my plan, so it counts as exploratory.<br>"
    f"<strong>Mostly doctors.</strong> {need['doctor'][0]:.1f}% of residents near the sites have no doctor within "
    f"15 minutes, against {need['doctor'][1]:.1f}% elsewhere. For food shops, schools and kindergartens, residents "
    "near the sites are actually better off.<br>"
    "<strong>Only the collieries.</strong> The six colonies alone show nothing.<br>"
    "<strong>A near-or-not contrast.</strong> The statistics that use distance to the nearest site, which were also "
    "in my plan, do not show it.",
    large=True,
))

st.markdown("---")
st.markdown("<h3>What it means</h3>", unsafe_allow_html=True)
p = RES["essen"]["power_combined"]
card(
    kicker("My answer to the research question")
    + card_body(
        "In Bochum the old mining sites are <strong>not</strong> linked to full access. In Essen they are, and the "
        "link does not come from the centre or from density. But it is narrow, it comes mostly from doctors, whose "
        "mapping I could not check, and it is only a description, not a cause. The test sees a difference of 10 "
        f"points {100 * p['10pp']['power']:.0f}% of the time and one of 5 points {100 * p['5pp']['power']:.0f}% of the "
        "time, so in Bochum a smaller link cannot be ruled out.",
        large=True,
    ),
    dark=True,
)

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE v2.3 · numbers read from outputs/v23/results_v23.json and exploratory_adjusted_near.json")
