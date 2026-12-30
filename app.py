import os, sqlite3, time
from datetime import date
from flask import Flask, g, render_template, request, redirect, url_for, flash, session, abort
import dsa, seed

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(24)
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
FIELDS = ("name", "category", "description", "location", "date", "type")
CATEGORIES = seed.CATEGORIES
seed.init()

def db():
    if "db" not in g:
        g.db = sqlite3.connect(seed.DB); g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close(_):
    if "db" in g: g.db.close()

def run(sql, *a):
    cur = db().execute(sql, a); db().commit(); return cur

def records():
    """SQLite only stores data; your linked list manages it."""
    l = dsa.LinkedList()
    for r in db().execute("SELECT * FROM items WHERE deleted_at IS NULL ORDER BY id"):
        l.append(dict(r))
    return l

def norm(s): return " ".join(s.lower().split())

@app.errorhandler(NotImplementedError)
def todo(e):
    return render_template("todo.html", what=str(e))

@app.route("/")
def index():
    a, items = request.args, records().to_list()
    q, key, exact = a.get("q", ""), a.get("sort", ""), a.get("exact", "").strip()
    if exact:
        by_id, by_name = dsa.HashTable(1009), dsa.HashTable(1009)
        for r in items:
            by_id.put(str(r["id"]), r)
            by_name.put(norm(r["name"]), by_name.get(norm(r["name"]), []) + [r])
        hit = by_id.get(exact)
        items = [hit] if hit else by_name.get(norm(exact), [])
    if q: items = dsa.linear_search(items, q)[0]
    if key in ("name", "date"): items = dsa.insertion_sort(items, key)[0]
    return render_template("index.html", items=items)

@app.route("/item/new", methods=["GET", "POST"])
@app.route("/item/<int:i>/edit", methods=["GET", "POST"])
def edit(i=None):
    item = records().find(i) if i else {}
    if item is None: abort(404)
    if request.method == "POST":
        v = [request.form.get(f, "").strip() for f in FIELDS]
        if not all(v) or v[5] not in ("lost", "found") or v[1] not in CATEGORIES:
            flash("Fill in every field.")
        else:
            if i:
                run(f"UPDATE items SET {','.join(f+'=?' for f in FIELDS)} WHERE id=?", *v, i)
            else:
                i = run(f"INSERT INTO items ({','.join(FIELDS)}) VALUES (?,?,?,?,?,?)", *v).lastrowid
            flash("Item saved.")
            return redirect(url_for("matches", i=i) if v[5] == "lost" else url_for("index"))
    return render_template("form.html", item=item, categories=CATEGORIES, today=date.today())

@app.post("/item/<int:i>/delete")
def delete(i):
    run("UPDATE items SET deleted_at=? WHERE id=?", time.time(), i)
    flash("Item deleted. Use Undo delete to restore it.")
    return redirect(url_for("index"))

@app.post("/undo")
def undo():
    s = dsa.Stack()
    for r in db().execute("SELECT id FROM items WHERE deleted_at IS NOT NULL ORDER BY deleted_at"):
        s.push(r["id"])
    i = s.pop()
    if i: run("UPDATE items SET deleted_at=NULL WHERE id=?", i)
    flash("Last deletion restored." if i else "Nothing to undo.")
    return redirect(url_for("index"))

@app.route("/item/<int:i>/matches")
def matches(i):
    l = records(); lost = l.find(i)
    if not lost or lost["type"] != "lost": abort(404)
    idx = dsa.HashTable()
    for r in l.to_list():
        if r["type"] == "found" and r["status"] == "open":
            idx.put(r["category"], idx.get(r["category"], []) + [r])
    return render_template("matches.html", lost=lost, matches=dsa.find_matches(lost, idx))

@app.route("/item/<int:i>/claim", methods=["GET", "POST"])
def claim(i):
    item = records().find(i)
    if not item or item["type"] != "found" or item["status"] != "open": abort(404)
    if request.method == "POST":
        who, proof = request.form.get("who", "").strip(), request.form.get("proof", "").strip()
        if who and proof:
            run("INSERT INTO claims (item_id, who, proof) VALUES (?,?,?)", i, who, proof)
            flash("Claim submitted. A reviewer will check it.")
            return redirect(url_for("index"))
        flash("Add your name and proof of ownership.")
    return render_template("claim.html", item=item)

@app.route("/review", methods=["GET", "POST"])
def review():
    password = os.environ.get("REVIEWER_PASSWORD")
    if request.method == "POST" and "password" in request.form:
        session["reviewer"] = bool(password) and request.form["password"] == password
        if not session["reviewer"]: flash("Wrong password.")
        return redirect(url_for("review"))
    if not session.get("reviewer"): return render_template("review.html", login=True)
    q = dsa.Queue()
    for r in db().execute("SELECT claims.*, items.name, items.description FROM claims JOIN items ON items.id=item_id WHERE decision='pending' ORDER BY claims.id"):
        q.enqueue(dict(r))
    front = q.dequeue()
    if request.method == "POST" and front and request.form.get("claim_id") == str(front["id"]):
        ok = request.form.get("decision") == "approved"
        run("UPDATE claims SET decision=? WHERE id=?", "approved" if ok else "rejected", front["id"])
        if ok:
            run("UPDATE items SET status='returned' WHERE id=?", front["item_id"])
            run("UPDATE claims SET decision='rejected' WHERE item_id=? AND decision='pending'", front["item_id"])
        return redirect(url_for("review"))
    return render_template("review.html", claim=front)

@app.route("/performance")
def performance():
    rows = []
    for n in (50, 100, 500):
        data = seed.sample(n)
        for label, f, arg in (("Linear search (miss)", dsa.linear_search, "zzz"),
                              ("Bubble sort", dsa.bubble_sort, "name"),
                              ("Insertion sort", dsa.insertion_sort, "name")):
            t = time.perf_counter(); _, c = f(data, arg)
            rows.append((label, n, c, round((time.perf_counter() - t) * 1000, 3)))
    return render_template("performance.html", rows=rows)

if __name__ == "__main__":
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
