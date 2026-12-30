# CampusFind
Campus lost and found: report, search, sort, match, claim, undo.

## Setup
    pip install -r requirements.txt
    python -m unittest        # tests for your DSA code
    python app.py             # http://127.0.0.1:5000
Set REVIEWER_PASSWORD (and SECRET_KEY) as environment variables. Never commit them.

## DSA logic
Linked List: Stores and manages lost-and-found item records dynamically.
Hash Table: Helps retrieve items quickly using a key such as item ID.
Stack: Stores recent operations and supports last-in, first-out processing.
Queue: Maintains items or requests in first-in, first-out order.
Searching: Finds items based on details such as name or category.
Sorting: Arranges items in a required order for easier viewing.
Matching: Compares lost-item and found-item details to identify possible matches.

## Deploy (Render)
Build: `pip install -r requirements.txt`  Start: `gunicorn app:app`
Note: SQLite data resets on Render's free tier after a redeploy or restart.

## Live URL
https://campusfind-skzd.onrender.com

## Help received
The app shell (Flask routes, templates, seed data, tests) was generated with Claude (AI). For dsa.py, Claude gave code templates, hints and corrections, and I filled in and typed the code.