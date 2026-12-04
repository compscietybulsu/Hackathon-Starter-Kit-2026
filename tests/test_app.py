"""Tests for app.logic and the Flask routes. No server, no browser needed.

Run from the repository root:

    python -m pytest
"""

from __future__ import annotations

import pytest

from app.logic import Config, summarize_checkins, verdict_for
from app.main import create_app


# ---- logic.py ----

def test_verdict_bands():
    assert verdict_for(9.0) == "great"
    assert verdict_for(7.0) == "great"
    assert verdict_for(5.5) == "okay"
    assert verdict_for(4.0) == "okay"
    assert verdict_for(2.0) == "rough"


def test_custom_thresholds():
    cfg = Config(great_min=9.0, okay_min=8.0)
    assert verdict_for(8.5, cfg) == "okay"


def test_empty_checkins():
    assert summarize_checkins([]) == {"count": 0, "average": None, "verdict": None, "recent": []}


def test_summary_averages_recent_window():
    cfg = Config(stats_window=3)
    stats = summarize_checkins([1.0, 5.0, 9.0, 10.0], cfg)
    assert stats["count"] == 4
    assert stats["average"] == 8.0  # mean of the last 3: 5, 9, 10
    assert stats["verdict"] == "great"
    assert stats["recent"] == [5.0, 9.0, 10.0]


# ---- main.py (Flask test client — still no real server) ----

@pytest.fixture
def client():
    app = create_app()
    app.config.update(TESTING=True)
    with app.test_client() as c:
        yield c


def test_index_serves_page(client):
    resp = client.get("/")
    assert resp.status_code == 200
    assert b"Mood Check" in resp.data


def test_check_endpoint_returns_verdict(client):
    resp = client.post("/api/check", json={"score": 8})
    assert resp.status_code == 200
    assert resp.get_json() == {"score": 8.0, "verdict": "great"}


def test_check_rejects_bad_input(client):
    assert client.post("/api/check", json={"score": "high"}).status_code == 400
    assert client.post("/api/check", json={"score": 42}).status_code == 400
    assert client.post("/api/check", data="not json").status_code == 400


def test_stats_reflects_submitted_scores(client):
    client.post("/api/check", json={"score": 2})
    client.post("/api/check", json={"score": 8})
    stats = client.get("/api/stats").get_json()
    assert stats["count"] == 2
    assert stats["average"] == 5.0
    assert stats["verdict"] == "okay"
