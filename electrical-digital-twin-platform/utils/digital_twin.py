from __future__ import annotations

from dataclasses import dataclass

import pandas as pd

from utils.analytics import category_from_score


@dataclass(frozen=True)
class TwinState:
    health_score: float
    load_kw: float
    voltage: float
    current: float
    status: str


@dataclass(frozen=True)
class DigitalTwin:
    asset_id: str
    asset_type: str
    location: str
    current_state: TwinState
    historical_state: TwinState
    future_state: TwinState


def build_digital_twin(df: pd.DataFrame, health_df: pd.DataFrame) -> DigitalTwin:
    current = df.tail(96)
    historical = df.head(max(96, min(len(df), 7 * 96)))
    future_health = float((health_df["health_score"].tail(168).mean() * 0.65) + (health_df["health_score"].tail(24).mean() * 0.35))
    return DigitalTwin(
        asset_id="TX-101",
        asset_type="Power Distribution Transformer",
        location="Industrial Plant A",
        current_state=_state(current, float(health_df["health_score"].iloc[-1])),
        historical_state=_state(historical, float(health_df["health_score"].head(min(len(health_df), 168)).mean())),
        future_state=_state(current, future_health),
    )


def _state(frame: pd.DataFrame, score: float) -> TwinState:
    return TwinState(
        health_score=score,
        load_kw=float(frame["active_power_kw"].mean()),
        voltage=float(frame["voltage"].mean()),
        current=float(frame["current"].mean()),
        status=category_from_score(score),
    )
