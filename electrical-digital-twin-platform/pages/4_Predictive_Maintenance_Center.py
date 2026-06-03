from __future__ import annotations

import streamlit as st

from components.kpi import kpi_grid
from components.layout import apply_global_style, render_page_header, render_sidebar
from utils.charts import forecast_chart
from utils.data_loader import load_asset_telemetry
from utils.forecasting import build_forecasts
from utils.health import compute_health_scores
from utils.recommendations import build_recommendations

st.set_page_config(page_title="Predictive Maintenance Center", page_icon="assets/logo.svg", layout="wide")
apply_global_style()
render_sidebar()

df = load_asset_telemetry()
health_df, components = compute_health_scores(df)

render_page_header(
    "Predictive Maintenance Center",
    "Forward-looking load, voltage, and current forecasts with maintenance timing guidance for reliability teams.",
)

days = st.segmented_control("Forecast Horizon", options=[7, 30], default=7, format_func=lambda d: f"{d} Day Forecast")
forecasts = build_forecasts(df, int(days))
recs = build_recommendations(df, health_df, components)

power_fc = forecasts["Future Power Consumption"]
voltage_fc = forecasts["Future Voltage Behaviour"]
current_fc = forecasts["Future Current Behaviour"]
kpi_grid(
    [
        ("Forecast Peak Power", f"{power_fc['forecast'].max():.2f} kW", f"Next {days} days"),
        ("Forecast Min Voltage", f"{voltage_fc['forecast'].min():.1f} V", "Worst expected voltage"),
        ("Forecast Peak Current", f"{current_fc['forecast'].max():.2f} A", "Maximum predicted current"),
        ("Maintenance Window", "14 days", "Recommended planning horizon"),
    ]
)

for label, target in [
    ("Future Power Consumption", "active_power_kw"),
    ("Future Voltage Behaviour", "voltage"),
    ("Future Current Behaviour", "current"),
]:
    st.plotly_chart(forecast_chart(df, forecasts[label], target, label), use_container_width=True)

st.subheader("Maintenance Recommendations")
for rec in recs[:5]:
    st.markdown(
        f"<div class='recommendation {rec.priority.lower()}'><strong>{rec.priority}</strong> · {rec.recommendation}<br/><span>{rec.action}</span></div>",
        unsafe_allow_html=True,
    )
