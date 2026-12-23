"""Score SQL answers by their results, on data the author can see and data they cannot."""
import math
import random
import sqlite3

SCHEMA = """
CREATE TABLE customers(id INTEGER PRIMARY KEY, joined INTEGER);
CREATE TABLE payments(id INTEGER PRIMARY KEY, customer_id INTEGER, day INTEGER, amount REAL, status TEXT);
CREATE TABLE contacts(customer_id INTEGER, day INTEGER);
"""
VISIBLE = (
    [(1, 0), (2, 0), (3, 5), (4, 10)],
    [(1, 1, 2, 100, "ok"), (2, 1, 8, 50, "reversed"), (3, 2, 3, 200, "ok"),
     (4, 2, 12, 100, "ok"), (5, 3, 9, 70, "ok")],
    [(1, 4), (1, 6), (2, 4), (4, 11)],
)
OK = "status='ok'"
# "answer" was worked out by hand from VISIBLE. Tests check the reference SQL against it.
TASKS = {
    "net_revenue": {
        "question": "Total revenue, excluding reversed payments.", "answer": 470,
        "reference": f"SELECT SUM(amount) FROM payments WHERE {OK}",
        "alternative": "SELECT SUM(CASE WHEN status='ok' THEN amount ELSE 0 END) FROM payments",
        "faulty": {"counts reversals": "SELECT SUM(amount) FROM payments",
                   "drops equal amounts": f"SELECT SUM(DISTINCT amount) FROM payments WHERE {OK}"}},
    "contacted_revenue": {
        "question": "Revenue from customers who were contacted at least once.", "answer": 400,
        "reference": f"SELECT SUM(amount) FROM payments WHERE {OK} AND customer_id IN (SELECT customer_id FROM contacts)",
        "alternative": "SELECT SUM(p.amount) FROM payments p WHERE p.status='ok' AND EXISTS (SELECT 1 FROM contacts c WHERE c.customer_id=p.customer_id)",
        "faulty": {"duplicate join": "SELECT SUM(p.amount) FROM payments p JOIN contacts c USING(customer_id) WHERE p.status='ok'"}},
    "paying_rate": {
        "question": "Share of all customers with a payment that was not reversed.", "answer": 0.75,
        "reference": f"SELECT COUNT(DISTINCT customer_id)*1.0/(SELECT COUNT(*) FROM customers) FROM payments WHERE {OK}",
        "alternative": "SELECT AVG(EXISTS(SELECT 1 FROM payments p WHERE p.customer_id=c.id AND p.status='ok')) FROM customers c",
        "faulty": {"wrong denominator": f"SELECT COUNT(DISTINCT CASE WHEN {OK} THEN customer_id END)*1.0/COUNT(DISTINCT customer_id) FROM payments",
                   "counts reversals": "SELECT COUNT(DISTINCT customer_id)*1.0/(SELECT COUNT(*) FROM customers) FROM payments"}},
    "revenue_known_on_day_10": {
        "question": "Revenue up to and including day 10.", "answer": 370,
        "reference": f"SELECT SUM(amount) FROM payments WHERE {OK} AND day<=10",
        "alternative": f"SELECT SUM(amount) FROM payments WHERE {OK} AND NOT day>10",
        "faulty": {"future information": f"SELECT SUM(amount) FROM payments WHERE {OK}",
                   "misses the last day": f"SELECT SUM(amount) FROM payments WHERE {OK} AND day<10"}},
    "revenue_per_payer": {
        "question": "Average revenue per paying customer.", "answer": 470 / 3,
        "reference": f"SELECT SUM(amount)/COUNT(DISTINCT customer_id) FROM payments WHERE {OK}",
        "alternative": f"SELECT AVG(t) FROM (SELECT SUM(amount) t FROM payments WHERE {OK} GROUP BY customer_id)",
        "faulty": {"averages payments": f"SELECT AVG(amount) FROM payments WHERE {OK}",
                   "wrong denominator": f"SELECT SUM(amount)/(SELECT COUNT(*) FROM customers) FROM payments WHERE {OK}"}},
}


def load(rows):
    db = sqlite3.connect(":memory:")
    db.executescript(SCHEMA)
    db.executemany("INSERT INTO customers VALUES(?,?)", rows[0])
    db.executemany("INSERT INTO payments VALUES(?,?,?,?,?)", rows[1])
    db.executemany("INSERT INTO contacts VALUES(?,?)", rows[2])
    db.execute("PRAGMA query_only=ON")
    return db


def unseen(seed=3, customers=60):
    rng = random.Random(seed)
    people = [(i, rng.randint(0, 10)) for i in range(1, customers + 1)]
    payments = [(i, rng.randint(1, customers), rng.randint(0, 20), rng.choice([50, 70, 100, 200]),
                 rng.choice(["ok", "ok", "ok", "reversed"])) for i in range(1, 121)]
    contacts = [(rng.randint(1, customers), rng.randint(0, 20)) for _ in range(70)]
    return people, payments, contacts


def answer(db, sql):
    row = db.execute(sql).fetchone()
    return None if row is None else row[0]


def score(task, sql, use_unseen=True):
    """True when the query agrees with the reference on every dataset."""
    for rows in [VISIBLE] + ([unseen()] if use_unseen else []):
        db = load(rows)
        try:
            got = answer(db, sql)
        except sqlite3.Error:
            return False
        if not isinstance(got, (int, float)) or not math.isclose(
                got, answer(db, TASKS[task]["reference"]), rel_tol=1e-9):
            return False
    return True


def experiment():
    faulty = [(t, sql) for t, d in TASKS.items() for sql in d["faulty"].values()]
    return {"tasks": len(TASKS), "faulty": len(faulty),
            "caught_visible_only": sum(not score(t, q, False) for t, q in faulty),
            "caught_with_unseen": sum(not score(t, q) for t, q in faulty),
            "alternatives_accepted": sum(score(t, d["alternative"]) for t, d in TASKS.items())}
