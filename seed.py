import random, sqlite3
from datetime import date, timedelta

DB = "campusfind.db"
CATEGORIES = ["ID card", "Book", "Keys", "Water bottle", "Electronics", "Other"]
NAMES = {"ID card": ["Student ID card"], "Book": ["DSA textbook", "Lab record"], "Keys": ["Hostel key", "Bike key"],
         "Water bottle": ["Blue bottle", "Steel bottle"], "Electronics": ["USB drive", "Earbuds", "Charger"],
         "Other": ["Umbrella", "Black wallet"]}
PLACES = ["Library", "Canteen", "Block A", "Block B", "Hostel", "Sports ground"]

def sample(n, seed=7):
    rng, out = random.Random(seed), []
    for i in range(1, n + 1):
        c = rng.choice(CATEGORIES)
        out.append({"id": i, "name": rng.choice(NAMES[c]), "category": c, "description": "Synthetic record",
                    "location": rng.choice(PLACES), "date": str(date(2026, 11, 1) + timedelta(rng.randrange(50))),
                    "type": rng.choice(["lost", "found"]), "status": "open"})
    return out

def init():
    con = sqlite3.connect(DB)
    con.executescript("""CREATE TABLE IF NOT EXISTS items(id INTEGER PRIMARY KEY, name TEXT, category TEXT,
      description TEXT, location TEXT, date TEXT, type TEXT, status TEXT DEFAULT 'open', deleted_at REAL);
      CREATE TABLE IF NOT EXISTS claims(id INTEGER PRIMARY KEY, item_id INTEGER, who TEXT, proof TEXT,
      decision TEXT DEFAULT 'pending');""")
    if not con.execute("SELECT 1 FROM items").fetchone():
        con.executemany("INSERT INTO items VALUES(:id,:name,:category,:description,:location,:date,:type,:status,NULL)", sample(60))
    con.commit(); con.close()
