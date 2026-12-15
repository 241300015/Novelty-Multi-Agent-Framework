"""Offline pilot replay. Pass a corpus path followed by optional sample names."""
import hashlib
import json
import re
import sys
from email.utils import parsedate_to_datetime
from itertools import zip_longest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(p):
    return json.loads(p.read_text(encoding="utf8"))


def norm(s):
    return " " + " ".join(re.findall("[a-z0-9]+", s.lower())) + " "


def select(rows, limit=8):
    return list(dict.fromkeys(x for batch in zip_longest(*rows) for x in batch if x))[:limit]


def scan_full(path, names=("s13", "s15")):
    plans = {k: read(ROOT/k/"plan.json") for k in names}
    rules = {(k, i): [[norm(t) for t in group] for group in route["concepts"]]
             for k, p in plans.items() for i, route in enumerate(p["routes"])}
    heads = {t.split()[0].encode() for q in rules.values() for t in q[0]}
    records, hits = {}, {key: [] for key in rules}
    sha = hashlib.sha256()
    with path.open("rb") as f:
        for n, line in enumerate(f, 1):
            sha.update(line)
            lower = line.lower()
            if b"\\u" not in lower and not any(w in lower for w in heads):
                continue
            doc = json.loads(line)
            uid = doc["id"]
            version = next((v for v in doc["versions"] if v["version"] == "v1"), None)
            if not version:
                continue
            date = parsedate_to_datetime(version["created"]).date().isoformat()
            fields = [norm(doc[key]) for key in ("title", "abstract")]
            for key, query in rules.items():
                p = plans[key[0]]
                if date >= p["cutoff"] and uid != p["target"]:
                    continue
                if all(any(t in field for t in group for field in fields) for group in query):
                    hits[key].append(uid)
                    records[uid] = dict(v1=date, title=" ".join(doc["title"].split()))
    corpus = dict(rows=n, sha256=sha.hexdigest())
    if corpus != read(ROOT/"s17/replay.json")["corpus"]:
        raise ValueError("unexpected corpus")
    ordered = {}
    for key, ids in hits.items():
        ordered[key] = sorted(sorted(ids), key=lambda u: records[u]["v1"], reverse=True)
    return plans, corpus, records, ordered


def scan(path, names=("s13", "s15")):
    plans, corpus, records, ordered = scan_full(path, names)
    for k, p in plans.items():
        rows = []
        for i, route in enumerate(p["routes"]):
            key = (k, i)
            full = ordered[key]
            b = [uid for uid in full if uid != p["target"]]
            rows.append(dict(point=route["point"], level=route["level"], total=len(b), top=b[:8],
                             control_ranks={u: b.index(u)+1 if u in b else None for u in p["controls"]},
                             self_match=p["target"] in full if p["target"] else None))
        pool = sorted({uid for r in rows for uid in r["top"]})
        selected = {point: select([r["top"] for r in rows if r["point"] == point])
                    for point in dict.fromkeys(r["point"] for r in rows)}
        result = dict(corpus=corpus, plan_sha256=hashlib.sha256((ROOT/k/"plan.json").read_bytes()).hexdigest(),
                      rows=rows, candidates={u: records[u] for u in pool}, selected=selected)
        with (ROOT/k/"receipt.json").open("x", encoding="utf8") as out:
            json.dump(result, out, ensure_ascii=False, indent=2)
            out.write("\n")
        print(k, len(pool), [r["total"] for r in rows], selected)


if __name__ == "__main__":
    scan(Path(sys.argv[1]) if len(sys.argv)>1 else
         Path.home()/"download/novelty/arxiv/metadata/kaggle-arxiv-v315.jsonl",
         sys.argv[2:] or ("s13", "s15"))
