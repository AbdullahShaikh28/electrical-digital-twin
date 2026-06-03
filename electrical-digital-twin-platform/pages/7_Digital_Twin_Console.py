from __future__ import annotations

import streamlit as st

from components.kpi import kpi_grid
from components.layout import apply_global_style, render_page_header, render_sidebar
from utils.charts import gauge_chart
from utils.data_loader import load_asset_telemetry
from utils.digital_twin import build_digital_twin
from utils.health import compute_health_scores

st.set_page_config(page_title="Digital Twin Console", page_icon="assets/logo.svg", layout="wide")
apply_global_style()
render_sidebar()

df = load_asset_telemetry()
health_df, _ = compute_health_scores(df)
twin = build_digital_twin(df, health_df)

render_page_header(
    "Digital Twin Console",
    "A virtual operating model that tracks current state, historical baseline, and predicted future condition for TX-101.",
)

kpi_grid(
    [
        ("Twin Asset", twin.asset_id, twin.asset_type),
        ("Location", twin.location, "Operational site"),
        ("Current State", twin.current_state.status, f"{twin.current_state.health_score:.1f} health score"),
        ("Future State", twin.future_state.status, f"{twin.future_state.health_score:.1f} projected score"),
    ]
)

c1, c2, c3 = st.columns(3)
c1.plotly_chart(gauge_chart(twin.historical_state.health_score, "Historical Health"), use_container_width=True)
c2.plotly_chart(gauge_chart(twin.current_state.health_score, "Current Health"), use_container_width=True)
c3.plotly_chart(gauge_chart(twin.future_state.health_score, "Future Health"), use_container_width=True)

st.subheader("Twin State Register")
st.dataframe(
    [
        twin.historical_state.__dict__ | {"state": "Historical"},
        twin.current_state.__dict__ | {"state": "Current"},
        twin.future_state.__dict__ | {"state": "Predicted Future"},
    ],
    use_container_width=True,
    hide_index=True,
)

st.markdown(
    """
    <div class='insight-card'>
      <span>A digital twin is a continuously updated software representation of a physical asset.
      In this platform, telemetry drives the asset's current state, historical telemetry establishes normal operating behavior,
      and forecasting estimates the future state so maintenance teams can act before reliability degrades.</span>
    </div>
    """,
    unsafe_allow_html=True,
)
