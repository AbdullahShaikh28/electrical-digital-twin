from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

FEATURES = ["voltage", "current", "active_power_kw", "reactive_power_kvar", "energy_kwh", "power_factor"]


def detect_anomalies(df: pd.DataFrame) -> pd.DataFrame:
    data = df.copy()
    sample = data[FEATURES].replace([np.inf, -np.inf], np.nan).dropna()
    scaler = StandardScaler()
    matrix = scaler.fit_transform(sample)
    model = IsolationForest(n_estimators=220, contamination=0.025, random_state=42)
    labels = model.fit_predict(matrix)
    scores = model.decision_function(matrix)
    result = data.loc[sample.index].copy()
    result["is_anomaly"] = labels == -1
    result["anomaly_score"] = -scores
    anomalies = result[result["is_anomaly"]].copy()
    if anomalies.empty:
        return anomalies.assign(anomaly_type=[], severity=[], explanation=[])
    anomalies["anomaly_type"] = anomalies.apply(classify_anomaly, axis=1, reference=data)
    anomalies["severity"] = pd.qcut(anomalies["anomaly_score"].rank(method="first"), 3, labels=["Medium", "High", "Critical"])
    anomalies["explanation"] = anomalies.apply(explain_anomaly, axis=1)
    return anomalies


def classify_anomaly(row: pd.Series, reference: pd.DataFrame) -> str:
    if row["voltage"] > reference["voltage"].quantile(0.985):
        return "Voltage Spike"
    if row["voltage"] < reference["voltage"].quantile(0.015):
        return "Voltage Drop"
    if row["current"] > reference["current"].quantile(0.985):
        return "Current Surge"
    if row["reactive_power_kvar"] > reference["reactive_power_kvar"].quantile(0.985):
        return "Reactive Power Anomaly"
    return "Abnormal Consumption"


def explain_anomaly(row: pd.Series) -> str:
    details = {
        "Voltage Spike": "Measured voltage exceeded the learned operating envelope and may stress insulation systems.",
        "Voltage Drop": "Voltage sag detected; possible upstream instability, high loading, or connection degradation.",
        "Current Surge": "Current exceeded expected demand behavior and may indicate overload or transient equipment stress.",
        "Reactive Power Anomaly": "Reactive demand moved outside normal range, suggesting efficiency or compensation issues.",
        "Abnormal Consumption": "Energy consumption pattern diverged from expected time-series behavior.",
    }
    return details.get(row["anomaly_type"], "Telemetry behavior diverged from the learned operating profile.")
