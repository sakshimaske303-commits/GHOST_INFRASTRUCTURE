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
    "Does 19th-Century Coal-Mining Geography Still Shape Who Can Walk to Everyday Services? A Null-Model Test in Bochum and Essen",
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

col1, col2, col3, col4 = st.columns(4)
with col1:
    stat_card("Study City", "Bochum", "Ruhr Valley, Germany")
with col2:
    stat_card("Historical Sites", "17", "13 mines + 4 colonies")
with col3:
    stat_card("Network Nodes", "69,393", "OSMnx street network")
with col4:
    stat_card("Residents Without Access", "1.6%", "Bochum, all services (Zensus 2022)")

st.markdown("---")

card(
    kicker("Why This Matters")
    + card_body(
        "People often say that a city's industrial past still decides which neighbourhoods are well served. "
        "I tested that for walking access in two Ruhr cities, Bochum and Essen. I compared the old mine and "
        "colony sites with random places in the same city, counted residents and not only street points, and "
        "dated each area with satellite data. The mining sites do not stand out. The gaps that exist are small, "
        "they sit mostly near the city edge, and they are more common in areas built up after 1975.",
        large=True,
    ),
    dark=True,
)

st.markdown("---")

col_left, col_right = st.columns([1.1, 1])

with col_left:
    st.markdown("<h3>What Is Ghost Infrastructure?</h3>", unsafe_allow_html=True)
    lead(
        "Bochum grew around <strong>coal mines and steel works</strong>. Railways, roads and housing "
        "colonies for miners (Zechensiedlungen) were laid out to serve them in the 19th and early 20th century."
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
            "My first comparison said that places near the old mines have "
            "<span class='gi-highlight'>better</span> access today. Then I drew 1,000 random sets of places "
            "in the same city, and they did just as well. Version 1 of this project reported the first result. "
            "Version 2 tests it, and this page shows what is left.",
            large=True,
        ),
        dark=True,
    )

st.markdown("---")

st.markdown("<h3>Three Findings</h3>", unsafe_allow_html=True)

f1, f2, f3 = st.columns(3)
with f1:
    card(
        kicker("Finding 1") + card_title("No Mining-Specific Legacy")
        + card_body(
            "The old mine and colony sites do not beat random places in either city, for street points or "
            "for residents."
        )
    )
with f2:
    card(
        kicker("Finding 2") + card_title("Gaps Are Small for People")
        + card_body(
            "Counting all mapped services, 1.6% of Bochum's and 0.62% of Essen's residents "
            "lack 15-minute walking access (Zensus 2022)."
        )
    )
with f3:
    card(
        kicker("Finding 3") + card_title("Newer Areas Lag Behind")
        + card_body(
            "Residents of areas built up after 1975 (GHSL satellite data) are two to nine times more likely "
            "to lack access. But most residents without access still live in older areas."
        )
    )

st.markdown("---")

st.markdown("<h3>Explore the Research</h3>", unsafe_allow_html=True)

nav_items = [
    ("Study Design", "Why Bochum, the question and the three steps"),
    ("Theoretical Foundations", "Background on how mining changed the Ruhr landscape"),
    ("Historical Geography", "13 mines, 4 worker colonies"),
    ("Accessibility Analysis", "The 15-minute network model"),
    ("The Finding", "Plain comparison, random places, residents"),
    ("Explore Trends", "Pick your own distance"),
    ("Interactive Maps", "Maps of the historical sites and walking access"),
    ("Methodology & Data", "Sources, checks and limits"),
    ("Robustness: Both Cities & Settlement Age", "Essen, urban form, GHSL settlement age"),
]

cols = st.columns(3)
for i, (title, desc) in enumerate(nav_items):
    with cols[i % 3]:
        nav_card(title, desc)

st.markdown("---")

st.markdown("<h3>Full Project Documentation</h3>", unsafe_allow_html=True)
lead("The research paper, executive summary, development log, site audit and declarations of the current version, on GitHub.")

_docs = [
    ("Research Paper", "GI_Research_Paper.md"),
    ("Executive Summary", "GI_Executive_Summary.md"),
    ("Development Log", "GI_Development_Log.md"),
    ("Site Audit", "data/historical_maps/SITE_AUDIT.md"),
    ("Declarations", "GI_Declarations.pdf"),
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
