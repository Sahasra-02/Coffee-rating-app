from flask import Flask, render_template, jsonify
import sqlite3
import os

app = Flask(__name__)

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "coffee.db")


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the coffees table and seed it with starting data (only once)."""
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS coffees (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            icon TEXT NOT NULL,
            votes INTEGER NOT NULL DEFAULT 0
        )
    """)
    conn.commit()

    # Only seed if the table is empty, so we don't reset votes on every restart
    existing = conn.execute("SELECT COUNT(*) AS count FROM coffees").fetchone()
    if existing["count"] == 0:
        seed_data = [
            ("Ethiopian Yirgacheffe", "Bright and floral with notes of jasmine and citrus.", "bean", 125),
            ("Sumatra Mandheling", "Earthy and full-bodied with low acidity and herbal notes.", "bean", 150),
            ("Cold Brew Nitro", "Smooth, creamy, nitrogen-infused cold brew with natural sweetness.", "cold", 120),
            ("Vanilla Latte", "Espresso with steamed milk and a rich vanilla finish.", "latte", 125),
            ("Mexican Chiapas", "Balanced and mildly sweet with nutty, chocolate undertones.", "bean", 120),
            ("Cold Brew", "Slow-steeped, bold, and easier on the stomach than hot brew.", "cold", 50),
            ("Pour Over", "Clean and crisp, highlighting the bean's natural flavor.", "cup", 40),
        ]
        conn.executemany(
            "INSERT INTO coffees (name, description, icon, votes) VALUES (?, ?, ?, ?)",
            seed_data,
        )
        conn.commit()
    conn.close()


@app.route("/")
def index():
    conn = get_db_connection()
    coffees = conn.execute("SELECT * FROM coffees ORDER BY id").fetchall()
    conn.close()
    return render_template("index.html", coffees=coffees)


@app.route("/vote/<int:coffee_id>", methods=["POST"])
def vote(coffee_id):
    """Increment the vote count for a coffee and return the new total as JSON."""
    conn = get_db_connection()
    conn.execute("UPDATE coffees SET votes = votes + 1 WHERE id = ?", (coffee_id,))
    conn.commit()
    updated = conn.execute("SELECT votes FROM coffees WHERE id = ?", (coffee_id,)).fetchone()
    conn.close()

    if updated is None:
        return jsonify({"error": "Coffee not found"}), 404

    return jsonify({"id": coffee_id, "votes": updated["votes"]})


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
