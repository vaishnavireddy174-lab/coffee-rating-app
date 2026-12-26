r"""Coffee Rating (starter). Complete every TODO, then delete the TODO comments.

Run it:
    Windows:        python -m venv .venv
                    .venv\Scripts\python -m pip install -r requirements.txt
                    .venv\Scripts\python app.py
    macOS / Linux:  python3 -m venv .venv
                    .venv/bin/python -m pip install -r requirements.txt
                    .venv/bin/python app.py
Then open http://127.0.0.1:5000
"""
import os
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, jsonify

HERE = Path(__file__).parent
DB_PATH = HERE / "coffee.db"

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect(DB_PATH, timeout=10)   # waits up to 10 s if another request is writing
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_db()) as conn, conn:
        conn.executescript((HERE / "schema.sql").read_text(encoding="utf-8"))


@app.get("/")
def home():
    return app.send_static_file("index.html")


@app.get("/items")
def list_items():
    # TODO: return every item (id, name, votes) as a JSON list, highest votes first
    return jsonify({"error": "GET /items is not written yet"}), 501


@app.post("/items/<int:item_id>/vote")
def vote(item_id):
    # TODO: add one vote with ONE statement:  UPDATE items SET votes = votes + 1 WHERE id = ?
    #       (do not SELECT the count, add one in Python and write it back: atomic_updates.md shows why)
    # TODO: if cursor.rowcount == 0 the id does not exist: return {"error": "..."} with status 404
    # TODO: otherwise read the item back and return it as JSON: {"id": ..., "name": ..., "votes": ...}
    return jsonify({"error": "POST /items/<id>/vote is not written yet"}), 501


init_db()

if __name__ == "__main__":
    app.run(debug=True, port=int(os.environ.get("PORT", "5000")))
