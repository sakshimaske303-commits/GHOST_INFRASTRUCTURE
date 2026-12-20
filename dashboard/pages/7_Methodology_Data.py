import streamlit as st
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, footer_caption, card, kicker, card_body

apply_custom_style()

page_header("📖", "METHODOLOGY & DATA", "Where the Data Come From, What I Checked, and the Limits")
st.markdown("---")

# Proof-of-work popovers: small pulsing button next to a claim, reveals a screenshot on click.
# Missing PNG in outputs/proof_screenshots/ -> falls back to a "not added yet" note.
st.markdown(f"""
<style>
    div[data-testid="stPopover"] button {{
        animation: proof-blink 1.8s ease-in-out infinite;
        border: 3px solid #FFF2BA !important;
        width: 32px !important;
        height: 32px !important;
        border-radius: 50% !important;
        padding: 0 !important;
        min-height: unset !important;
        min-width: unset !important;
        display: flex !important;
        align-items: center !important;
        justify-content: center !important;
    }}
    div[data-testid="stPopover"] button p {{
        margin: 0 !important;
        font-size: 0.95rem !important;
        line-height: 1 !important;
    }}
    @keyframes proof-blink {{
        0%, 100% {{ box-shadow: 0 0 0px rgba(255, 242, 186, 0); }}
        50% {{ box-shadow: 0 0 12px rgba(255, 242, 186, 0.85); }}
    }}
</style>
""", unsafe_allow_html=True)

PROOF_DIR = os.path.join(PROJECT_ROOT, "outputs", "proof_screenshots")

def proof_popover(filename, caption):
    path = os.path.join(PROOF_DIR, filename)
    with st.popover("View"):
        if os.path.exists(path):
            st.image(path, caption=caption, width="stretch")
        else:
            st.caption(f"Screenshot not added yet. Save it as `outputs/proof_screenshots/{filename}`.")

st.markdown("<h3>Data Sources</h3>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    card(
        kicker("Historical Data")
        + card_body(
            "Collieries: Wikidata entries and German Wikipedia articles, chosen by a written rule<br>"
            "Colonies: the City of Bochum's monument list (open data) and Wikidata for Essen<br>"
            "Every decision with its reason and source in data/sites_v23/<br>"
            "City boundary: GADM v4.1"
        )
    )
with col2:
    card(
        kicker("Modern Data")
        + card_body(
            "Street network: OpenStreetMap via OSMnx<br>"
            "Everyday needs: food shop, doctor, pharmacy, school, kindergarten and park, from OpenStreetMap<br>"
            "The network and services run 2 km past each city boundary "
            "(112,977 street points around Bochum, 103,877 around Essen)<br>"
            "Residents: Zensus 2022 100 m grid. Settlement age: GHSL, 1975 and 2020"
        )
    )
    mc1, mc2 = st.columns([0.87, 0.13])
    with mc2:
        proof_popover("01_bochum_accessibility_qgis.png", "Bochum's 15-minute access in QGIS (green: within 15 minutes, red: not), with the service points. This is the present-day layer the historical sites are compared with.")

st.markdown("---")

st.markdown("<h3>Essen, the Second City</h3>", unsafe_allow_html=True)
card(card_body(
    "Essen gets exactly the same rule and the same tests as Bochum. The one difference is the colonies. Essen has "
    "no open monument layer that I could find, so there I used Wikidata settlements whose Wikipedia article says a "
    "colliery or mining company built them. In earlier versions two of the Essen points could not be checked. With "
    "the rule, every colliery point now comes from its own Wikipedia article.",
    large=True,
))

st.markdown("---")

st.markdown("<h3>What I Checked Along the Way</h3>", unsafe_allow_html=True)

with st.expander("**Version 2.3: a plan written down before the data**"):
    st.markdown("""
    A second review showed three problems. My access measure counted one park as access, my site list had no
    rule, and my random sites ignored how the real sites cluster. Before I downloaded any new data I wrote the
    whole v2.3 plan into the development log (Entry 21). Three parts could not be done as written, and I changed
    them after the download but before seeing any result (Entry 22). After the first run I found a bug in the power test, fixed it, and
    the main results stayed the same (Entry 23). I also ran the main script on my own laptop, and every number
    matched. An independent review then asked about doctor mapping, the zone size and the north of Essen. I ran
    those checks after seeing the results, so they are exploratory (Entry 24).
    """)

with st.expander("**Mines and colonies are two separate layers**"):
    st.markdown("""
    A Zeche (mine) and a Siedlung (colony) are different things. One is a place of work, the other
    is housing for the workers. So I keep them as two layers and test each one alone as well. I left out
    Stahlhausen, because the Bochumer Verein built it for its steel workers, not for a coal mine.
    """)

