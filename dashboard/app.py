import streamlit as st
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)
sys.path.append(BASE_DIR)
from styles import (
    apply_custom_style, page_header, lead,
    card, kicker, card_title, card_body, stat_card, nav_card,
    PALETTE,
)

st.set_page_config(
    page_title="GHOST INFRASTRUCTURE",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_custom_style()

GITHUB_URL = "https://github.com/sakshimaske303-commits/GHOST_INFRASTRUCTURE"

page_header(
    "🏭", "GHOST INFRASTRUCTURE",
    "Are Early 20th-Century Coal-Mining Sites Linked to Who Can Walk to Everyday Services? A Null-Model Test in Bochum and Essen",
)

st.markdown(
    f"""
    <style>
        .doi-badge-link {{ text-decoration:none; }}
        .doi-badge-card {{ transition: transform 0.18s ease, box-shadow 0.18s ease, filter 0.18s ease; cursor: pointer; }}
        .doi-badge-link:hover .doi-badge-card {{ transform: translateY(-3px) scale(1.02); box-shadow: 0 10px 32px rgba(255, 242, 186, 0.6); filter: brightness(1.08); }}
    </style>
    <div style="display:flex; justify-content:center; flex-wrap:wrap; gap:16px; margin: 10px 0 18px 0;">
        <a href="https://eartharxiv.org/repository/view/14809/" target="_blank" class="doi-badge-link" style="text-decoration:none;">
            <div class="doi-badge-card" style="
                display:flex; align-items:center; gap:18px;
                background: linear-gradient(145deg, {PALETTE['bg_sidebar']}, {PALETTE['bg_main']});
                border: 2px solid {PALETTE['accent']};
                border-radius: 14px;
                padding: 16px 32px;
                box-shadow: 0 4px 20px rgba(255, 242, 186, 0.35);
            ">
                <div style="text-align:left;">
                    <div style="color:#E4D28C; font-family:'Bitter',serif; font-weight:800; font-size:1.05rem; letter-spacing:0.4px; display:flex; align-items:center; gap:8px;">
                        <span>PREPRINT ON EARTHARXIV</span>
                        <span style="opacity:0.8; font-size:0.95rem;">↗</span>
                    </div>
                    <div style="color:{PALETTE['text_primary']}; font-family:'Bitter',serif; font-weight:900; font-size:1.35rem; margin-top:2px;">
                        Read the preprint
                    </div>
                </div>
            </div>
        </a>
        <a href="https://doi.org/10.5281/zenodo.21761320" target="_blank" class="doi-badge-link" style="text-decoration:none;">
            <div class="doi-badge-card" style="
                display:flex; align-items:center; gap:18px;
                background: linear-gradient(145deg, {PALETTE['bg_sidebar']}, {PALETTE['bg_main']});
                border: 2px solid {PALETTE['accent']};
                border-radius: 14px;
                padding: 16px 32px;
                box-shadow: 0 4px 20px rgba(255, 242, 186, 0.35);
            ">
                <div style="text-align:left;">
                    <div style="color:#E4D28C; font-family:'Bitter',serif; font-weight:800; font-size:1.05rem; letter-spacing:0.4px; display:flex; align-items:center; gap:8px;">
                        <span>ARCHIVED &amp; CITABLE ON ZENODO</span>
                        <span style="opacity:0.8; font-size:0.95rem;">↗</span>
                    </div>
                    <div style="color:{PALETTE['text_primary']}; font-family:'Bitter',serif; font-weight:900; font-size:1.35rem; margin-top:2px;">
                        DOI: 10.5281/zenodo.21761320
                    </div>
                </div>
            </div>
        </a>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("---")

import json
with open(os.path.join(ROOT_DIR, "outputs", "v23", "results_v23.json"), encoding="utf-8") as _f:
    RES = json.load(_f)
B, E = RES["bochum"], RES["essen"]

col1, col2, col3, col4 = st.columns(4)
with col1:
    stat_card("Study Cities", "Bochum + Essen", "Ruhr, Germany")
with col2:
    stat_card("Historical Sites", f"{B['test_combined']['n_sites']} + {E['test_combined']['n_sites']}",
              "chosen by a written rule")
with col3:
    stat_card("Residents", f"{(B['n_residents'] + E['n_residents']) / 1e6:.2f} M", "Zensus 2022, 100 m grid")
with col4:
    stat_card("Without Full Access", f"{B['pct_residents_without_full_access']:.1f}% / {E['pct_residents_without_full_access']:.1f}%",
              "Bochum / Essen, all six needs")

st.markdown("---")

card(
    kicker("Why This Matters")
    + card_body(
        "People often say that a city's industrial past still decides which neighbourhoods are well served. "
        "I tested that for walking access in two Ruhr cities, Bochum and Essen. A resident has full access if a "
        "food shop, a doctor, a pharmacy, a school, a kindergarten and a park are all within a 15-minute walk. "
        "About a third of residents in both cities miss at least one of them. In Bochum, residents near the old "
        "mining sites lack full access as often as everyone else. In Essen they lack it more often, mostly because "
        "fewer mapped doctors are within walking distance of the old collieries. OpenStreetMap shows about half as "
        "many doctors per resident in Essen as in Bochum, so part of this gap may come from the map.",
        large=True,
    ),
    dark=True,
)

st.markdown("---")

col_left, col_right = st.columns([1.1, 1])

with col_left:
    st.markdown("<h3>What Is Ghost Infrastructure?</h3>", unsafe_allow_html=True)
    lead(
        "Bochum and Essen grew around <strong>coal mines</strong>. Railways, roads and housing colonies for "
        "miners (Zechensiedlungen) were laid out to serve them in the 19th and early 20th century."
    )
    lead(
        "The last colliery in today's Bochum closed in 1974. I wanted to know if, half a century later, this "
        "old industrial map still shows up in who can walk to a shop, a school or a doctor within "
        "<strong>15 minutes</strong>."
    )

with col_right:
    card(
        kicker("What Changed My Mind")
        + card_body(
            "Version 1 said that places near the old mines have better access. Version 2 tested that against "
            "random places and it did not hold. Then a second review showed that my access measure was too easy, "
            "since one park was enough, and that my site list had no rule. In version 2.3 I fixed both before "
            "looking at any new result. The answer changed for Essen.",
            large=True,
        ),
        dark=True,
    )

st.markdown("---")

st.markdown("<h3>Three Findings</h3>", unsafe_allow_html=True)

f1, f2, f3 = st.columns(3)
with f1:
    card(
        kicker("Finding 1") + card_title("A Third Miss Something")
        + card_body(
            f"{B['pct_residents_without_full_access']:.1f}% of Bochum's and {E['pct_residents_without_full_access']:.1f}% "
            "of Essen's residents cannot reach all six everyday needs within 15 minutes. Most of them miss one or two."
        )
    )
with f2:
    card(
        kicker("Finding 2") + card_title("A Gap in Essen, Not in Bochum")
        + card_body(
            f"Near the old sites in Bochum, {B['test_combined']['pct_without_full_near']:.1f}% lack full access, against "
            f"{B['test_combined']['pct_without_full_elsewhere']:.1f}% elsewhere. In Essen it is "
            f"{E['test_combined']['pct_without_full_near']:.1f}% against {E['test_combined']['pct_without_full_elsewhere']:.1f}%, "
            "which passes the test I fixed in advance. The Essen gap is mostly doctors, and doctors look "
            "under-mapped in Essen."
        )
    )
with f3:
    card(
        kicker("Finding 3") + card_title("Newer Areas Lag Behind")
        + card_body(
            f"In areas built up mostly after 1975 (GHSL satellite data), {B['settlement_age']['pct_without_full_post1975']:.1f}% "
            f"of Bochum's residents lack full access, against {B['settlement_age']['pct_without_full_pre1975']:.1f}% in older areas. "
            "But most residents without full access still live in older areas."
        )
    )

st.markdown("---")

st.markdown("<h3>Explore the Research</h3>", unsafe_allow_html=True)

nav_items = [
    ("Study Design", "Why Bochum, the question and the three steps"),
    ("Theoretical Foundations", "Background on how mining changed the Ruhr landscape"),
    ("Historical Geography", "The site rule, collieries and colonies"),
    ("Accessibility Analysis", "Six everyday needs, 15 minutes"),
    ("The Finding", "Residents near the sites against random sites"),
    ("Explore Trends", "Pick your own distance"),
    ("Interactive Maps", "Maps of the historical sites and walking access"),
    ("Methodology & Data", "Sources, checks and limits"),
    ("Robustness: Both Cities & Settlement Age", "Collieries and colonies, power, settlement age"),
]

cols = st.columns(3)
for i, (title, desc) in enumerate(nav_items):
    with cols[i % 3]:
        nav_card(title, desc)

st.markdown("---")

st.markdown("<h3>Full Project Documentation</h3>", unsafe_allow_html=True)
lead("The research paper, executive summary, development log, site decisions and declarations of the current version, on GitHub.")

_docs = [
    ("Research Paper", "docs/GI_Research_Paper.pdf"),
    ("Executive Summary", "docs/GI_Executive_Summary.pdf"),
    ("Development Log", "docs/GI_Development_Log.pdf"),
    ("Site Decisions", "data/sites_v23/colliery_decisions.csv"),
    ("Declarations", "docs/GI_Declarations.pdf"),
]
_cols = st.columns(len(_docs))
for _col, (_label, _path) in zip(_cols, _docs):
    with _col:
        st.markdown(f'<a href="{GITHUB_URL}/blob/main/{_path}" target="_blank" class="gi-pill-btn">{_label}</a>',
                    unsafe_allow_html=True)

st.markdown("---")

# ============================================================
# FOOTER — NAME + GITHUB LINK
# ============================================================
card(f"""
    <div style="text-align:center;">
        {kicker("Developed by")}
        <p style="font-family:'Bitter',serif; font-weight:900; font-size:2rem; margin:0 0 6px 0;">SAKSHI D. MASKE</p>
        <p style="font-weight:700; font-size:0.95rem; margin:0 0 16px 0;">Independent Geospatial Researcher</p>
        <a href="{GITHUB_URL}" target="_blank" class="gi-pill-btn">View on GitHub</a>
    </div>
""")
