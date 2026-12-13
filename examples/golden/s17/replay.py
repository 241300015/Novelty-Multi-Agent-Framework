"""Offline, paired title/abstract retrieval. No provider calls or production state."""
import hashlib
import json
import re
import subprocess
import sys
from email.utils import parsedate_to_datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASE = json.loads((HERE / "case.json").read_text())
BASE = "docs/experiments/cross-domain-generalization/"
REPORT = "f75e7eb32c95d7c4fded273a514f1f18e62e289b"
DATA = "233ec97fffe8bae4c313d3ee88ab2290d101c1d2"


def read_at(commit, name):
    return subprocess.check_output(["git", "show", commit + ":" + BASE + name],
                                   cwd=HERE, encoding="utf8")


def historical_queries(run):
    report = read_at(REPORT, f"query-reports/S17-MG19333vrw/{run}/full.md")
    section = report.split("### 5.3 ")[1].split("### 5.4 ")[0]
    queries = []
    for point in ("NP-1", "NP-2"):
        part = section.split(f"**{point}**")[1].split("- **NP-")[0]
        broad = [q for q in re.findall(r"\x60(.+?)\x60", part) if q.count(" AND ") == 1]
        assert len(broad) >= 3
        for q in broad[:3]:
            groups = [re.findall(r'all:"([^"]+)"', g) for g in q.split(" AND ")]
            assert all(groups)
            queries.append(groups)
    return queries


def adopted():
    rows = map(json.loads, read_at(DATA, "evidence-claims.jsonl").splitlines())
    works = {r: set() for r in ("R2", "R3")}
    for row in rows:
        for label in works:
            if row["physical_id"] == f"p2-s17-{label.lower()}-01" and row["adopted"] and row["work_id"]:
                works[label].add(row["work_id"].removeprefix("arxiv:"))
    assert list(map(len, works.values())) == [16, 17]
    return {k: sorted(v) for k, v in works.items()}


def normalize(text):
    return " " + " ".join(re.findall("[a-z0-9]+", text.lower())) + " "


def scan(source, queries):
    # Every route contains a music/melody or attention term. Derive a safe byte prefilter
    # from the first group instead of filtering by category or by the answer key.
    words = {normalize(t).split()[0].encode() for q in queries for t in q[0]}
    groups = [list(map(lambda g: [normalize(t) for t in g], q)) for q in queries]
    matches = [[] for _ in groups]
    dates = {}
    digest = hashlib.sha256()
    count = 0
    with source.open("rb") as lines:
        for count, line in enumerate(lines, 1):
            digest.update(line)
            # Escaped JSON characters could also spell part of the first word.
            lower = line.lower()
            if not (b"\\u" in lower or any(w in lower for w in words)):
                continue
            row = json.loads(line)
            uid = row["id"]
            fields = [normalize(row[f]) for f in ("title", "abstract")]
            if not any(w.decode() in t for w in words for t in fields):
                continue
            if uid in CASE["exclude"]:
                continue
            v1 = next((v for v in row["versions"] if v["version"] == "v1"), None)
            if not v1:
                continue
            try:
                date = parsedate_to_datetime(v1["created"]).date().isoformat()
            except (ValueError, TypeError):
                continue
            if date >= CASE["cutoff_exclusive"]:
                continue
            dates[uid] = date
            for i, query in enumerate(groups):
                if all(any(t in f for t in group for f in fields) for group in query):
                    matches[i].append(uid)
    for m in matches:
        m.sort()
        m.sort(key=dates.get, reverse=True)
    return {"rows": count, "sha256": digest.hexdigest()}, matches


def main():
    assert hashlib.sha256((HERE / CASE["paper"]).read_bytes()).hexdigest() == CASE["sha256"]
    plans = {k: historical_queries(f"p2-s17-{k.lower()}-01") for k in ("R2", "R3")}
    plans["reference"] = [r["concepts"] for p in CASE["points"] for r in p["routes"]]
    plans["one_change"] = plans["R2"].copy()
    plans["one_change"][2] = [plans["R2"][2][0], ["long-range dependency", "long-term structure"]]
    assert plans["one_change"][2] == plans["R3"][5]
    unique = list({json.dumps(q): q for plan in plans.values() for q in plan}.values())
    metadata, matches = scan(Path(sys.argv[1]), unique)
    gold = set(CASE["anchors"])
    out = {"corpus": metadata, "historical_adopted": adopted(), "plans": {}}
    sets = {}
    for label, plan in plans.items():
        pool = set()
        rows = []
        for query in plan:
            candidates = matches[unique.index(query)]
            top = candidates[:CASE["k"]]
            pool.update(top)
            rows.append(dict(query=query, total=len(candidates), top=top, hits=sorted(gold.intersection(top))))
        sets[label] = pool
        out["plans"][label] = dict(routes=rows, size=len(pool), hits=sorted(pool & gold))
    out["pairs"] = {}
    for a,b in [("R2","R3"), ("R2","one_change")]:
        shared = sets[a] & sets[b]
        union = sets[a] | sets[b]
        out["pairs"][a + "/" + b] = dict(shared=sorted(shared), union=len(union),
                                         jaccard=len(shared)/len(union) if union else None)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
