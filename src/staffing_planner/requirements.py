"""Required agents and scheduled-agent conversion."""

from __future__ import annotations

import math


def required_agents(
    a: float,
    aht: float,
    target: float,
    answer_seconds: float,
    occupancy_cap: float,
    max_agents: int = 5000,
) -> int:
    """Return the smallest N with N > a, SL >= target and a / N <= cap.

    Uses one incremental Erlang B pass.

    Args:
        a: Traffic intensity in erlangs.
        aht: Average handle time in seconds.
        target: Service level target.
        answer_seconds: Answer-time threshold.
        occupancy_cap: Maximum occupancy.
        max_agents: Search cap.

    Returns:
        Required agents (0 when a is 0).

    Raises:
        ValueError: If the requirement exceeds max_agents.
    """
    if a <= 0:
        return 0
    b = 1.0
    for n in range(1, max_agents + 1):
        b = a * b / (n + a * b)
        if n <= a or a / n > occupancy_cap:
            continue
        c = n * b / (n - a * (1 - b))
        if 1 - c * math.exp(-(n - a) * answer_seconds / aht) >= target - 1e-12:
            return n
    raise ValueError(f"Requirement exceeds max_agents={max_agents}; check volumes or AHT.")


def scheduled_required(n_req: int, shrinkage: float) -> int:
    """Convert required agents to scheduled agents, covering shrinkage."""
    return math.ceil(round(n_req / (1 - shrinkage), 9))
