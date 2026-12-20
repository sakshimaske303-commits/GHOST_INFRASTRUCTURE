import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(PROJECT_ROOT)
from styles import apply_custom_style, page_header, lead, footer_caption, PALETTE

apply_custom_style()

page_header("📈", "EXPLORE TRENDS", "Pick Your Own Distance")
st.markdown("---")

lead(
    "Here you can decide what counts as \"close to a historical site\". Pick a city, move the slider, and the "
    "page works out, for every resident, the share without full access on each side of that line. It uses the "
    "v2.3 site layer and full access to all six everyday needs. In the main test I fixed this line at 750 m "
    "before I saw any result."
)

st.markdown("---")


@st.cache_data
def load_data():
    # written by scripts/analysis/export_cell_access_v23.py, same access computation as robustness_v23.py
    return pd.read_csv(os.path.join(PROJECT_ROOT, "outputs", "v23", "cell_access_v23.csv.gz"))


cells_all = load_data()
city = st.radio("City", ["Bochum", "Essen"], horizontal=True)
cells = cells_all[cells_all["city"] == city.lower()]

threshold = st.slider(
    "Distance that counts as 'close to a historical site' (metres)",
    min_value=250, max_value=2000, value=750, step=50
)

close = cells[cells["dist_to_site_m"] <= threshold]
far = cells[cells["dist_to_site_m"] > threshold]


def share_without(df):
    return 100 * df.loc[df["full_access"] == 0, "residents"].sum() / df["residents"].sum() if df["residents"].sum() > 0 else 0


close_pct, far_pct = share_without(close), share_without(far)

fig = go.Figure()
fig.add_trace(go.Bar(
    x=[f"Within {threshold} m of a site", f"Beyond {threshold} m"],
    y=[close_pct, far_pct],
    marker_color=[PALETTE["accent_rust"], PALETTE["accent_steel"]],
    text=[f"{close_pct:.1f}%", f"{far_pct:.1f}%"],
    textposition="outside",
    textfont=dict(color="#FFFFFF", size=18),
))

fig.update_layout(
    template="plotly_white",
    yaxis_title="% of residents without full access",
    yaxis=dict(range=[0, 60], tickfont=dict(color="#FFFFFF", size=13),
               title_font=dict(color="#FFFFFF", size=14)),
    xaxis=dict(tickfont=dict(color="#FFFFFF", size=14)),
    height=450,
    font=dict(family="Inter", color="#FFFFFF"),
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    margin=dict(t=30, b=40, l=40, r=40),
)

st.plotly_chart(fig, width="stretch")

lead(
    f"At {threshold} m, {close['residents'].sum():,} residents are \"close\" and {far['residents'].sum():,} are "
    "\"far\". This bar chart is only the comparison. Whether a gap is bigger than random sites would give is "
    "tested on The Finding page, for the 750 m line only."
)

st.markdown("---")
footer_caption("GHOST INFRASTRUCTURE v2.3 · recalculated live from the Zensus 2022 cells in outputs/v23/cell_access_v23.csv.gz")
