"""Verify saved results and compare equal-size reading lists without new search."""
import hashlib
import json
from collections import Counter
from itertools import permutations, zip_longest
from pathlib import Path

root = Path(__file__).resolve().parent
case = json.loads((root / "case.json").read_text(encoding="utf8"))
saved = json.loads((root / "replay.json").read_text(encoding="utf8"))
assert hashlib.sha256((root / case["paper"]).read_bytes()).hexdigest() == case["sha256"]
gold = set(case["anchors"])
sets = {}
for label, plan in saved["plans"].items():
    routes = plan["routes"]
    assert len(routes) == 6
    if label == "reference":
        assert [r["query"] for r in routes] == [r["concepts"] for p in case["points"] for r in p["routes"]]
    for r in routes:
        assert len(set(r["top"])) == len(r["top"]) == min(case["k"], r["total"])
        assert r["hits"] == sorted(gold.intersection(r["top"]))
    pool = set().union(*(r["top"] for r in routes))
    sets[label] = pool
    assert len(pool) == plan["size"] and sorted(pool & gold) == plan["hits"]
    assert not pool.intersection(case["exclude"])
    for cap in [5, 7, 15]:
        if len(pool) < cap:
            continue
        hist = Counter()
        for ordered in permutations(routes):
            rounds = zip_longest(*(r["top"] for r in ordered))
            ids = list(dict.fromkeys(x for batch in rounds for x in batch if x))
            hist[len(gold.intersection(ids[:cap]))] += 1
        print(label, cap, "hits:orders", dict(sorted(hist.items())))
for pair, stat in saved["pairs"].items():
    a, b = (sets[x] for x in pair.split("/"))
    assert sorted(a & b) == stat["shared"] and len(a | b) == stat["union"]
    assert stat["jaccard"] == (len(a & b) / len(a | b) if a | b else None)
a,b = (set(saved["historical_adopted"][k]) for k in ["R2","R3"])
assert (len(a),len(b),len(a & b)) == (16,17,2)
print("adopted shared", sorted(a & b), "anchor hits", sorted(a & gold), sorted(b & gold))
