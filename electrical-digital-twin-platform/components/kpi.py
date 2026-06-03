from __future__ import annotations

from collections.abc import Sequence

import streamlit as st

ICONS = {
    "Asset Health Score": "HLT",
    "Current Health": "OK",
    "Historical Health": "HIS",
    "Future Health": "FWD",
    "Total Energy Consumption": "PWR",
    "Peak Load": "MAX",
    "Average Voltage": "V",
    "Average Current": "A",
    "Active Power": "kW",
    "Reactive Power": "kvar",
    "Risk Level": "!",
    "Voltage Stability Index": "V",
    "Average Load": "AVG",
    "Load Factor": "%",
    "Detected Anomalies": "EVT",
    "Critical Events": "!",
    "High Events": "▲",
    "Model": "ML",
    "Forecast Peak Power": "FWD",
    "Forecast Min Voltage": "V",
    "Forecast Peak Current": "A",
    "Maintenance Window": "14",
    "Rows": "#",
    "Columns": "▦",
    "Missing Values": "?",
    "Duplicate Records": "2x",
    "Twin Asset": "DT",
    "Location": "⌂",
    "Current State": "●",
    "Future State": "FWD",
    "Operating Category": "OK",
}


def kpi_grid(items: Sequence[tuple[str, str, str]]) -> None:
    cols = st.columns(4)
    for index, (label, value, help_text) in enumerate(items):
        icon = ICONS.get(label, "SIG")
        with cols[index % 4]:
            st.markdown(
                f"""
                <div class="kpi-card">
                  <div class="kpi-top">
                    <div class="kpi-label">{label}</div>
                    <div class="kpi-icon">{icon}</div>
                  </div>
                  <div class="kpi-value">{value}</div>
                  <div class="kpi-help">{help_text}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
