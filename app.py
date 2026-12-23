
import os
import sqlite3
from flask import Flask, request, redirect, render_template, url_for

app = Flask(__name__)

DB_PATH = os.environ.get("DB_PATH", "expenses.db")


def get_db():
    folder = os.path.dirname(DB_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL
            )
        """)


@app.route("/")
def home():
    with get_db() as conn:
        expenses = conn.execute(
            "SELECT * FROM expenses ORDER BY id DESC"
        ).fetchall()

        total = conn.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM expenses"
        ).fetchone()[0]

        count = conn.execute(
            "SELECT COUNT(*) FROM expenses"
        ).fetchone()[0]

    return render_template(
        "index.html",
        expenses=expenses,
        total=total,
        count=count
    )


@app.route("/add", methods=["POST"])
def add_expense():
    title = request.form.get("title", "").strip()
    category = request.form.get("category", "").strip()

    try:
        amount = float(request.form.get("amount", 0))
    except ValueError:
        return redirect(url_for("home"))

    if title and category and amount > 0:
        with get_db() as conn:
            conn.execute(
                """INSERT INTO expenses (title, amount, category)
                   VALUES (?, ?, ?)""",
                (title, amount, category)
            )

    return redirect(url_for("home"))


@app.route("/edit/<int:expense_id>", methods=["POST"])
def edit_expense(expense_id):
    title = request.form.get("title", "").strip()
    category = request.form.get("category", "").strip()

    try:
        amount = float(request.form.get("amount", 0))
    except ValueError:
        return redirect(url_for("home"))

    if title and category and amount > 0:
        with get_db() as conn:
            conn.execute(
                """UPDATE expenses
                   SET title = ?, amount = ?, category = ?
                   WHERE id = ?""",
                (title, amount, category, expense_id)
            )

    return redirect(url_for("home"))


@app.route("/delete/<int:expense_id>", methods=["POST"])
def delete_expense(expense_id):
    with get_db() as conn:
        conn.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,)
        )

    return redirect(url_for("home"))


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)
