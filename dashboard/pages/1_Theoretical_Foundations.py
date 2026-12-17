import streamlit as st
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../dashboard
ROOT_DIR = os.path.dirname(BASE_DIR)                                     # repo root
sys.path.append(BASE_DIR)
from styles import apply_custom_style, page_header, lead, card, kicker, card_title, card_body, PALETTE

st.set_page_config(page_title="What Mining Leaves Behind · GHOST INFRASTRUCTURE", page_icon="⛏️", layout="wide")
apply_custom_style()

page_header(
    "⛏️", "WHAT MINING LEAVES BEHIND",
    "Background on how mining changed the Ruhr landscape. This is context, not a result I tested.",
)

st.markdown("---")

# ============================================================
# DIAGRAM
# ============================================================
col_a, col_b, col_c = st.columns([0.2, 5.9, 0.2])
with col_b:
    # imgg1.png is no longer displayed: it is an illustration, not a data-derived map, and its
    # map-like panels (with scale bars) could be mistaken for project results.
    pass

st.markdown("---")

# ============================================================
# SECTION 1 — MINING AS A GEOMORPHIC AGENT
# ============================================================
st.markdown("<h3>Mining Changes the Ground Surface</h3>", unsafe_allow_html=True)

lead("""
Bochum's coal was mined from underground shafts, and mining left empty space below the surface.
When the support below is taken away, the rock above slowly sags into part of that space. In German
this is called <strong>Bergsenkung</strong>, mining subsidence. Mining did not move evenly, so the ground
sank unevenly too. The usual result is a shallow, saucer-shaped dip at the surface around the worked area,
not a sudden collapse.
""")

st.markdown("---")

# ============================================================
# SECTION 2 — SPOIL HEAPS AS NEW LANDFORMS
# ============================================================
st.markdown("<h3>Waste Rock Becomes New Hills</h3>", unsafe_allow_html=True)

lead("""
Everything brought up from below that was not coal, the waste rock, was piled at the surface. These
spoil heaps are called <strong>Halden</strong>. They are man-made hills, some of them tens of metres high,
and many across the Ruhr are now parks and viewpoints. Geographers call landforms made by people
<strong>anthropogenic</strong>. The mines closed, but the heaps stay in the landscape like any other hill.
""")

st.markdown("---")

# ============================================================
# SECTION 3 — TIE TO THE PROJECT'S REVERSED FINDING
# ============================================================
st.markdown("<h3>A Possible Link I Did Not Test</h3>", unsafe_allow_html=True)

card(
    kicker("How This Could Connect to Access")
    + card_body(
        "Mining companies built rail lines and roads to reach the shafts and move the coal, and the "
        "colonies for miners were built next to them. If any part of the old mining geography still "
        "shapes today's street network, it would most likely be through these lines and settlements. "
        "I have <strong>not</strong> tested this. It would need the historical rail and road network "
        "mapped from old maps, which is future work. The random-place test on The Finding page does not "
        "show a link between the old sites and walking access today that goes beyond the general shape "
        "of the city.",
        large=True,
    ),
    dark=True,
)

st.markdown("---")
st.markdown(
    "<p class='caption-text' style='text-align:center;'>GHOST INFRASTRUCTURE · Background, not a tested result</p>",
    unsafe_allow_html=True,
)
