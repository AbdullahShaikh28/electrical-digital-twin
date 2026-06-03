from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

TEMPLATE = "plotly_dark"
COLORS = ["#3dd6d0", "#5ee089", "#f5ba42", "#ff6b6b", "#8fb3ff"]


def _layout(fig: go.Figure, title: str, y_title: str | None = None) -> go.Figure:
    fig.update_layout(
        template=TEMPLATE,
        title=title,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#e7eef6",
        margin=dict(l=20, r=20, t=55, b=30),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        yaxis_title=y_title,
    )
    fig.update_xaxes(gridcolor="rgba(149,166,184,.16)")
    fig.update_yaxes(gridcolor="rgba(149,166,184,.16)")
    return fig


def line_chart(df: pd.DataFrame, x: str, y: list[str], title: str, y_title: str | None = None) -> go.Figure:
    fig = go.Figure()
    for i, column in enumerate(y):
        fig.add_trace(go.Scatter(x=df[x], y=df[column], mode="lines", name=column.replace("_", " ").title(), line=dict(color=COLORS[i % len(COLORS)], width=2)))
    return _layout(fig, title, y_title)


def histogram(df: pd.DataFrame, column: str, title: str) -> go.Figure:
    fig = px.histogram(df, x=column, nbins=60, color_discrete_sequence=[COLORS[0]], template=TEMPLATE)
    return _layout(fig, title)


def gauge_chart(value: float, title: str) -> go.Figure:
    color = "#5ee089" if value >= 90 else "#f5ba42" if value >= 70 else "#ff6b6b"
    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=value,
            number={"suffix": "/100"},
            gauge={
                "axis": {"range": [0, 100]},
                "bar": {"color": color},
                "bgcolor": "rgba(19,35,49,.65)",
                "bordercolor": "#243847",
                "steps": [
                    {"range": [0, 70], "color": "rgba(255,107,107,.2)"},
                    {"range": [70, 90], "color": "rgba(245,186,66,.2)"},
                    {"range": [90, 100], "color": "rgba(94,224,137,.2)"},
                ],
            },
            title={"text": title},
        )
    )
    return _layout(fig, title)


def correlation_heatmap(df: pd.DataFrame) -> go.Figure:
    cols = ["active_power_kw", "reactive_power_kvar", "voltage", "current", "energy_kwh", "power_factor", "load_pct"]
    corr = df[cols].corr()
    fig = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r", zmin=-1, zmax=1, template=TEMPLATE)
    return _layout(fig, "Correlation Heatmap")


def status_bar(scores: dict[str, float]) -> go.Figure:
    fig = go.Figure(go.Bar(x=list(scores.values()), y=list(scores.keys()), orientation="h", marker_color=COLORS))
    fig.update_xaxes(range=[0, 100])
    return _layout(fig, "Component Scores", "Score")


def forecast_chart(history: pd.DataFrame, forecast: pd.DataFrame, target: str, title: str) -> go.Figure:
    hist = history.set_index("timestamp").resample("1h").mean(numeric_only=True).tail(240).reset_index()
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=hist["timestamp"], y=hist[target], mode="lines", name="Historical", line=dict(color=COLORS[0])))
    fig.add_trace(go.Scatter(x=forecast["timestamp"], y=forecast["forecast"], mode="lines", name="Forecast", line=dict(color=COLORS[2])))
    fig.add_trace(go.Scatter(x=forecast["timestamp"], y=forecast["upper"], mode="lines", name="Upper", line=dict(width=0), showlegend=False))
    fig.add_trace(go.Scatter(x=forecast["timestamp"], y=forecast["lower"], mode="lines", name="Confidence", fill="tonexty", line=dict(width=0), fillcolor="rgba(245,186,66,.18)"))
    return _layout(fig, title)
