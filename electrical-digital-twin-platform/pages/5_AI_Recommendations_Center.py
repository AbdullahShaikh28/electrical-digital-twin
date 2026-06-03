from __future__ import annotations

import pandas as pd
import streamlit as st

from components.layout import apply_global_style, render_page_header, render_sidebar
from utils.data_loader import load_asset_telemetry
from utils.health import compute_health_scores
from utils.recommendations import build_recommendations

st.set_page_config(page_title="AI Recommendations Center", page_icon="assets/logo.svg", layout="wide")
apply_global_style()
render_sidebar()

df = load_asset_telemetry()
health_df, components = compute_health_scores(df)
recs = build_recommendations(df, health_df, components)

render_page_header(
    "AI Recommendations Center",
    "Auditable decision intelligence that turns health analytics, loading behavior, and power-quality signals into action plans.",
)

priority = st.selectbox("Priority filter", ["All", "Critical", "High", "Medium", "Low"])
filtered = [r for r in recs if priority == "All" or r.priority == priority]

for rec in filtered:
    st.markdown(
        f"""
        <div class="recommendation {rec.priority.lower()}">
          <strong>{rec.priority}</strong> · {rec.recommendation}<br/>
          <span>Impact: {rec.impact}<br/>Suggested Action: {rec.action}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.subheader("Decision Engine Output")
st.dataframe(pd.DataFrame([r.__dict__ for r in filtered]), use_container_width=True, hide_index=True)
st.download_button(
    "Download Recommendations CSV",
    pd.DataFrame([r.__dict__ for r in recs]).to_csv(index=False),
    file_name="tx-101-ai-recommendations.csv",
    mime="text/csv",
    use_container_width=True,
)
