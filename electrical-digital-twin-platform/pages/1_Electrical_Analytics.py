from __future__ import annotations

import streamlit as st

from components.kpi import kpi_grid
from components.layout import apply_global_style, render_page_header, render_sidebar
from utils.analytics import compute_load_metrics, generate_electrical_insights, voltage_stability_index
from utils.charts import correlation_heatmap, histogram, line_chart
from utils.data_loader import load_asset_telemetry

st.set_page_config(page_title="Electrical Analytics", page_icon="assets/logo.svg", layout="wide")
apply_global_style()
render_sidebar()

df = load_asset_telemetry()
load = compute_load_metrics(df)

render_page_header(
    "Electrical Analytics",
    "Interactive voltage, current, power, load, and correlation diagnostics tuned for transformer condition monitoring.",
)

kpi_grid(
    [
        ("Voltage Stability Index", f"{voltage_stability_index(df):.1f}", "Higher is better"),
        ("Peak Load", f"{load['Peak Load']:.2f} kW", "Maximum observed load"),
        ("Average Load", f"{load['Average Load']:.2f} kW", "Mean active demand"),
        ("Load Factor", f"{load['Load Factor']:.2%}", "Average load divided by peak load"),
    ]
)

st.subheader("Voltage Analysis")
c1, c2 = st.columns(2)
c1.plotly_chart(line_chart(df.tail(1600), "timestamp", ["voltage"], "Voltage Trend", "Volts"), use_container_width=True)
c2.plotly_chart(histogram(df, "voltage", "Voltage Distribution"), use_container_width=True)

st.subheader("Current Analysis")
c1, c2 = st.columns(2)
c1.plotly_chart(line_chart(df.tail(1600), "timestamp", ["current"], "Current Trend", "Amperes"), use_container_width=True)
c2.plotly_chart(histogram(df, "current", "Current Distribution"), use_container_width=True)

st.subheader("Power Analysis")
c1, c2 = st.columns(2)
c1.plotly_chart(line_chart(df.tail(1600), "timestamp", ["active_power_kw"], "Active Power Trend", "kW"), use_container_width=True)
c2.plotly_chart(line_chart(df.tail(1600), "timestamp", ["reactive_power_kvar"], "Reactive Power Trend", "kvar"), use_container_width=True)

st.subheader("Correlation Analysis")
st.plotly_chart(correlation_heatmap(df), use_container_width=True)

st.subheader("Automated Insights")
for insight in generate_electrical_insights(df):
    st.markdown(f"<div class='insight-card'><span>{insight}</span></div>", unsafe_allow_html=True)
