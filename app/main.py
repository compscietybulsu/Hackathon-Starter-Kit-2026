"""Flask entry point — all I/O lives here, none of the decisions.

Run from the repository root:

    python -m app.main            # http://127.0.0.1:5000
    python -m app.main --port 5001
"""

from __future__ import annotations

import argparse

from flask import Flask, jsonify, render_template_string, request

from .logic import Config, summarize_checkins, verdict_for

PAGE = """<!doctype html>
<html><head><title>Mood Check</title>
<style>body{font-family:system-ui;max-width:32rem;margin:3rem auto;padding:0 1rem}
button{padding:.5rem 1rem}output{margin-left:1rem;font-weight:bold}</style>
</head><body>
<h1>Mood Check</h1>
<p>Rate your day 0–10, see the verdict. Replace this page with your app.</p>
<form id="f">
  <input name="score" type="number" min="0" max="10" step="0.5" value="7" required>
  <button>Check</button><output id="v"></output>
</form>
<p id="stats"></p>
<script>
const scores = [];
document.getElementById('f').onsubmit = async (e) => {
  e.preventDefault();
  const score = parseFloat(new FormData(e.target).get('score'));
  const r = await fetch('/api/check', {method:'POST', headers:{'Content-Type':'application/json'},
    body: JSON.stringify({score})});
  const j = await r.json();
  scores.push(score);
  document.getElementById('v').textContent = j.verdict;
  const s = await (await fetch('/api/stats')).json();
  document.getElementById('stats').textContent =
    s.count ? `check-ins: ${s.count}, average: ${s.average} (${s.verdict})` : '';
};
</script>
</body></html>"""


def create_app(config: Config | None = None) -> Flask:
    """Application factory. Tests use this; ``main`` below wires the server."""
    app = Flask(__name__)
    cfg = config or Config()
    scores: list[float] = []

    @app.get("/")
    def index():
        return render_template_string(PAGE)

    @app.post("/api/check")
    def check():
        data = request.get_json(silent=True) or {}
        try:
            score = float(data["score"])
        except (KeyError, TypeError, ValueError):
            return jsonify({"error": "score must be a number"}), 400
        if not 0 <= score <= 10:
            return jsonify({"error": "score must be between 0 and 10"}), 400
        scores.append(score)
        return jsonify({"score": score, "verdict": verdict_for(score, cfg)})

    @app.get("/api/stats")
    def stats():
        return jsonify(summarize_checkins(scores, cfg))

    return app


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Mini-hackathon starter app")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=5000)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    # Never bind 0.0.0.0 by default: this is a hackathon prototype, not a
    # service. Exposing it would share whatever it does with the network.
    create_app().run(host=args.host, port=args.port, debug=True)


if __name__ == "__main__":
    main()
