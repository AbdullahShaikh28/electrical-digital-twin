from __future__ import annotations

import streamlit as st

from components.kpi import kpi_grid
from components.layout import apply_global_style, render_page_header, render_sidebar
from utils.analytics import category_from_score
from utils.charts import gauge_chart, line_chart, status_bar
from utils.data_loader import load_asset_telemetry
from utils.digital_twin import build_digital_twin
from utils.health import compute_health_scores, explain_health

st.set_page_config(page_title="Asset Health Center", page_icon="assets/logo.svg", layout="wide")
apply_global_style()
render_sidebar()

df = load_asset_telemetry()
health_df, components = compute_health_scores(df)
twin = build_digital_twin(df, health_df)
score = float(health_df["health_score"].iloc[-1])

render_page_header(
    "Asset Health Center",
    "A transparent condition engine that combines voltage stability, loading, power quality, consumption stability, and operational consistency.",
)

kpi_grid(
    [
        ("Current Health", f"{score:.1f}", category_from_score(score)),
        ("Historical Health", f"{twin.historical_state.health_score:.1f}", twin.historical_state.status),
        ("Future Health", f"{twin.future_state.health_score:.1f}", twin.future_state.status),
        ("Operating Category", category_from_score(score), "Healthy 90-100 · Warning 70-89 · Critical <70"),
    ]
)

c1, c2 = st.columns([1, 1.6])
c1.plotly_chart(gauge_chart(score, "TX-101 Health Score"), use_container_width=True)
c2.plotly_chart(line_chart(health_df, "timestamp", ["health_score"], "Health Timeline", "Score"), use_container_width=True)

c1, c2 = st.columns([1.2, 1])
c1.plotly_chart(status_bar(components), use_container_width=True)
with c2:
    st.subheader("Health Engine Interpretation")
    st.markdown(f"<div class='insight-card'><span>{explain_health(score)}</span></div>", unsafe_allow_html=True)
    st.markdown(
        """
        <div class='insight-card'>
          <span>The digital twin maintains current, historical, and predicted future states for TX-101.
          This lets operations teams compare what the asset is doing now against prior behavior and expected near-term condition.</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.subheader("Component Score Table")
st.dataframe(
    [{"Component": name, "Weight": weight, "Score": components[name]} for name, weight in {
        "Voltage Stability": 0.25,
        "Load Factor": 0.22,
        "Power Quality": 0.20,
        "Consumption Stability": 0.18,
        "Operational Consistency": 0.15,
    }.items()],
    use_container_width=True,
    hide_index=True,
)
