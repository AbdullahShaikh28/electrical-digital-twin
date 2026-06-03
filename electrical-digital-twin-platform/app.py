from __future__ import annotations

import streamlit as st


pages = [
    st.Page("pages/00_Asset_Portfolio.py", title="Asset Portfolio", default=True),
    st.Page("pages/0_Executive_Dashboard.py", title="Executive Dashboard"),
    st.Page("pages/1_Electrical_Analytics.py", title="Electrical Analytics"),
    st.Page("pages/2_Asset_Health_Center.py", title="Asset Health Center"),
    st.Page("pages/3_Anomaly_Detection_Center.py", title="Anomaly Detection Center"),
    st.Page("pages/4_Predictive_Maintenance_Center.py", title="Predictive Maintenance Center"),
    st.Page("pages/5_AI_Recommendations_Center.py", title="AI Recommendations Center"),
    st.Page("pages/6_Data_Explorer.py", title="Data Explorer"),
    st.Page("pages/7_Digital_Twin_Console.py", title="Digital Twin Console"),
]

navigation = st.navigation(pages, position="sidebar")
navigation.run()
