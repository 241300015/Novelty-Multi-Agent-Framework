"""Fixed text comparison. Python standard library only. No workflow imports."""
import hashlib
import json
import re
import sys
from email.utils import parsedate_to_datetime
from itertools import zip_longest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def norm(value):
    return " " + " ".join(re.findall("[a-z0-9]+", value.lower())) + " "


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def select(rows, cap):
    return list(dict.fromkeys(u for batch in zip_longest(*rows) for u in batch if u))[:cap]


def run(path):
    spec = read(HERE / "design.json")
    case = read(ROOT / "case.json")
    old = read(ROOT / "replay.json")
    gold = read(ROOT / "academic.json")["by_point"]
    cutoff, target = spec["cutoff_exclusive"], spec["target"]
    require(case["exclude"] == [target] and case["cutoff_exclusive"] == cutoff and
            case["version"] == spec["case_version"], "scope changed")
    queries, routes = {}, {}
    for i, point in enumerate(case["points"]):
        key = point["id"]
        routes[key] = []
        for j, route in enumerate(point["routes"]):
            name = key + "/" + route["level"]
            queries[name] = route["concepts"]
            require(queries[name] == old["plans"]["reference"]["routes"][3*i+j]["query"],
                    "original query changed")
            routes[key].append(name)
        queries[key + "/variant"] = spec[key]["concepts"]
    terms = {k: [[norm(t) for t in g] for g in q] for k, q in queries.items()}
    heads = {t.split()[0].encode() for q in terms.values() for t in q[0]}
    digest, hits, dates = hashlib.sha256(), {k: [] for k in terms}, {}
    for count, raw in enumerate(path.open("rb"), 1):
        digest.update(raw)
        low = raw.lower()
        if b"\\u" not in low and not any(h in low for h in heads):
            continue
        row = json.loads(raw)
        uid = row["id"]
        v1 = next((v for v in row["versions"] if v["version"] == "v1"), None)
        if not v1:
            continue
        try:
            date = parsedate_to_datetime(v1["created"]).date().isoformat()
        except (ValueError, TypeError):
            continue
        if uid != target and date >= cutoff:
            continue
        fields = [norm(row[k]) for k in ("title", "abstract")]
        for k, q in terms.items():
            if all(any(t in f for t in group for f in fields) for group in q):
                hits[k].append(uid)
                dates[uid] = date
        if uid == target:
            dates[uid] = date
            target_fields = fields
    corpus = dict(rows=count, sha256=digest.hexdigest())
    require(corpus == old["corpus"] and dates.get(target) == cutoff, "wrong corpus or target")
    output = dict(corpus=corpus, target=target, target_v1=dates[target], inputs={
        p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in
        (ROOT/"case.json", ROOT/"academic.json", ROOT/"replay.json", HERE/"design.json")
    }, routes={}, points={})
    for name, ids in hits.items():
        ids.sort()
        ids.sort(key=dates.get, reverse=True)
        output["routes"][name] = {
            "query": queries[name], "A": ids, "B": [u for u in ids if u != target],
            "target_terms": [[t.strip() for t in g if any(t in f for f in target_fields)]
                             for g in terms[name]]}
    for i, (key, original) in enumerate(routes.items()):
        for j, name in enumerate(original):
            frozen = old["plans"]["reference"]["routes"][3*i+j]
            ids = output["routes"][name]["B"]
            require(len(ids) == frozen["total"] and ids[:8] == frozen["top"], name)
        results = output["points"][key] = {}
        for label, names in (("original", original), ("variant", [original[0], key+"/variant", original[2]])):
            for arm in ("B", "A"):
                full = [output["routes"][n][arm] for n in names]
                rows = [r[:spec["per_query"]] for r in full]
                union = set().union(*rows)
                ranked = select(rows, sum(map(len, rows)))
                selected = ranked[:spec["per_task"]]
                results[label + arm] = dict(
                    routes=names, totals=list(map(len, full)), pool=len(union), selected=selected,
                    ranks={u: ranked.index(u)+1 if u in ranked else None for u in [target]+gold[key]},
                    hits=sorted(set(selected).intersection(gold[key])),
                    full_hits=sorted(set().union(*full).intersection(gold[key])))
        left, right = (set(results[x+"B"]["selected"]) for x in ("original", "variant"))
        results["B_overlap"] = [len(left & right), len(left | right)]
    return output


if __name__ == "__main__":
    default = Path.home() / "download/novelty/arxiv/metadata/kaggle-arxiv-v315.jsonl"
    print(json.dumps(run(Path(sys.argv[1]) if len(sys.argv)>1 else default), indent=2))
