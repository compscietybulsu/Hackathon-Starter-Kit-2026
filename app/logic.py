"""The decisions your app makes, as pure functions.

Nothing here opens a socket, reads a request, or renders HTML. That is what
makes it testable: feed it values, assert on the values that come back.

Replace this with your own logic — the mood checker below is only here to
show the shape: a pure ``logic.py``, a thin ``main.py``, tests that need no
server.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Config:
    """Every tunable value, in one place instead of scattered through the code."""

    # Mood score (0..10) bands. Three bands, not two: a single threshold makes
    # the verdict flip on the smallest input change.
    great_min: float = 7.0
    okay_min: float = 4.0
    # How many check-ins to average before reporting stats.
    stats_window: int = 10


def verdict_for(score: float, config: Config | None = None) -> str:
    """Map a 0..10 mood score to a verdict string."""
    config = config or Config()
    if score >= config.great_min:
        return "great"
    if score >= config.okay_min:
        return "okay"
    return "rough"


def summarize_checkins(scores: list[float], config: Config | None = None) -> dict:
    """Aggregate raw scores into stats the UI can render without thinking.

    Returns a dict with ``count``, ``average`` (rounded), ``verdict`` for the
    average, and the ``recent`` window of scores.
    """
    config = config or Config()
    if not scores:
        return {"count": 0, "average": None, "verdict": None, "recent": []}

    window = scores[-config.stats_window :]
    average = sum(window) / len(window)
    return {
        "count": len(scores),
        "average": round(average, 2),
        "verdict": verdict_for(average, config),
        "recent": window,
    }