rfa, rfb = st.columns([0.94, 0.06])
with rfa:
    with st.expander("**The first result, and why I did not keep it**"):
        st.markdown("""
        My first test found that places near the old sites have better access today. In version 1 I
        checked one thing that could explain it, distance to the city centre, and kept the result.
        In version 2 I tested it properly, against 1,000 random sets of places, for residents from the
        Zensus 2022 grid, and with controls for the shape of the city. The effect is not specific to the
        mining sites. The Finding page shows the details.
        """)
with rfb:
    st.markdown("<div style='margin-top: 0.5rem;'></div>", unsafe_allow_html=True)
    proof_popover("02_test_confound_vscode.png", "test_confound.py in VS Code, my version 1 check of distance to the city centre. In version 2 the random-place test replaced it, and it shows the effect is not specific to the mining sites.")

vda, vdb = st.columns([0.94, 0.06])
with vda:
    with st.expander("**Twelve mines on the map, thirteen in the data**"):
        st.markdown("""
        On two maps I could count only 12 mines, but the data had 13. I checked the coordinates twice
        before assuming an error. All 13 were there. Mansfeld and Heinrich Gustav are about 1.7 km apart,
        so at the scale of the whole city their markers overlap.
        """)
with vdb:
    st.markdown("<div style='margin-top: 0.5rem;'></div>", unsafe_allow_html=True)
    proof_popover("03_verify_distances_vscode.png", "verify_distances.py in VS Code. The distance check shows Mansfeld and Heinrich Gustav are about 1.7 km apart, not a duplicate or a missing point.")

cra, crb = st.columns([0.94, 0.06])
with cra:
    with st.expander("**A map that showed a single dot**"):
        st.markdown("""
        An early overlay map showed one dot instead of the city. The reason was the coordinate system.
        I had saved the access layer in metres (UTM, EPSG:32632) for the distance work, while the
        historical layers were still in latitude and longitude (EPSG:4326). Putting all layers in the
        same system before plotting fixed it.
        """)
with crb:
    st.markdown("<div style='margin-top: 0.5rem;'></div>", unsafe_allow_html=True)
    proof_popover("04_map1_crs_fix_vscode.png", "map1_ghost_infrastructure.py in VS Code, with the .to_crs(\"EPSG:4326\") line that puts every layer in the same coordinate system before plotting.")

lca, lcb = st.columns([0.94, 0.06])
with lca:
    with st.expander("**Local Moran's I, and why I no longer use it as evidence**"):
        st.markdown("""
        My original plan named Local Moran's I as the way to test whether places without access cluster
        together. The t-test and regression answer a different question, whether the *distance* to the old
        sites differs between places with and without access. So in version 1 I also ran Local Moran's I
        (k = 8 nearest neighbours, 999 permutations, `libpysal` and `esda`), and 97.1% of the places without
        access were in Low-Low clusters. But access here is a yes-or-no variable built from service
        catchments that touch each other, so that clustering appears by construction. In version 2 I no
        longer use it as evidence. In version 2.3 I handle spatial dependence with the two random-site tests,
        one of which moves the real clusters of sites as a whole (`scripts/analysis/robustness_v23.py`).
        """)
with lcb:
    st.markdown("<div style='margin-top: 0.5rem;'></div>", unsafe_allow_html=True)
    proof_popover("05_spatial_clustering_lisa_vscode.png", "spatial_clustering_lisa.py in VS Code, the Local Moran's I script from version 1.")

st.markdown("---")

st.markdown("<h3>Limits</h3>", unsafe_allow_html=True)

card(card_body(
    "Each historical site is a single point, so a large colony counts the same as one house. The site rule depends "
    "on Wikidata and Wikipedia, and the two cities use different sources for colonies. Doctors drive the Essen result, "
    "and OpenStreetMap holds about half as many doctors per resident in Essen as in Bochum. I compared Essen only with "
    "the city-wide official count, not district by district, and schools were not checked. The random sites come from "
    "populated cells, while about a third of the real sites lie on former colliery land. The test can see a gap of 10 "
    "points toward worse access near the sites, but not one of 5, and not better access. Distances to the sites are "
    "straight lines, and the 750 m line is one choice. I have no "
    "data on income, age or car ownership. So these are descriptive associations, not causal effects. The paper "
    "lists the full limits and future work.",
    large=True,
))

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE v2.3 · historical GIS and spatial statistics")
