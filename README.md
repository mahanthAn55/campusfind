# CampusFind
Campus lost and found: report, search, sort, match, claim, undo.

## Setup
    pip install -r requirements.txt
    python -m unittest        # tests for your DSA code
    python app.py             # http://127.0.0.1:5000
Set REVIEWER_PASSWORD (and SECRET_KEY) as environment variables. Never commit them.

## DSA logic
(Explain each structure in your own words, with complexity.)

## Deploy (Render)
Build: `pip install -r requirements.txt`  Start: `gunicorn app:app`
Note: SQLite data resets on Render's free tier after a redeploy or restart.

## Live URL
(add here)

## Help received
The app shell (Flask routes, templates, seed data, tests) was generated with Claude (AI). For dsa.py, Claude gave code templates, hints and corrections, and I filled in and typed the code.