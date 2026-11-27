"""Configuration."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Config:
    """Planning configuration.

    Attributes:
        interval_minutes: Interval length, one of 15, 30, 60.
        service_level: Target share answered within answer_seconds, in (0, 1).
        answer_seconds: Answer-time threshold in seconds.
        default_aht_seconds: AHT used when the data has none.
        shrinkage: Share of paid time agents are unavailable, in [0, 0.9].
        occupancy_cap: Maximum occupancy, in (0, 1].
        history_weeks: Number of same-weekday occurrences averaged.
        horizon_days: Forecast length in days.
        over_factor: Overstaffing threshold multiplier.
        hourly_cost: Loaded cost per paid hour.
        fte_hours_per_week: Hours per FTE per week.
        exclude_dates: Dates removed from history.
        channel: Optional channel filter.
        max_agents: Safety cap for the agent search.
    """

    interval_minutes: int = 30
    service_level: float = 0.80
    answer_seconds: float = 20
    default_aht_seconds: float = 300
    shrinkage: float = 0.30
    occupancy_cap: float = 0.85
    history_weeks: int = 4
    horizon_days: int = 7
    over_factor: float = 1.25
    hourly_cost: float = 25.0
    fte_hours_per_week: float = 40
    exclude_dates: frozenset[date] = frozenset()
    channel: str | None = None
    max_agents: int = 5000

    def __post_init__(self) -> None:
        checks = [
            (self.interval_minutes in (15, 30, 60), "interval_minutes must be 15, 30 or 60"),
            (0 < self.service_level < 1, "service_level must be in (0, 1)"),
            (self.answer_seconds >= 0, "answer_seconds must be >= 0"),
            (self.default_aht_seconds > 0, "default_aht_seconds must be > 0"),
            (0 <= self.shrinkage <= 0.9, "shrinkage must be in [0, 0.9]"),
            (0 < self.occupancy_cap <= 1, "occupancy_cap must be in (0, 1]"),
            (self.history_weeks >= 1, "history_weeks must be >= 1"),
            (self.horizon_days >= 1, "horizon_days must be >= 1"),
            (self.fte_hours_per_week > 0, "fte_hours_per_week must be > 0"),
            (self.max_agents >= 1, "max_agents must be >= 1"),
        ]
        for ok, msg in checks:
            if not ok:
                raise ValueError(msg)
