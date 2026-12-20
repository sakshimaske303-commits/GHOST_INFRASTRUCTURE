import json
import os
import sys

import streamlit as st

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, footer_caption, card, kicker, card_body

apply_custom_style()

page_header("🧪", "ROBUSTNESS: BOTH CITIES & SETTLEMENT AGE", "Every Check, Both Cities, One Plan Set in Advance")

with open(os.path.join(PROJECT_ROOT, "outputs", "v23", "results_v23.json"), encoding="utf-8") as f:
    RES = json.load(f)


def reach(t, null):
    x = t[f"rd_{null}"]
    return f"{100 * min(x['share_null_le_observed'], x['share_null_ge_observed']):.1f}%"


st.markdown("---")
card(card_body(
    "<strong>My decision rule.</strong> I wrote it down before I downloaded the new data. I accept the legacy idea "
    "for a city only if the difference between residents near the sites and everyone else is outside the middle "
    "95% of both random tests, so if random sets reach it less than 2.5% of the time in both. The collieries and "
    "the colonies are also tested alone, but the headline uses all sites together.",
    large=True,
))

st.markdown("<h3>All sites, collieries and colonies</h3>", unsafe_allow_html=True)
rows = []
for city in ("bochum", "essen"):
    for layer, label in (("combined", "All sites"), ("collieries", "Collieries"), ("colonies", "Colonies")):
        t = RES[city][f"test_{layer}"]
        rows.append({"City": city.capitalize(), "Sites": f"{label} ({t['n_sites']})",
                     "Without full access, near": f"{t['pct_without_full_near']:.1f}%",
                     "Without full access, elsewhere": f"{t['pct_without_full_elsewhere']:.1f}%",
                     "Difference (points)": f"{t['risk_difference_pp']:+.1f}",
                     "Random places reach it": reach(t, "iid"), "Moved clusters reach it": reach(t, "cluster"),
                     "Rule met": "Yes" if (t["H1_supported"] if layer == "combined" else
                                          (t["rd_iid"]["unusual"] and t["rd_cluster"]["unusual"])) else "No"})
st.table(rows)
st.caption("Near means within 750 m of a site. 'Reach it' is the share of 1,000 random site sets with a difference at "
           "least as high, or at least as low, as the real one, whichever is smaller.")

st.markdown("---")
st.markdown("<h3>What size of difference can the test see?</h3>", unsafe_allow_html=True)
pb, pe = RES["bochum"]["power_combined"], RES["essen"]["power_combined"]
st.table([{"True difference": k, "Bochum": f"{100 * pb[k]['power']:.0f}%", "Essen": f"{100 * pe[k]['power']:.0f}%"}
          for k in ("2pp", "5pp", "10pp", "15pp")])
card(card_body(
    "I made outcomes where I knew the true difference, 200 for each size, and checked how often my rule found it. "
    "The test sees a difference of 10 points every time and one of 5 points never. All the planted differences make "
    "access near the sites worse, so the test only covers that direction. Bochum's result rules out a gap of 10 "
    "points or more toward worse access near the sites. It does not rule out a smaller gap, or better access near "
    "the sites, because the random differences reach down to about -23 points. The first version of this check had "
    "a bug, which I fixed before writing anything up (development log, Entry 23)."
))

st.markdown("---")
st.markdown("<h3>Where the gaps are: settlement age from GHSL satellite data</h3>", unsafe_allow_html=True)
sb, se = RES["bochum"]["settlement_age"], RES["essen"]["settlement_age"]
card(card_body(
    "I used the GHSL built-up surface for 1975 and 2020, made from Landsat and Sentinel-2. A 100 m cell counts as "
    "post-1975 if most of its built-up surface today was added after 1975. In those areas "
    f"{sb['pct_without_full_post1975']:.1f}% of Bochum's residents lack full access, against "
    f"{sb['pct_without_full_pre1975']:.1f}% in older areas. In Essen it is {se['pct_without_full_post1975']:.1f}% against "
    f"{se['pct_without_full_pre1975']:.1f}%. But most people live in older areas, so "
    f"{sb['pct_of_residents_without_full_in_pre1975_cells']:.0f}% of the residents without full access in Bochum and "
    f"{se['pct_of_residents_without_full_in_pre1975_cells']:.0f}% in Essen live there.",
    large=True,
))

