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
            st.image(path, caption=caption, use_container_width=True)
        else:
            st.caption(f"Screenshot not added yet. Save it as `outputs/proof_screenshots/{filename}`.")

st.markdown("<h3>Data Sources</h3>", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    card(
        kicker("Historical Data")
        + card_body(
            "Coal mines: German Wikipedia articles (after Huske 2006), RVR Route Industriekultur<br>"
            "Worker colonies: monument list of the City of Bochum, RVR Route Industriekultur<br>"
            "Every site checked in v2.2 (data/historical_maps/SITE_AUDIT.md)<br>"
            "City boundary: GADM v4.1"
        )
    )
with col2:
    card(
        kicker("Modern Data")
        + card_body(
            "Street network: OpenStreetMap via OSMnx<br>"
            "Essential services: OpenStreetMap, 8 categories<br>"
            "City networks: Bochum 69,393 street points and 169,668 edges, Essen 72,027 and 188,198<br>"
            "Since v2.1 the network and services run 2 km past each city boundary "
            "(Bochum 112,977 points and 1,435 service features, Essen 103,877 and 1,913)<br>"
            "Residents: Zensus 2022 100 m grid. Settlement age: GHSL, 1975 and 2020"
        )
    )
    mc1, mc2 = st.columns([0.87, 0.13])
    with mc2:
        proof_popover("01_bochum_accessibility_qgis.png", "Bochum's 15-minute access in QGIS (green: within 15 minutes, red: not), with the service points. This is the present-day layer the historical sites are compared with.")

st.markdown("---")

st.markdown("<h3>Essen, the Second City</h3>", unsafe_allow_html=True)
card(card_body(
    "For Essen I took 4 coal mines and 4 worker colonies from <strong>KuLaDig</strong> "
    "(Kultur.Landschaft.Digital, the cultural-heritage database of North Rhine-Westphalia) and German "
    "Wikipedia. KuLaDig gives exact coordinates for heritage-listed buildings. I checked that all 8 points "
    "lie inside Essen's boundary. Two of the mines had several shaft sites, and I have not yet checked those "
    "two points against their cited records. More on the Robustness page and in the paper (Section 3.2).",
    large=True,
))

st.markdown("---")

st.markdown("<h3>What I Checked Along the Way</h3>", unsafe_allow_html=True)

with st.expander("**Mines and colonies are two separate layers**"):
    st.markdown("""
    A Zeche (mine) and a Siedlung (colony) are different things. One is a place of work, the other
    is housing for the workers. So I kept them as two separate datasets. I left out the Stahlhausen
    colony, because it was built for the steel works of the Bochumer Verein, not for a coal mine.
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
        longer use it as evidence. I handle spatial dependence with a 2 km grid bootstrap and, above all,
        the random-place test (`robustness_v2.py`).
        """)
with lcb:
    st.markdown("<div style='margin-top: 0.5rem;'></div>", unsafe_allow_html=True)
    proof_popover("05_spatial_clustering_lisa_vscode.png", "spatial_clustering_lisa.py in VS Code, the Local Moran's I script from version 1.")

st.markdown("---")

st.markdown("<h3>Limits</h3>", unsafe_allow_html=True)

card(card_body(
    "Each historical site is a single point. I did not map the full area of the mines and colonies. "
    "The 13 mines and 4 colonies in Bochum are the large, well-documented ones, not the full list of "
    "about 287 collieries in the city's history, most of them small. The old railways and roads were in my "
    "first plan, but I have not mapped them yet. In the access measure every type of service counts the "
    "same, and I have no data on income, age or car ownership. So these are descriptive associations, not "
    "causal effects. Essen has only 8 sites, and leaving out one of them changes its result a lot (see the "
    "Robustness page). The paper lists the full limits and future work.",
    large=True,
))

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE · historical GIS and spatial statistics")
