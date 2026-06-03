from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class Recommendation:
    priority: str
    recommendation: str
    impact: str
    action: str


def build_recommendations(df: pd.DataFrame, health_df: pd.DataFrame, components: dict[str, float]) -> list[Recommendation]:
    recs: list[Recommendation] = []
    health = float(health_df["health_score"].iloc[-1])
    load_pct = float(df["load_pct"].tail(96).mean())
    voltage_std = float(df["voltage"].tail(96).std())
    pf = float(df["power_factor"].tail(96).mean())
    reactive_ratio = float((df["reactive_power_kvar"].mean() / df["active_power_kw"].mean()))

    if health < 70:
        recs.append(Recommendation("Critical", "Asset health is below the acceptable operating threshold.", "Elevated outage and degradation risk.", "Inspect asset within the next 7 days."))
    elif health < 90:
        recs.append(Recommendation("High", "Asset is showing early degradation indicators.", "Maintenance risk is increasing.", "Schedule preventive inspection within the next 14 days."))
    else:
        recs.append(Recommendation("Low", "Asset is operating in a healthy condition band.", "Normal operating risk.", "Continue standard monitoring cadence."))
    if load_pct > 80:
        recs.append(Recommendation("High", "Asset operating near peak capacity.", "Thermal stress and accelerated aging risk.", "Review load balancing and production scheduling."))
    if voltage_std > 3:
        recs.append(Recommendation("Medium", "Voltage instability observed.", "Sensitive connected systems may experience stress.", "Review upstream supply quality and tap changer settings."))
    if pf < 0.9 or reactive_ratio > 0.28:
        recs.append(Recommendation("Medium", "Reactive power indicates possible efficiency issues.", "Higher losses and reduced capacity margin.", "Evaluate capacitor bank or reactive compensation settings."))
    weakest = min(components, key=components.get)
    recs.append(Recommendation("Medium", f"{weakest} is the weakest health component.", "This factor is limiting the overall health score.", "Prioritize engineering review around this condition driver."))
    recs.append(Recommendation("Low", "Predictive maintenance model should be retrained after major operating changes.", "Maintains model confidence as production patterns shift.", "Refresh models after asset upgrades or major load additions."))
    return recs
