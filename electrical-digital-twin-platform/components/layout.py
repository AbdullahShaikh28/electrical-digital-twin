from __future__ import annotations

import streamlit as st

ASSET = {
    "id": "TX-101",
    "type": "Power Distribution Transformer",
    "location": "Industrial Plant A",
}


def apply_global_style() -> None:
    st.markdown(
        """
        <style>
        :root {
          --bg: #05080d;
          --panel: #0d1720;
          --panel-2: #121f2b;
          --panel-3: #172b38;
          --border: rgba(137, 170, 190, .22);
          --border-strong: rgba(125, 229, 221, .42);
          --text: #edf6fb;
          --muted: #9eb2c2;
          --soft: #6f8598;
          --cyan: #42ded7;
          --green: #6ee7a2;
          --amber: #ffc857;
          --red: #ff6f7a;
          --blue: #8cb7ff;
          --shadow: 0 18px 48px rgba(0, 0, 0, .34);
        }
        .stApp {
          background:
            radial-gradient(circle at 12% 4%, rgba(66, 222, 215, .14), transparent 28%),
            radial-gradient(circle at 86% 16%, rgba(140, 183, 255, .12), transparent 28%),
            linear-gradient(135deg, #05080d 0%, #071018 44%, #090d13 100%);
          color: var(--text);
          font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        @keyframes riseIn {
          from { opacity: 0; transform: translateY(18px); }
          to { opacity: 1; transform: translateY(0); }
        }
        @keyframes scanLine {
          0% { transform: translateX(-115%); opacity: 0; }
          22% { opacity: .75; }
          72% { opacity: .2; }
          100% { transform: translateX(115%); opacity: 0; }
        }
        @keyframes floatPanel {
          0%, 100% { transform: translateY(0); }
          50% { transform: translateY(-8px); }
        }
        @keyframes pulseGlow {
          0%, 100% { box-shadow: 0 0 0 5px rgba(110, 231, 162, .10), 0 0 18px rgba(110, 231, 162, .12); }
          50% { box-shadow: 0 0 0 8px rgba(110, 231, 162, .16), 0 0 32px rgba(110, 231, 162, .24); }
        }
        @keyframes orbit {
          from { transform: rotate(0deg); }
          to { transform: rotate(360deg); }
        }
        @media (prefers-reduced-motion: reduce) {
          *, *:before, *:after {
            animation-duration: .001ms !important;
            animation-iteration-count: 1 !important;
            scroll-behavior: auto !important;
            transition-duration: .001ms !important;
          }
        }
        [data-testid="stSidebar"] {
          background:
            linear-gradient(180deg, rgba(8, 14, 22, .98), rgba(5, 8, 13, .98)),
            radial-gradient(circle at top, rgba(66, 222, 215, .12), transparent 35%);
          border-right: 1px solid var(--border);
        }
        [data-testid="stSidebar"] > div { padding-top: 1.15rem; }
        .block-container { padding-top: 1.65rem; padding-bottom: 3rem; max-width: 1440px; }
        .main .block-container > div { animation: riseIn .45s ease both; }
        h1, h2, h3 {
          letter-spacing: 0;
          color: var(--text);
        }
        h1 {
          font-size: clamp(2.1rem, 3vw, 3.25rem);
          line-height: 1;
          font-weight: 850;
        }
        h2, h3 { font-weight: 760; }
        p, label, span, div { letter-spacing: 0; }
        [data-testid="stSidebar"] [data-testid="stSidebarNav"] a,
        [data-testid="stSidebar"] a {
          border-radius: 8px;
          transition: background .18s ease, color .18s ease, transform .18s ease;
        }
        [data-testid="stSidebar"] [data-testid="stSidebarNav"] a:hover,
        [data-testid="stSidebar"] a:hover {
          background: rgba(66, 222, 215, .08);
          color: var(--text);
          transform: translateX(2px);
        }
        [data-testid="stSidebar"] hr { border-color: var(--border); }
        .brand-panel {
          position: relative;
          overflow: hidden;
          margin: 4px 0 18px;
          padding: 18px 16px;
          border: 1px solid var(--border-strong);
          border-radius: 8px;
          background:
            linear-gradient(135deg, rgba(18, 31, 43, .96), rgba(8, 14, 22, .96)),
            radial-gradient(circle at 14% 12%, rgba(66, 222, 215, .25), transparent 34%);
          box-shadow: var(--shadow);
        }
        .brand-panel:after {
          content: "";
          position: absolute;
          inset: auto -26px -38px auto;
          width: 120px;
          height: 120px;
          border: 1px solid rgba(66, 222, 215, .22);
          transform: rotate(32deg);
        }
        .brand-row {
          display: flex;
          align-items: center;
          gap: 12px;
          position: relative;
          z-index: 1;
        }
        .brand-mark {
          width: 42px;
          height: 42px;
          display: grid;
          place-items: center;
          border-radius: 8px;
          color: #061016;
          font-size: 1.5rem;
          font-weight: 900;
          background: linear-gradient(135deg, var(--cyan), var(--green));
          box-shadow: 0 0 28px rgba(66, 222, 215, .22);
        }
        .brand-title {
          font-size: 1.22rem;
          font-weight: 850;
          line-height: 1.05;
          color: var(--text);
        }
        .brand-subtitle {
          margin-top: 3px;
          color: var(--muted);
          font-size: .78rem;
          text-transform: uppercase;
          letter-spacing: .08em;
        }
        .brand-status {
          position: relative;
          z-index: 1;
          display: flex;
          gap: 8px;
          align-items: center;
          margin-top: 15px;
          color: var(--green);
          font-size: .82rem;
          font-weight: 720;
        }
        .pulse-dot {
          width: 8px;
          height: 8px;
          border-radius: 99px;
          background: var(--green);
          box-shadow: 0 0 0 5px rgba(110, 231, 162, .12);
          animation: pulseGlow 2.4s ease-in-out infinite;
        }
        .sidebar-asset {
          padding: 12px 0 3px;
          color: var(--muted);
          font-size: .87rem;
        }
        .sidebar-asset strong { color: var(--text); }
        .sidebar-chip-row {
          display: grid;
          grid-template-columns: 1fr;
          gap: 8px;
          margin-top: 10px;
        }
        .sidebar-chip {
          border: 1px solid var(--border);
          border-radius: 8px;
          padding: 10px 11px;
          background: rgba(255, 255, 255, .035);
        }
        .sidebar-chip span {
          display: block;
          color: var(--soft);
          font-size: .72rem;
          text-transform: uppercase;
          letter-spacing: .07em;
          margin-bottom: 3px;
        }
        .sidebar-chip strong {
          color: var(--text);
          font-size: .88rem;
        }
        .page-hero {
          position: relative;
          overflow: hidden;
          border: 1px solid var(--border);
          border-radius: 8px;
          padding: 26px 28px;
          margin-bottom: 22px;
          background:
            linear-gradient(135deg, rgba(18, 31, 43, .92), rgba(8, 14, 22, .88)),
            repeating-linear-gradient(90deg, rgba(66,222,215,.045) 0, rgba(66,222,215,.045) 1px, transparent 1px, transparent 42px);
          box-shadow: var(--shadow);
          animation: riseIn .55s ease both;
        }
        .page-hero:before {
          content: "";
          position: absolute;
          top: -60px;
          right: -40px;
          width: 260px;
          height: 260px;
          border: 1px solid rgba(66, 222, 215, .18);
          border-radius: 50%;
          animation: orbit 28s linear infinite;
        }
        .page-hero:after {
          content: "";
          position: absolute;
          top: 0;
          bottom: 0;
          width: 42%;
          left: 0;
          background: linear-gradient(90deg, transparent, rgba(66, 222, 215, .12), transparent);
          animation: scanLine 5.5s ease-in-out infinite;
          pointer-events: none;
        }
        .eyebrow {
          color: var(--cyan);
          text-transform: uppercase;
          letter-spacing: .12em;
          font-size: .76rem;
          font-weight: 800;
          margin-bottom: 10px;
        }
        .hero-title {
          max-width: 940px;
          color: var(--text);
          font-size: clamp(2.25rem, 3.2vw, 3.9rem);
          line-height: .98;
          font-weight: 900;
          margin-bottom: 12px;
        }
        .hero-copy {
          max-width: 760px;
          color: var(--muted);
          font-size: 1.02rem;
          line-height: 1.6;
        }
        .hero-meta {
          display: flex;
          flex-wrap: wrap;
          gap: 9px;
          margin-top: 18px;
        }
        .hero-pill {
          border: 1px solid var(--border);
          border-radius: 999px;
          color: var(--text);
          background: rgba(255, 255, 255, .045);
          padding: 7px 11px;
          font-size: .8rem;
          font-weight: 700;
        }
        div[data-testid="stMetric"] {
          background:
            linear-gradient(180deg, rgba(19,35,49,.95), rgba(10,18,26,.95));
          border: 1px solid var(--border);
          border-radius: 8px;
          padding: 16px;
          box-shadow: var(--shadow);
        }
        div[data-testid="stMetric"] label { color: var(--muted); }
        .kpi-card, .asset-card, .recommendation, .insight-card {
          position: relative;
          overflow: hidden;
          background:
            linear-gradient(180deg, rgba(18, 31, 43, .98), rgba(8, 14, 22, .98));
          border: 1px solid var(--border);
          border-radius: 8px;
          padding: 17px 18px;
          min-height: 124px;
          box-shadow: var(--shadow);
          transition: transform .18s ease, border-color .18s ease, box-shadow .18s ease;
          animation: riseIn .42s ease both;
        }
        .kpi-card:hover, .asset-card:hover, .recommendation:hover, .insight-card:hover {
          transform: translateY(-2px);
          border-color: rgba(66, 222, 215, .38);
          box-shadow: 0 22px 56px rgba(0, 0, 0, .42);
        }
        .kpi-card:before {
          content: "";
          position: absolute;
          inset: 0 0 auto;
          height: 3px;
          background: linear-gradient(90deg, var(--cyan), var(--green), var(--blue));
          opacity: .95;
        }
        .kpi-top {
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 10px;
        }
        .kpi-icon {
          width: 34px;
          height: 34px;
          display: grid;
          place-items: center;
          border: 1px solid rgba(66, 222, 215, .26);
          border-radius: 8px;
          background: rgba(66, 222, 215, .08);
          color: var(--cyan);
          font-size: 1rem;
        }
        .kpi-label { color: var(--muted); font-size: .78rem; text-transform: uppercase; letter-spacing: .08em; font-weight: 760; }
        .kpi-value { color: var(--text); font-size: 1.72rem; font-weight: 860; margin-top: 13px; line-height: 1.05; }
        .kpi-help { color: var(--soft); font-size: .8rem; margin-top: 10px; line-height: 1.4; }
        .asset-card { min-height: 205px; }
        .asset-id { font-size: 2.1rem; font-weight: 900; }
        .asset-type { color: var(--text); margin-top: 8px; font-weight: 720; }
        .asset-meta { color: var(--muted); margin-top: 2px; }
        .state-chip {
          display: inline-block;
          margin-top: 20px;
          border: 1px solid rgba(61,214,208,.45);
          color: var(--cyan);
          background: rgba(66, 222, 215, .08);
          padding: 7px 11px;
          border-radius: 6px;
          font-size: .82rem;
          font-weight: 800;
        }
        .recommendation { min-height: auto; margin-bottom: 11px; }
        .recommendation.critical { border-left: 4px solid var(--red); }
        .recommendation.high { border-left: 4px solid var(--amber); }
        .recommendation.medium { border-left: 4px solid var(--cyan); }
        .recommendation.low { border-left: 4px solid var(--green); }
        .recommendation span, .insight-card span { color: var(--muted); }
        .small-muted { color: var(--muted); font-size: .88rem; }
        .stDownloadButton button, .stButton button {
          min-height: 44px;
          border-radius: 8px;
          border: 1px solid rgba(66, 222, 215, .35);
          background: linear-gradient(135deg, rgba(66, 222, 215, .16), rgba(140, 183, 255, .1));
          color: var(--text);
          font-weight: 780;
          transition: transform .16s ease, border-color .16s ease, background .16s ease;
        }
        .stDownloadButton button:hover, .stButton button:hover {
          transform: translateY(-1px);
          border-color: rgba(66, 222, 215, .66);
          background: linear-gradient(135deg, rgba(66, 222, 215, .22), rgba(140, 183, 255, .15));
        }
        div[data-testid="stDataFrame"], div[data-testid="stTable"] {
          border: 1px solid var(--border);
          border-radius: 8px;
          overflow: hidden;
          box-shadow: var(--shadow);
        }
        .stSelectbox div[data-baseweb="select"] > div,
        .stTextInput input,
        .stDateInput input {
          background: rgba(18, 31, 43, .92);
          border-color: var(--border);
          border-radius: 8px;
          color: var(--text);
        }
        .stPlotlyChart {
          border: 1px solid rgba(137, 170, 190, .12);
          border-radius: 8px;
          background: rgba(8, 14, 22, .32);
          box-shadow: 0 16px 42px rgba(0, 0, 0, .2);
          padding: 8px;
          transition: border-color .18s ease, box-shadow .18s ease, transform .18s ease;
        }
        .stPlotlyChart:hover {
          border-color: rgba(66, 222, 215, .32);
          box-shadow: 0 20px 54px rgba(0, 0, 0, .32);
          transform: translateY(-1px);
        }
        .landing-shell {
          min-height: calc(100vh - 3.5rem);
          display: grid;
          align-items: center;
          position: relative;
          overflow: hidden;
          padding: 16px 0 40px;
        }
        .landing-shell:before {
          content: "";
          position: absolute;
          inset: 6% 2% auto auto;
          width: min(42vw, 560px);
          aspect-ratio: 1;
          border-radius: 50%;
          border: 1px solid rgba(66, 222, 215, .16);
          background:
            radial-gradient(circle, rgba(66, 222, 215, .10), transparent 58%),
            repeating-conic-gradient(from 0deg, rgba(66, 222, 215, .22) 0deg 2deg, transparent 2deg 12deg);
          opacity: .72;
          animation: orbit 38s linear infinite;
        }
        .landing-grid {
          position: relative;
          z-index: 1;
          display: grid;
          grid-template-columns: minmax(0, 1.1fr) minmax(360px, .8fr);
          gap: 28px;
          align-items: center;
        }
        .landing-copy { animation: riseIn .55s ease both; }
        .landing-kicker {
          color: var(--cyan);
          text-transform: uppercase;
          letter-spacing: .14em;
          font-size: .78rem;
          font-weight: 850;
          margin-bottom: 14px;
        }
        .landing-title {
          max-width: 860px;
          font-size: clamp(3.1rem, 7vw, 7.25rem);
          line-height: .88;
          font-weight: 950;
          color: var(--text);
        }
        .landing-gradient-text {
          display: inline-block;
          color: transparent;
          background: linear-gradient(90deg, var(--cyan), var(--green), var(--blue));
          -webkit-background-clip: text;
          background-clip: text;
        }
        .landing-copy p {
          max-width: 720px;
          color: var(--muted);
          font-size: 1.08rem;
          line-height: 1.75;
          margin: 22px 0 0;
        }
        .landing-metrics {
          display: grid;
          grid-template-columns: repeat(3, minmax(0, 1fr));
          gap: 12px;
          margin-top: 28px;
          max-width: 740px;
        }
        .landing-mini {
          border: 1px solid var(--border);
          border-radius: 8px;
          padding: 14px;
          background: rgba(255, 255, 255, .035);
          box-shadow: 0 16px 36px rgba(0, 0, 0, .22);
        }
        .landing-mini span {
          display: block;
          color: var(--soft);
          font-size: .72rem;
          text-transform: uppercase;
          letter-spacing: .08em;
          font-weight: 800;
        }
        .landing-mini strong {
          display: block;
          color: var(--text);
          font-size: 1.18rem;
          margin-top: 7px;
        }
        .portfolio-panel {
          position: relative;
          border: 1px solid var(--border-strong);
          border-radius: 8px;
          padding: 18px;
          background:
            linear-gradient(180deg, rgba(18, 31, 43, .96), rgba(7, 12, 19, .96)),
            radial-gradient(circle at 20% 10%, rgba(66, 222, 215, .18), transparent 38%);
          box-shadow: 0 28px 90px rgba(0, 0, 0, .42);
          animation: floatPanel 6s ease-in-out infinite;
        }
        .portfolio-panel:before {
          content: "";
          position: absolute;
          inset: 12px;
          border: 1px solid rgba(137, 170, 190, .13);
          border-radius: 8px;
          pointer-events: none;
        }
        .portfolio-heading {
          position: relative;
          z-index: 1;
          display: flex;
          justify-content: space-between;
          align-items: start;
          gap: 12px;
          margin-bottom: 16px;
        }
        .portfolio-heading span {
          color: var(--soft);
          font-size: .75rem;
          text-transform: uppercase;
          letter-spacing: .09em;
          font-weight: 820;
        }
        .portfolio-heading strong {
          display: block;
          color: var(--text);
          font-size: 1.25rem;
          margin-top: 4px;
        }
        .portfolio-count {
          border: 1px solid rgba(66, 222, 215, .35);
          border-radius: 8px;
          color: var(--cyan);
          padding: 8px 10px;
          font-weight: 850;
          background: rgba(66, 222, 215, .08);
        }
        .landing-asset-card {
          position: relative;
          z-index: 1;
          overflow: hidden;
          border: 1px solid rgba(137, 170, 190, .24);
          border-radius: 8px;
          padding: 20px;
          background: linear-gradient(145deg, rgba(22, 42, 55, .98), rgba(8, 14, 22, .98));
          transition: transform .2s ease, border-color .2s ease, box-shadow .2s ease;
        }
        .landing-asset-card:hover {
          transform: translateY(-3px);
          border-color: rgba(66, 222, 215, .58);
          box-shadow: 0 24px 62px rgba(0, 0, 0, .38);
        }
        .asset-card-top {
          display: flex;
          justify-content: space-between;
          gap: 14px;
          align-items: start;
        }
        .asset-card-title {
          color: var(--text);
          font-size: 2rem;
          line-height: 1;
          font-weight: 950;
        }
        .asset-card-subtitle {
          color: var(--muted);
          margin-top: 8px;
          font-weight: 720;
        }
        .health-ring {
          width: 78px;
          height: 78px;
          border-radius: 50%;
          display: grid;
          place-items: center;
          color: var(--text);
          font-weight: 900;
          background:
            radial-gradient(circle at center, #111d27 0 52%, transparent 53%),
            conic-gradient(var(--green) 0 87%, rgba(255,255,255,.08) 87% 100%);
          box-shadow: inset 0 0 18px rgba(0,0,0,.4), 0 0 24px rgba(110,231,162,.14);
        }
        .asset-metadata-grid {
          display: grid;
          grid-template-columns: repeat(2, minmax(0, 1fr));
          gap: 10px;
          margin: 22px 0 18px;
        }
        .asset-meta-tile {
          border: 1px solid rgba(137, 170, 190, .16);
          border-radius: 8px;
          padding: 11px;
          background: rgba(255, 255, 255, .035);
        }
        .asset-meta-tile span {
          display: block;
          color: var(--soft);
          font-size: .7rem;
          text-transform: uppercase;
          letter-spacing: .08em;
          font-weight: 800;
          margin-bottom: 5px;
        }
        .asset-meta-tile strong {
          color: var(--text);
          font-size: .95rem;
        }
        .landing-footer-note {
          margin-top: 12px;
          color: var(--soft);
          font-size: .82rem;
          line-height: 1.5;
        }
        @media (max-width: 900px) {
          .page-hero { padding: 22px 20px; }
          .hero-title { font-size: 2.1rem; }
          .kpi-value { font-size: 1.45rem; }
          .landing-grid { grid-template-columns: 1fr; }
          .landing-title { font-size: 3.25rem; }
          .landing-metrics { grid-template-columns: 1fr; }
          .landing-shell:before { width: 90vw; opacity: .35; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar() -> None:
    st.sidebar.markdown(
        """
        <div class="brand-panel">
          <div class="brand-row">
            <div class="brand-mark">V</div>
            <div>
              <div class="brand-title">VoltMind</div>
              <div class="brand-subtitle">Digital Twin</div>
            </div>
          </div>
          <div class="brand-status"><span class="pulse-dot"></span> Live Asset Intelligence</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.divider()
    st.sidebar.markdown(
        f"""
        <div class="sidebar-asset">
          <div class="sidebar-chip-row">
            <div class="sidebar-chip"><span>Asset ID</span><strong>{ASSET['id']}</strong></div>
            <div class="sidebar-chip"><span>Asset Type</span><strong>{ASSET['type']}</strong></div>
            <div class="sidebar-chip"><span>Location</span><strong>{ASSET['location']}</strong></div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.divider()
    st.sidebar.caption("Streamlit-ready deployment package")


def render_page_header(title: str, subtitle: str, eyebrow: str = "VoltMind Command Center") -> None:
    st.markdown(
        f"""
        <section class="page-hero">
          <div class="eyebrow">{eyebrow}</div>
          <div class="hero-title">{title}</div>
          <div class="hero-copy">{subtitle}</div>
          <div class="hero-meta">
            <span class="hero-pill">TX-101</span>
            <span class="hero-pill">Power Distribution Transformer</span>
            <span class="hero-pill">Industrial Plant A</span>
          </div>
        </section>
        """,
        unsafe_allow_html=True,
    )
