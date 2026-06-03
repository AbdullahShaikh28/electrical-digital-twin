from __future__ import annotations

import numpy as np
import pandas as pd

from utils.analytics import category_from_score

WEIGHTS = {
    "Voltage Stability": 0.25,
    "Load Factor": 0.22,
    "Power Quality": 0.2,
    "Consumption Stability": 0.18,
    "Operational Consistency": 0.15,
}


def compute_health_scores(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, float]]:
    hourly = df.set_index("timestamp").resample("1h").mean(numeric_only=True).dropna().reset_index()
    rolling = hourly.copy()
    rolling["voltage_stability"] = 100 - (rolling["voltage"].rolling(24, min_periods=3).std().fillna(0) * 7)
    rolling["load_factor_score"] = 100 - (rolling["load_pct"].rolling(24, min_periods=3).mean().sub(72).clip(lower=0) * 1.15)
    rolling["power_quality"] = rolling["power_factor"].rolling(24, min_periods=3).mean().fillna(0.95) * 100
    rolling["consumption_stability"] = 100 - (
        rolling["active_power_kw"].rolling(24, min_periods=3).std()
        / rolling["active_power_kw"].rolling(24, min_periods=3).mean()
        * 100
    ).fillna(0)
    rolling["operational_consistency"] = 100 - rolling["current"].rolling(24, min_periods=3).std().fillna(0) * 0.9
    score_columns = {
        "Voltage Stability": "voltage_stability",
        "Load Factor": "load_factor_score",
        "Power Quality": "power_quality",
        "Consumption Stability": "consumption_stability",
        "Operational Consistency": "operational_consistency",
    }
    for column in score_columns.values():
        rolling[column] = rolling[column].clip(0, 100)
    rolling["health_score"] = sum(rolling[col] * WEIGHTS[name] for name, col in score_columns.items()).clip(0, 100)
    rolling["category"] = rolling["health_score"].apply(category_from_score)
    latest = rolling.iloc[-1]
    components = {name: float(latest[col]) for name, col in score_columns.items()}
    return rolling, components


def explain_health(score: float) -> str:
    if score >= 90:
        return "The asset is operating within healthy limits with stable loading and voltage behavior."
    if score >= 70:
        return "The asset shows early warning indicators. Preventive inspection is recommended during the next maintenance window."
    return "The asset is in a critical operating band. Immediate engineering review and load assessment are recommended."
