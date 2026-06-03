from __future__ import annotations

import streamlit as st

from components.kpi import kpi_grid
from components.layout import apply_global_style, render_page_header, render_sidebar
from utils.anomaly import detect_anomalies
from utils.charts import line_chart
from utils.data_loader import load_asset_telemetry

st.set_page_config(page_title="Anomaly Detection Center", page_icon="assets/logo.svg", layout="wide")
apply_global_style()
render_sidebar()

df = load_asset_telemetry()
anomalies = detect_anomalies(df)

render_page_header(
    "Anomaly Detection Center",
    "Machine-learning surveillance for voltage events, current surges, abnormal consumption, and reactive power excursions.",
)

counts = anomalies["severity"].value_counts().to_dict() if not anomalies.empty else {}
kpi_grid(
    [
        ("Detected Anomalies", f"{len(anomalies):,}", "Model flagged events"),
        ("Critical Events", f"{counts.get('Critical', 0):,}", "Highest severity"),
        ("High Events", f"{counts.get('High', 0):,}", "Elevated severity"),
        ("Model", "Isolation Forest", "Unsupervised anomaly detection"),
    ]
)

types = ["All"] + sorted(anomalies["anomaly_type"].unique().tolist()) if not anomalies.empty else ["All"]
selected = st.selectbox("Filter by anomaly type", types)
filtered = anomalies if selected == "All" else anomalies[anomalies["anomaly_type"] == selected]

chart_df = df.tail(2000).copy()
st.plotly_chart(line_chart(chart_df, "timestamp", ["voltage", "current", "active_power_kw"], "Operating Timeline", "Telemetry"), use_container_width=True)

st.subheader("Anomaly Timeline")
if filtered.empty:
    st.info("No anomalies match the selected filter.")
else:
    st.dataframe(
        filtered[["timestamp", "anomaly_type", "severity", "voltage", "current", "active_power_kw", "reactive_power_kvar", "explanation"]]
        .sort_values("timestamp", ascending=False),
        use_container_width=True,
        hide_index=True,
    )
    st.download_button(
        "Download Anomaly Events CSV",
        filtered.to_csv(index=False),
        file_name="tx-101-anomaly-events.csv",
        mime="text/csv",
        use_container_width=True,
    )
