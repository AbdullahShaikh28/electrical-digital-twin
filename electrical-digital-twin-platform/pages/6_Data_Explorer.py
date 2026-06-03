from __future__ import annotations

import streamlit as st

from components.kpi import kpi_grid
from components.layout import apply_global_style, render_page_header, render_sidebar
from utils.analytics import data_quality_summary
from utils.charts import correlation_heatmap, histogram, line_chart
from utils.data_loader import load_asset_telemetry

st.set_page_config(page_title="Data Explorer", page_icon="assets/logo.svg", layout="wide")
apply_global_style()
render_sidebar()

df = load_asset_telemetry()
quality = data_quality_summary(df)

render_page_header(
    "Data Explorer",
    "Operational telemetry workbench with filtering, quality checks, EDA, search, and export-ready data views.",
)

kpi_grid(
    [
        ("Rows", f"{quality['Rows']:,.0f}", "Telemetry records"),
        ("Columns", f"{quality['Columns']:,.0f}", "Available fields"),
        ("Missing Values", f"{quality['Missing Values']:,.0f}", "Data completeness"),
        ("Duplicate Records", f"{quality['Duplicate Records']:,.0f}", "Uniqueness check"),
    ]
)

min_date, max_date = df["timestamp"].min().date(), df["timestamp"].max().date()
date_range = st.date_input("Telemetry date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
search = st.text_input("Search asset or day")
filtered = df.copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    filtered = filtered[(filtered["timestamp"].dt.date >= date_range[0]) & (filtered["timestamp"].dt.date <= date_range[1])]
if search:
    mask = filtered.astype(str).apply(lambda s: s.str.contains(search, case=False, na=False)).any(axis=1)
    filtered = filtered[mask]

st.subheader("Raw Data Viewer")
st.dataframe(filtered.sort_values("timestamp", ascending=False), use_container_width=True, hide_index=True)
st.download_button("Download Filtered CSV", filtered.to_csv(index=False), "tx-101-filtered-telemetry.csv", "text/csv", use_container_width=True)

st.subheader("Comprehensive EDA")
c1, c2 = st.columns(2)
c1.dataframe(filtered.describe(include="all").transpose(), use_container_width=True)
c2.dataframe(filtered.isna().sum().rename("missing_values"), use_container_width=True)

c1, c2 = st.columns(2)
c1.plotly_chart(line_chart(filtered.tail(1600), "timestamp", ["active_power_kw", "voltage", "current"], "Time Series Analysis", "Telemetry"), use_container_width=True)
c2.plotly_chart(histogram(filtered, "active_power_kw", "Distribution Analysis"), use_container_width=True)
st.plotly_chart(correlation_heatmap(filtered), use_container_width=True)
