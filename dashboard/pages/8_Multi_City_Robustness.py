import json
import os
import sys

import streamlit as st

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, footer_caption, card, kicker, card_body

apply_custom_style()

page_header("🧪", "ROBUSTNESS: BOTH CITIES & SETTLEMENT AGE", "Every Check, Both Cities, One Rule Set in Advance")


def load(name):
    with open(os.path.join(PROJECT_ROOT, "outputs", RESULTS_DIR, name), encoding="utf-8") as f:
        return json.load(f)


# v2.2 main results (corrected site layer): walking network and services extended 2 km beyond the city boundary
RESULTS_DIR = "robustness_buffer2km"


rob, pop, age = load("robustness_results.json"), load("population_results.json"), load("settlement_age_results.json")
brk = load("residents_breakdown_results.json")


def pct(x):
    return f"{100 * x:.1f}%"


st.markdown("---")
card(card_body(
    "<strong>My decision rule.</strong> I wrote it down before I ran the population and settlement-age steps. "
    "I accept the legacy idea for a city only if the real sites beat at least 95% of random site sets with both "
    "service definitions <strong>and</strong> for residents. If not, I report the result as general urban form. "
    "Essen, a second Ruhr city about 15 km west of Bochum, gets exactly the same test.",
    large=True,
))

st.markdown("<h3>How often random site sets do at least as well as the real sites</h3>", unsafe_allow_html=True)
rows = []
for city in ("bochum", "essen"):
    r, p = rob[city], pop[city]
    rows.append({
        "City": city.capitalize(),
        "Street points, point services": pct(r["A_null_model"]["share_null_d_ge_observed"]),
        "Street points, all services": pct(r["C_service_definition"]["all_features"]["share_null_d_ge_observed"]),
        "Residents, point services": pct(p["points_only"]["share_null_d_ge_observed"]),
        "Residents, all services": pct(p["all_services"]["share_null_d_ge_observed"]),
    })
st.table(rows)
st.caption("A share below 5% would mean the real sites beat 95% of random sets. No cell is below 5%. "
           "Under my rule, the result in both cities is general urban form.")

st.markdown("---")
st.markdown("<h3>Where the gaps are: settlement age from GHSL satellite data</h3>", unsafe_allow_html=True)
img = os.path.join(PROJECT_ROOT, "outputs", RESULTS_DIR, "settlement_age.png")
if os.path.exists(img):
    st.image(img, use_container_width=True)
card(card_body(
    "I used the GHSL built-up surface for 1975 and 2020, made from Landsat and Sentinel-2, to mark each populated "
    "100 m cell as built up before or after 1975. In both cities and with both service definitions, residents of "
    f"post-1975 areas (Bochum {age['bochum']['pct_residents_in_post1975_cells']:.1f}%, "
    f"Essen {age['essen']['pct_residents_in_post1975_cells']:.1f}% of residents) are two to nine times more "
    "likely to lack 15-minute access. But most people live in older areas, so in three of the four cases most "
    "residents without access still live there. With all services, "
    f"{brk['bochum']['all_services']['pct_of_them_in_pre1975_cells']:.0f}% of them in Bochum and "
    f"{brk['essen']['all_services']['pct_of_them_in_pre1975_cells']:.0f}% in Essen live in older areas.",
    large=True,
))

st.markdown("---")
st.markdown("<h3>Other checks</h3>", unsafe_allow_html=True)
b, e = rob["bochum"]["B_urban_form"], rob["essen"]["B_urban_form"]
card(card_body(
    f"<strong>Shape of the city.</strong> When I add distance to the city boundary and street density, random "
    f"site sets reach the real coefficient {pct(b['share_null_coef_full_le_observed'])} of the time in Bochum and "
    f"{pct(e['share_null_coef_full_le_observed'])} in Essen.<br>"
    f"<strong>2 km grid bootstrap.</strong> The 95% interval for the plain distance difference is "
    f"{b['grid_bootstrap_ci95_m'][0]:,.0f} to {b['grid_bootstrap_ci95_m'][1]:,.0f} m in Bochum and "
    f"{e['grid_bootstrap_ci95_m'][0]:,.0f} to {e['grid_bootstrap_ci95_m'][1]:,.0f} m in Essen. Both include zero.<br>"
    f"<strong>Leaving out one site.</strong> d moves between {b['leave_one_site_out_d_min']:.3f} and "
    f"{b['leave_one_site_out_d_max']:.3f} in Bochum and between {e['leave_one_site_out_d_min']:.3f} and "
    f"{e['leave_one_site_out_d_max']:.3f} in Essen, where one site carries most of the effect."
))
img = os.path.join(PROJECT_ROOT, "outputs", "plots", "threshold_sensitivity_comparison.png")
if os.path.exists(img):
    with st.expander("Version 1 check: 10, 15 and 20 minutes (plain comparison, old site layer)"):
        st.image(img, use_container_width=True)
        st.caption("The plain pattern holds at all three thresholds, but the random-place test above shows it "
                   "is not specific to the mining sites.")

st.markdown("---")
card(
    kicker("Bottom line")
    + card_body(
        "Neither Bochum nor Essen supports the legacy idea under the rule I set in advance. The gaps in walking "
        "access are small and sit mostly near the city edge. They are more common in areas built up after 1975, "
        "but most of the people affected live in older areas.",
        large=True,
    ),
    dark=True,
)
st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE v2.2 · numbers read from outputs/robustness_buffer2km/*.json "
               "(walking network and services extended 2 km beyond the city boundary)")
