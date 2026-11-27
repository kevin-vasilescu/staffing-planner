"""Pure Erlang B/C math using the stable recursion (no factorials)."""

from __future__ import annotations

import math


def erlang_b(n: int, a: float) -> float:
    """Return the Erlang B blocking probability.

    Args:
        n: Number of agents (>= 0).
        a: Traffic intensity in erlangs.

    Returns:
        Blocking probability B(n, a).
    """
    b = 1.0
    for k in range(1, n + 1):
        b = a * b / (k + a * b)
    return b


def erlang_c(n: int, a: float) -> float:
    """Return the Erlang C probability that a contact waits.

    Args:
        n: Number of agents.
        a: Traffic intensity in erlangs.

    Returns:
        Probability of waiting; 1.0 when the queue is unstable (n <= a).
    """
    if n <= a:
        return 1.0
    b = erlang_b(n, a)
    return n * b / (n - a * (1 - b))


def service_level(n: int, a: float, aht: float, answer_seconds: float) -> float:
    """Return the share of contacts answered within answer_seconds.

    Args:
        n: Number of agents.
        a: Traffic intensity in erlangs.
        aht: Average handle time in seconds.
        answer_seconds: Answer-time threshold.

    Returns:
        Service level in [0, 1]; 0 when unstable.
    """
    if n <= a:
        return 0.0
    return 1 - erlang_c(n, a) * math.exp(-(n - a) * answer_seconds / aht)


def average_speed_of_answer(n: int, a: float, aht: float) -> float | None:
    """Return the average speed of answer in seconds, or None if unstable."""
    if n <= a:
        return None
    return erlang_c(n, a) * aht / (n - a)


def occupancy(n: int, a: float) -> float | None:
    """Return occupancy a / n, or None when n is 0."""
    return a / n if n > 0 else None
