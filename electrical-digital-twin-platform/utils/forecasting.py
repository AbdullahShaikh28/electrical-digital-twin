from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor


def forecast_signal(df: pd.DataFrame, target: str, days: int) -> pd.DataFrame:
    hourly = df.set_index("timestamp").resample("1h").mean(numeric_only=True).dropna().reset_index()
    work = hourly[["timestamp", target]].copy()
    work["t"] = np.arange(len(work))
    work["hour"] = work["timestamp"].dt.hour
    work["dow"] = work["timestamp"].dt.dayofweek
    work["lag_24"] = work[target].shift(24)
    work["rolling_24"] = work[target].rolling(24).mean()
    work = work.dropna()
    features = ["t", "hour", "dow", "lag_24", "rolling_24"]
    model = RandomForestRegressor(n_estimators=180, random_state=42, min_samples_leaf=3)
    model.fit(work[features], work[target])
    future_rows = []
    history = list(work[target].tail(48))
    last_t = int(work["t"].iloc[-1])
    start = hourly["timestamp"].max() + pd.Timedelta(hours=1)
    for i, timestamp in enumerate(pd.date_range(start=start, periods=days * 24, freq="1h"), start=1):
        lag_24 = history[-24] if len(history) >= 24 else history[-1]
        rolling_24 = float(np.mean(history[-24:]))
        row = pd.DataFrame(
            [{"t": last_t + i, "hour": timestamp.hour, "dow": timestamp.dayofweek, "lag_24": lag_24, "rolling_24": rolling_24}]
        )
        pred = float(model.predict(row[features])[0])
        history.append(pred)
        future_rows.append({"timestamp": timestamp, "forecast": pred})
    forecast = pd.DataFrame(future_rows)
    residual = float((model.predict(work[features]) - work[target]).std())
    forecast["lower"] = forecast["forecast"] - 1.96 * residual
    forecast["upper"] = forecast["forecast"] + 1.96 * residual
    forecast["signal"] = target
    return forecast


def build_forecasts(df: pd.DataFrame, days: int) -> dict[str, pd.DataFrame]:
    return {
        "Future Power Consumption": forecast_signal(df, "active_power_kw", days),
        "Future Voltage Behaviour": forecast_signal(df, "voltage", days),
        "Future Current Behaviour": forecast_signal(df, "current", days),
    }
