"""Public & Family Disaster Preparedness Simulator."""
from __future__ import annotations

import json
import os
from pathlib import Path

from flask import Flask, jsonify, render_template

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "game_data.json"
app = Flask(__name__)


def load_game_data() -> dict:
    with DATA_FILE.open("r", encoding="utf-8") as source:
        return json.load(source)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/game-data")
def game_data():
    response = jsonify(load_game_data())
    response.headers["Cache-Control"] = "public, max-age=300"
    return response


@app.get("/healthz")
def healthz():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
