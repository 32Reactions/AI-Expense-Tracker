from datetime import datetime, timedelta
import sqlite3
from flask import Flask, g, redirect, render_template, request, url_for

app = Flask(__name__)
app.config["DATABASE"] = "expenses.db"


def get_db():
    """Open one SQLite connection per request."""
    if "db" not in g:
        g.db = sqlite3.connect(app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_error):
    """Close DB connection after each request."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    """Create the table and seed a few rows for first-time users."""
    db = get_db()
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL
        )
        """
    )

    count = db.execute("SELECT COUNT(*) AS total FROM expenses").fetchone()["total"]
    if count == 0:
        sample_rows = [
            ("Coffee", 4.50, "Food", "2026-03-15"),
            ("Train ticket", 18.20, "Transport", "2026-03-14"),
            ("Streaming subscription", 11.99, "Entertainment", "2026-03-10"),
            ("Groceries", 42.35, "Food", "2026-03-12"),
        ]
        db.executemany(
            "INSERT INTO expenses (title, amount, category, date) VALUES (?, ?, ?, ?)",
            sample_rows,
        )
    db.commit()


def build_ai_insights(expenses, category_totals, total_spending):
    """Generate lightweight plain-English insights from available data."""
    if not expenses:
        return ["No expense data yet. Add your first item to unlock AI insights."]

    insights = []

    # Highest spending category
    if category_totals:
        top_category = max(category_totals, key=lambda row: row["total"])
        insights.append(
            f"You spend the most on {top_category['category']} (£{top_category['total']:.2f})."
        )

    # Largest single expense
    biggest = max(expenses, key=lambda row: row["amount"])
    insights.append(
        f"Your largest single expense is {biggest['title']} at £{biggest['amount']:.2f}."
    )

    # Recent week check
    seven_days_ago = (datetime.today() - timedelta(days=7)).date()
    recent_total = sum(
        row["amount"]
        for row in expenses
        if datetime.strptime(row["date"], "%Y-%m-%d").date() >= seven_days_ago
    )
    if recent_total > 0:
        insights.append(f"In the last 7 days, you've spent about £{recent_total:.2f}.")

    # Average expense size
    avg = total_spending / len(expenses)
    insights.append(f"Your average expense is £{avg:.2f}.")

    return insights


@app.route("/")
def index():
    db = get_db()
    init_db()

    expenses = db.execute(
        "SELECT id, title, amount, category, date FROM expenses ORDER BY date DESC, id DESC"
    ).fetchall()

    total_spending = db.execute(
        "SELECT COALESCE(SUM(amount), 0) AS total FROM expenses"
    ).fetchone()["total"]

    category_totals = db.execute(
        """
        SELECT category, SUM(amount) AS total
        FROM expenses
        GROUP BY category
        ORDER BY total DESC
        """
    ).fetchall()

    insights = build_ai_insights(expenses, category_totals, total_spending)

    return render_template(
        "index.html",
        expenses=expenses,
        total_spending=total_spending,
        category_totals=category_totals,
        insights=insights,
    )


@app.route("/add", methods=["POST"])
def add_expense():
    title = request.form.get("title", "").strip()
    amount = request.form.get("amount", "").strip()
    category = request.form.get("category", "").strip()
    date_value = request.form.get("date", "").strip()

    # Minimal validation to keep the app beginner-friendly.
    if not title or not amount or not category or not date_value:
        return redirect(url_for("index"))

    try:
        amount_float = float(amount)
        datetime.strptime(date_value, "%Y-%m-%d")
    except ValueError:
        return redirect(url_for("index"))

    db = get_db()
    db.execute(
        "INSERT INTO expenses (title, amount, category, date) VALUES (?, ?, ?, ?)",
        (title, amount_float, category, date_value),
    )
    db.commit()

    return redirect(url_for("index"))


if __name__ == "__main__":
    with app.app_context():
        init_db()
    app.run(debug=True)
