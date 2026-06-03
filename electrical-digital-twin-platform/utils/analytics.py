from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class ExecutiveMetrics:
    health_score: float
    total_energy_kwh: float
    peak_load_kw: float
    avg_voltage: float
    avg_current: float
    avg_active_power_kw: float
    avg_reactive_power_kvar: float
    risk_level: str


def compute_executive_metrics(df: pd.DataFrame, health_df: pd.DataFrame) -> ExecutiveMetrics:
    score = float(health_df["health_score"].iloc[-1])
    return ExecutiveMetrics(
        health_score=score,
        total_energy_kwh=float(df["energy_kwh"].sum()),
        peak_load_kw=float(df["active_power_kw"].max()),
        avg_voltage=float(df["voltage"].mean()),
        avg_current=float(df["current"].mean()),
        avg_active_power_kw=float(df["active_power_kw"].mean()),
        avg_reactive_power_kvar=float(df["reactive_power_kvar"].mean()),
        risk_level=risk_from_score(score),
    )


def risk_from_score(score: float) -> str:
    if score >= 90:
        return "Low"
    if score >= 70:
        return "Medium"
    return "High"


def category_from_score(score: float) -> str:
    if score >= 90:
        return "Healthy"
    if score >= 70:
        return "Warning"
    return "Critical"


def compute_load_metrics(df: pd.DataFrame) -> dict[str, float]:
    peak = float(df["active_power_kw"].max())
    avg = float(df["active_power_kw"].mean())
    return {"Peak Load": peak, "Average Load": avg, "Load Factor": float(avg / peak if peak else 0)}


def voltage_stability_index(df: pd.DataFrame) -> float:
    deviation = df["voltage_deviation_pct"].mean()
    volatility = df["voltage"].pct_change().abs().mean() * 100
    return float(np.clip(100 - deviation * 4 - volatility * 30, 0, 100))


def generate_electrical_insights(df: pd.DataFrame) -> list[str]:
    insights: list[str] = []
    voltage_index = voltage_stability_index(df)
    load = compute_load_metrics(df)
    pf = df["power_factor"].mean()
    if voltage_index < 85:
        insights.append("Voltage stability is below the preferred enterprise threshold; review tap settings and upstream supply quality.")
    else:
        insights.append("Voltage profile is stable across the selected telemetry window.")
    if load["Load Factor"] > 0.72:
        insights.append("Load factor indicates sustained high utilization; maintenance scheduling should avoid production peaks.")
    else:
        insights.append("Load utilization has enough headroom for standard preventive maintenance windows.")
    if pf < 0.9:
        insights.append("Power factor is trending below optimal range; reactive compensation may improve electrical efficiency.")
    insights.append(f"Peak demand reached {load['Peak Load']:.2f} kW with average demand of {load['Average Load']:.2f} kW.")
    return insights


def data_quality_summary(df: pd.DataFrame) -> dict[str, float]:
    return {
        "Rows": float(len(df)),
        "Columns": float(len(df.columns)),
        "Missing Values": float(df.isna().sum().sum()),
        "Duplicate Records": float(df.duplicated().sum()),
        "Telemetry Start": df["timestamp"].min(),
        "Telemetry End": df["timestamp"].max(),
    }
