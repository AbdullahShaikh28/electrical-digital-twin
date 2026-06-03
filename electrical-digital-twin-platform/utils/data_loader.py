from __future__ import annotations

import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

RAW_DIR = Path("data/raw")
ZIP_NAME = "individual_household_electric_power_consumption.zip"
TXT_NAME = "household_power_consumption.txt"


@st.cache_data(show_spinner="Loading electrical asset telemetry...")
def load_asset_telemetry() -> pd.DataFrame:
    raw = _read_source_data()
    df = _normalize_columns(raw)
    df = _engineer_features(df)
    return df.sort_values("timestamp").reset_index(drop=True)


def _read_source_data() -> pd.DataFrame:
    zip_path = RAW_DIR / ZIP_NAME
    txt_path = RAW_DIR / TXT_NAME
    if zip_path.exists():
        with zipfile.ZipFile(zip_path) as archive:
            member = next((name for name in archive.namelist() if name.endswith(".txt")), archive.namelist()[0])
            with archive.open(member) as file:
                return pd.read_csv(file, sep=";", na_values=["?", "nan"], low_memory=False)
    if txt_path.exists():
        return pd.read_csv(txt_path, sep=";", na_values=["?", "nan"], low_memory=False)
    return _synthetic_transformer_telemetry()


def _normalize_columns(raw: pd.DataFrame) -> pd.DataFrame:
    data = raw.copy()
    if {"Date", "Time"}.issubset(data.columns):
        data["timestamp"] = pd.to_datetime(
            data["Date"].astype(str) + " " + data["Time"].astype(str),
            dayfirst=True,
            errors="coerce",
        )
        data = data.rename(
            columns={
                "Global_active_power": "active_power_kw",
                "Global_reactive_power": "reactive_power_kvar",
                "Voltage": "voltage",
                "Global_intensity": "current",
                "Sub_metering_1": "feeder_a_kwh",
                "Sub_metering_2": "feeder_b_kwh",
                "Sub_metering_3": "feeder_c_kwh",
            }
        )
    for column in data.columns:
        if column != "timestamp":
            data[column] = pd.to_numeric(data[column], errors="coerce")
    expected = ["active_power_kw", "reactive_power_kvar", "voltage", "current"]
    data = data.dropna(subset=["timestamp"])
    data = data.set_index("timestamp").sort_index()
    data[expected] = data[expected].interpolate(limit_direction="both")
    data = data[expected + [c for c in ["feeder_a_kwh", "feeder_b_kwh", "feeder_c_kwh"] if c in data.columns]]
    if len(data) > 60000:
        data = data.resample("30min").mean(numeric_only=True)
    else:
        data = data.resample("15min").mean(numeric_only=True)
    data = data.interpolate(limit_direction="both").reset_index()
    return data


def _engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["asset_id"] = "TX-101"
    out["energy_kwh"] = out["active_power_kw"].clip(lower=0) * _interval_hours(out["timestamp"])
    out["apparent_power_kva"] = np.sqrt(out["active_power_kw"] ** 2 + out["reactive_power_kvar"] ** 2)
    out["power_factor"] = (out["active_power_kw"] / out["apparent_power_kva"].replace(0, np.nan)).clip(0, 1).fillna(0)
    out["load_pct"] = (out["active_power_kw"] / max(out["active_power_kw"].quantile(0.99), 0.1) * 100).clip(0, 140)
    out["voltage_deviation_pct"] = ((out["voltage"] - 240).abs() / 240 * 100)
    out["current"] = out["current"].fillna(out["active_power_kw"] * 1000 / out["voltage"].replace(0, np.nan)).interpolate()
    out["hour"] = out["timestamp"].dt.hour
    out["day"] = out["timestamp"].dt.date.astype(str)
    return out


def _interval_hours(ts: pd.Series) -> float:
    delta = ts.sort_values().diff().dt.total_seconds().median()
    if pd.isna(delta) or delta <= 0:
        return 0.25
    return float(delta / 3600)


def _synthetic_transformer_telemetry(rows: int = 90 * 96) -> pd.DataFrame:
    rng = np.random.default_rng(42)
    idx = pd.date_range(end=pd.Timestamp.now().floor("15min"), periods=rows, freq="15min")
    hour = idx.hour.to_numpy()
    daily = 1.0 + 0.35 * np.sin((hour - 7) / 24 * 2 * np.pi) + 0.18 * np.sin((hour - 18) / 24 * 2 * np.pi)
    weekly = 1 + 0.08 * np.sin(np.arange(rows) / (96 * 7) * 2 * np.pi)
    active = np.maximum(40, 210 * daily * weekly + rng.normal(0, 13, rows))
    reactive = np.maximum(6, active * (0.22 + rng.normal(0, 0.025, rows)))
    voltage = 240 + rng.normal(0, 2.2, rows) - (active - active.mean()) * 0.012
    current = active * 1000 / (np.sqrt(3) * voltage * 0.91) + rng.normal(0, 1.8, rows)
    anomaly_idx = rng.choice(rows, size=max(18, rows // 220), replace=False)
    active[anomaly_idx] *= rng.uniform(1.25, 1.75, len(anomaly_idx))
    voltage[anomaly_idx[: len(anomaly_idx) // 2]] -= rng.uniform(8, 18, len(anomaly_idx) // 2)
    reactive[anomaly_idx] *= rng.uniform(1.2, 1.7, len(anomaly_idx))
    return pd.DataFrame(
        {
            "timestamp": idx,
            "active_power_kw": active,
            "reactive_power_kvar": reactive,
            "voltage": voltage,
            "current": current,
        }
    )
