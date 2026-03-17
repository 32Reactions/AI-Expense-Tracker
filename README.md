# AI Expense Tracker (MVP)

AI Expense Tracker is a lightweight personal finance web app that helps users log expenses, review spending patterns, and get simple AI-style observations from their own data.

## Product Overview
This MVP focuses on a single job: helping a user build spending awareness quickly, without setup friction or complex budgeting workflows.

## Target User
- Individuals who want a simple daily expense tracker
- Early-stage budget beginners who prefer clarity over advanced finance features
- Users who need quick spend visibility by category

## Problem Statement
Many people know they overspend but do not have an easy, low-effort way to capture expenses and turn raw transactions into actionable insight.

## MVP Scope
1. Add an expense with title, amount, category, and date
2. View all expenses in a dashboard table
3. See total spending
4. See spending by category
5. View plain-English AI insights generated from current data

## Assumptions
- Users are comfortable entering expenses manually
- Category-level visibility is enough for a first version
- Lightweight heuristics can provide useful insights before integrating a full AI API
- Local-first storage (SQLite) is acceptable for MVP usage

## Success Metrics
- Expense capture rate: number of expenses added per active user
- Engagement: percentage of sessions with at least one new entry
- Insight usefulness signal: repeat visits after reviewing insights
- Data continuity: number of days with at least one logged expense

## v1 Trade-offs
- Chose local SQLite over accounts/cloud sync to keep setup simple
- Used rule-based insight generation instead of external AI to reduce cost and complexity
- Focused on core tracking and visibility, excluding budgets, alerts, and editing flows

## Future Roadmap
- Edit/delete expenses
- Category filters and date-range views
- Monthly trends and lightweight charts
- Budget targets with overspend alerts
- Optional LLM-powered insights and recommendations
- Authentication and cloud sync

## Tech Stack
- Python + Flask
- SQLite
- HTML/CSS/JavaScript

## Project Structure
- `app.py` - Flask backend, DB setup, routes, and insights logic
- `templates/base.html` - Shared layout + footer mention
- `templates/index.html` - Dashboard UI
- `static/styles.css` - App styling
- `static/script.js` - Small frontend helper for default date
- `requirements.txt` - Python dependencies
- `expenses.db` - SQLite database (auto-created on first run)

## Run Locally in VS Code
1. Open this folder in VS Code:
   - `/Users/32reactions/Documents/Product/Code`
2. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
python3 app.py
```

5. Open in your browser:
   - `http://127.0.0.1:5000`

## Notes for Beginners
- The database is seeded with sample expenses on first run.
- Delete `expenses.db` any time to reset data.
- The AI insights are intentionally simple Python logic so they are easy to understand and extend.
