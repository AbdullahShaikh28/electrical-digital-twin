from __future__ import annotations

import streamlit as st

from components.layout import apply_global_style
from utils.analytics import compute_executive_metrics
from utils.data_loader import load_asset_telemetry
from utils.health import compute_health_scores


st.set_page_config(
    page_title="VoltMind Asset Portfolio",
    page_icon="assets/logo.svg",
    layout="wide",
    initial_sidebar_state="collapsed",
)

apply_global_style()

st.markdown(
    """
    <style>
      [data-testid="stSidebar"] { display: none; }
      [data-testid="stSidebarCollapsedControl"] { display: none; }
      [data-testid="stSidebarCollapseButton"] { display: none; }
      [data-testid="stExpandSidebarButton"] { display: none; }
      .block-container { max-width: 1480px; padding-top: 2rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

df = load_asset_telemetry()
health_df, _ = compute_health_scores(df)
metrics = compute_executive_metrics(df, health_df)

st.markdown(
    f"""<div class="landing-shell"><div class="landing-grid"><div class="landing-copy"><div class="landing-kicker">VoltMind Asset Portfolio</div><div class="landing-title">Select an asset.<br/>Open its <span class="landing-gradient-text">digital twin.</span></div><p>VoltMind is built for facilities with many transformers, switchboards, feeders, generators, and critical energy assets. Choose an asset from the portfolio to open its live health dashboard, anomaly center, forecasts, recommendations, and telemetry explorer.</p><div class="landing-metrics"><div class="landing-mini"><span>Portfolio Assets</span><strong>1 Active</strong></div><div class="landing-mini"><span>Monitoring Mode</span><strong>Live Twin</strong></div><div class="landing-mini"><span>Deployment</span><strong>Streamlit Ready</strong></div></div></div><div class="portfolio-panel"><div class="portfolio-heading"><div><span>Available Assets</span><strong>Industrial Plant A</strong></div><div class="portfolio-count">01</div></div><div class="landing-asset-card"><div class="asset-card-top"><div><div class="asset-card-title">TX-101</div><div class="asset-card-subtitle">Power Distribution Transformer</div></div><div class="health-ring">{metrics.health_score:.0f}</div></div><div class="asset-metadata-grid"><div class="asset-meta-tile"><span>Location</span><strong>Industrial Plant A</strong></div><div class="asset-meta-tile"><span>Risk Level</span><strong>{metrics.risk_level}</strong></div><div class="asset-meta-tile"><span>Peak Load</span><strong>{metrics.peak_load_kw:.1f} kW</strong></div><div class="asset-meta-tile"><span>Voltage</span><strong>{metrics.avg_voltage:.1f} V avg</strong></div></div><div class="landing-footer-note">Select this asset to enter the full monitoring workspace. Future assets can be added to this portfolio without changing the dashboard architecture.</div></div></div></div></div>""",
    unsafe_allow_html=True,
)

_, button_col = st.columns([1.2, 0.8])
with button_col:
    if st.button("Open TX-101 Digital Twin", use_container_width=True, type="primary"):
        st.session_state["selected_asset_id"] = "TX-101"
        st.switch_page("pages/0_Executive_Dashboard.py")
