from __future__ import annotations

import streamlit as st

from components.layout import apply_global_style, render_page_header, render_sidebar
from components.kpi import kpi_grid
from utils.analytics import compute_executive_metrics, compute_load_metrics
from utils.charts import gauge_chart, line_chart, status_bar
from utils.data_loader import load_asset_telemetry
from utils.digital_twin import build_digital_twin
from utils.health import compute_health_scores
from utils.recommendations import build_recommendations
from utils.reports import build_asset_health_report, build_pdf_report


st.set_page_config(
    page_title="VoltMind Digital Twin",
    page_icon="assets/logo.svg",
    layout="wide",
    initial_sidebar_state="expanded",
)

apply_global_style()
render_sidebar()

df = load_asset_telemetry()
health_df, component_scores = compute_health_scores(df)
metrics = compute_executive_metrics(df, health_df)
load_metrics = compute_load_metrics(df)
twin = build_digital_twin(df, health_df)
recommendations = build_recommendations(df, health_df, component_scores)

render_page_header(
    "Executive Dashboard",
    "A real-time operating view of asset health, load behavior, risk posture, and digital twin state for critical electrical infrastructure.",
)

kpi_grid(
    [
        ("Asset Health Score", f"{metrics.health_score:.1f}", "0-100 condition index"),
        ("Total Energy Consumption", f"{metrics.total_energy_kwh:,.0f} kWh", "Selected telemetry window"),
        ("Peak Load", f"{metrics.peak_load_kw:,.2f} kW", "Maximum active power"),
        ("Average Voltage", f"{metrics.avg_voltage:,.1f} V", "Operating bus voltage"),
        ("Average Current", f"{metrics.avg_current:,.2f} A", "Estimated phase current"),
        ("Active Power", f"{metrics.avg_active_power_kw:,.2f} kW", "Mean real power"),
        ("Reactive Power", f"{metrics.avg_reactive_power_kvar:,.2f} kvar", "Mean reactive demand"),
        ("Risk Level", metrics.risk_level, "Maintenance risk posture"),
    ]
)

left, mid, right = st.columns([1.1, 1.4, 1.1])
with left:
    st.plotly_chart(gauge_chart(metrics.health_score, "Asset Health"), use_container_width=True)
with mid:
    st.plotly_chart(
        line_chart(
            df.tail(1200),
            "timestamp",
            ["active_power_kw", "energy_kwh"],
            "Consumption and Load Trend",
            y_title="kW / kWh",
        ),
        use_container_width=True,
    )
with right:
    st.subheader("Asset Status")
    st.markdown(
        f"""
        <div class="asset-card">
          <div class="asset-id">TX-101</div>
          <div class="asset-type">Power Distribution Transformer</div>
          <div class="asset-meta">Industrial Plant A</div>
          <div class="state-chip">{twin.current_state.status}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.plotly_chart(status_bar(component_scores), use_container_width=True)

st.subheader("Digital Twin State")
c1, c2, c3 = st.columns(3)
c1.metric("Historical Health", f"{twin.historical_state.health_score:.1f}", twin.historical_state.status)
c2.metric("Current Health", f"{twin.current_state.health_score:.1f}", twin.current_state.status)
c3.metric("Future Health", f"{twin.future_state.health_score:.1f}", twin.future_state.status)

st.subheader("Risk Summary")
for rec in recommendations[:4]:
    st.markdown(
        f"""
        <div class="recommendation {rec.priority.lower()}">
          <strong>{rec.priority}</strong> · {rec.recommendation}<br/>
          <span>{rec.impact} Action: {rec.action}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.subheader("Exports")
report_col, health_col = st.columns(2)
with report_col:
    st.download_button(
        "Download PDF Summary Report",
        data=build_pdf_report(metrics, component_scores, recommendations, twin),
        file_name="tx-101-digital-twin-summary.pdf",
        mime="application/pdf",
        use_container_width=True,
    )
with health_col:
    st.download_button(
        "Download Asset Health Report",
        data=build_asset_health_report(metrics, component_scores, twin, recommendations),
        file_name="tx-101-asset-health-report.md",
        mime="text/markdown",
        use_container_width=True,
    )