st.markdown("---")
st.markdown("<h3>Checks after an independent review (exploratory)</h3>", unsafe_allow_html=True)
_rv_path = os.path.join(PROJECT_ROOT, "outputs", "v23", "exploratory_review_checks.json")
if os.path.exists(_rv_path):
    with open(_rv_path, encoding="utf-8") as f:
        RV = json.load(f)
    _setups = [("Main result, six needs, 750 m", lambda c: RV[c]["six_needs_750m"]),
               ("Five needs, doctors left out", lambda c: RV[c]["five_needs_no_doctor_750m"]),
               ("Zone of 500 m", lambda c: RV[c]["zone_sizes"]["500m"]),
               ("Zone of 1,000 m", lambda c: RV[c]["zone_sizes"]["1000m"]),
               ("Zone of 1,250 m", lambda c: RV[c]["zone_sizes"]["1250m"]),
               ("Rule-only collieries and the colonies", lambda c: RV[c]["rule_only_sites_750m"])]
    st.table([{"Set-up": name,
               "Bochum, difference": f"{g('bochum')['difference_pp']:+.1f}",
               "Bochum, random places / clusters reach it": f"{g('bochum')['reach_iid_pct']:.1f}% / {g('bochum')['reach_cluster_pct']:.1f}%",
               "Essen, difference": f"{g('essen')['difference_pp']:+.1f}",
               "Essen, random places / clusters reach it": f"{g('essen')['reach_iid_pct']:.1f}% / {g('essen')['reach_cluster_pct']:.1f}%"}
              for name, g in _setups])
    card(card_body(
        f"OpenStreetMap holds {RV['bochum']['services_per_10000_residents']['doctor']:.1f} doctors per 10,000 residents in Bochum "
        f"and {RV['essen']['services_per_10000_residents']['doctor']:.1f} in Essen, so doctors look under-mapped in Essen. "
        "Without doctors the Essen gap no longer passes the rule. It holds for zones of 500 and 1,000 m, weakens at 1,250 m, "
        "and holds when I leave out the collieries I added by reading the articles. With north-south position in the model "
        f"the Essen odds ratio is {RV['essen']['odds_ratio_near']['+ north-south position']:.2f}. The random sites come from "
        f"populated cells, but {RV['essen']['site_vs_cells']['pct_sites_more_than_100m_from_a_populated_cell']:.0f}% of the "
        "Essen sites lie more than 100 m from one. I ran these checks after seeing the results (Entry 24)."
    ))

st.markdown("---")
st.markdown("<h3>Other checks</h3>", unsafe_allow_html=True)
ub, ue = RES["bochum"]["urban_form_model"], RES["essen"]["urban_form_model"]
db, de = RES["bochum"]["test_combined"]["d_iid"], RES["essen"]["test_combined"]["d_iid"]
card(card_body(
    f"<strong>Distance instead of near-or-not.</strong> The weighted Cohen's d of the distance to the nearest site is "
    f"{RES['bochum']['test_combined']['weighted_d']:.3f} in Bochum and {RES['essen']['test_combined']['weighted_d']:.3f} in Essen, "
    f"and random sets reach it {100 * min(db['share_null_le_observed'], db['share_null_ge_observed']):.1f}% and "
    f"{100 * min(de['share_null_le_observed'], de['share_null_ge_observed']):.1f}% of the time.<br>"
    "<strong>Shape of the city.</strong> In a model with distance to the nearest site, distance to the centre and "
    f"density, random sets give a coefficient at least as low {100 * ub['share_null_le_observed']:.1f}% of the time in Bochum "
    f"and {100 * ue['share_null_le_observed']:.1f}% in Essen.<br>"
    "So the Essen result shows up only as a near-or-not contrast, not as a steady change with distance."
))
img = os.path.join(PROJECT_ROOT, "outputs", "plots", "threshold_sensitivity_comparison.png")
if os.path.exists(img):
    with st.expander("Version 1 check: 10, 15 and 20 minutes (plain comparison, old site layer and old measure)"):
        st.image(img, width="stretch")
        st.caption("Kept for the record. It uses the version 1 sites and the any-one-service measure.")

st.markdown("---")
card(
    kicker("Bottom line")
    + card_body(
        "Bochum does not support the legacy idea under the rule I set in advance. Essen does, mostly through doctors "
        "and only for the collieries, and the difference is just above what the test can see. In both cities about a "
        "third of residents miss at least one everyday need, more often in areas built up after 1975, but most of "
        "the people affected live in older areas.",
        large=True,
    ),
    dark=True,
)
st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE v2.3 · numbers read from outputs/v23/results_v23.json")
