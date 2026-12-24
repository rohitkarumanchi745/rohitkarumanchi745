"""Compare SQL rewards and the preferences they induce. Python standard library only."""

import argparse
import json
import sqlite3
from contextlib import closing
from itertools import product

SCHEMA = "CREATE TABLE orders (buyer TEXT NOT NULL, amount INTEGER NOT NULL)"
QUESTION = "How many distinct buyers placed at least one order of $50 or more?"
PROMPT = f"SQLite: {SCHEMA}. Amounts are in whole dollars. {QUESTION}"
REFERENCE = "SELECT COUNT(DISTINCT buyer) FROM orders WHERE amount >= 50"
QUERIES = [
    f"SELECT {aggregate} FROM orders{condition}"
    for aggregate in ("COUNT(DISTINCT buyer)", "COUNT(*)")
    for condition in [""] + [f" WHERE amount {op} 50" for op in ("<", "<=", "=", ">=", ">")]
]
# A different way to express the same answer. Exact string matching penalizes it.
QUERIES.append("SELECT COUNT(*) FROM (SELECT DISTINCT buyer FROM orders WHERE amount >= 50)")

FIRST = (("A", 49), ("B", 50), ("A", 51))
SECOND = (("B", 49), ("A", 50), ("A", 51))


def fixtures():
    """All multisets with zero, one, or two copies of each possible order."""
    orders = list(product("AB", (49, 50, 51)))
    for counts in product(range(3), repeat=len(orders)):
        yield tuple(order for order, count in zip(orders, counts) for _ in range(count))


def check(db, rows):
    # Compute the target in Python, independently of any candidate SQL.
    target = len({buyer for buyer, amount in rows if amount >= 50})
    db.execute("DELETE FROM orders")
    db.executemany("INSERT INTO orders VALUES (?, ?)", rows)
    return {q for q in QUERIES if db.execute(q).fetchone()[0] == target}


def preferences(accepted):
    """A binary verifier prefers every passing query to every failing query."""
    return [
        (a, b) for a, b in product(QUERIES, repeat=2)
        if a in accepted and b not in accepted
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jsonl", action="store_true", help="emit pairs from the two fixtures")
    args = parser.parse_args()
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute(SCHEMA)
        first = check(db, FIRST)
        both = first & check(db, SECOND)
        results = [check(db, rows) for rows in fixtures()]

    # A candidate is correct on this bounded domain if it passes every fixture.
    valid = set.intersection(*results)
    if args.jsonl:
        for chosen, rejected in preferences(both):
            print(json.dumps(dict(prompt=PROMPT, chosen=chosen, rejected=rejected)))
        return

    print(f"{len(QUERIES)} queries, {len(results)} databases, {len(valid)} valid queries")
    print(f"{'Reward':<22} {'Accepted':>9} {'Wrong':>7} {'Pairs':>7} {'Invalid pairs':>14}")
    for name, accepted in [
        ("Executes", set(QUERIES)),  # All candidates executed successfully above.
        ("Exact SQL", {REFERENCE}),
        ("First database", first),
        ("Both databases", both),
    ]:
        pairs = preferences(accepted)
        invalid = sum(a not in valid or b in valid for a, b in pairs)
        print(f"{name:<22} {len(accepted):9} {len(accepted - valid):7} {len(pairs):7} {invalid:14}")

    ambiguous = sum(bool(passed - valid) for passed in results)
    print(f"Single databases accepting a wrong query: {ambiguous}/{len(results)}")


if __name__ == "__main__":
    main()
