"""Offline candidate depth curves. Uses frozen ID lists only unless --rescan is given."""
import argparse
import csv
import hashlib
import sys

from pilot_replay import ROOT, read, scan_full, select

BUDGETS = (4, 8, 16, 32)
CACHE = ROOT / "budget_hits.json"
# These two development controls only apply to the first point of each pilot.
CONTROLS = {"s13": ["2305.10156"], "s15": ["1807.10165"]}


def check(value, message):
    if not value:
        raise ValueError(message)


def rebuild(source):
    plans, corpus, _, ordered = scan_full(source)
    result = {"corpus": corpus}
    for name, plan in plans.items():
        rows = [[u for u in ordered[name, i] if u != plan["target"]]
                for i in range(len(plan["routes"]))]
        result[name] = dict(plan_sha256=hashlib.sha256((ROOT/name/"plan.json").read_bytes()).hexdigest(),
                            rows=rows)
    return result


def inputs(saved):
    s17 = read(ROOT/"s17/round-01/receipt.json")
    check(saved["corpus"] == s17["corpus"], "corpus mismatch")
    for name, controls in CONTROLS.items():
        plan, old = read(ROOT/name/"plan.json"), read(ROOT/name/"receipt.json")
        sha = hashlib.sha256((ROOT/name/"plan.json").read_bytes()).hexdigest()
        check(saved[name]["plan_sha256"] == old["plan_sha256"] == sha, name)
        check(plan["controls"] == controls and old["corpus"] == saved["corpus"], name)
        groups = {}
        for route, ids, row in zip(plan["routes"], saved[name]["rows"], old["rows"], strict=True):
            check(row["top"] == ids[:8] and row["total"] == len(ids), name)
            check(plan["target"] not in ids and len(set(ids)) == len(ids), name)
            for uid, rank in row["control_ranks"].items():
                check(rank == (ids.index(uid)+1 if uid in ids else None), uid)
            groups.setdefault(route["point"], []).append(ids)
        for key, rows in groups.items():
            yield (name, key, "original", rows, controls if key == "NP-1" else [], old["selected"][key])
    gold = read(ROOT/"s17/academic.json")["by_point"]
    for key, pair in s17["points"].items():
        for label in ("original", "variant"):
            arm = pair[label+"B"]
            rows = [s17["routes"][n]["B"] for n in arm["routes"]]
            check(all(s17["target"] not in ids for ids in rows), key)
            yield ("s17", key, label, rows, gold[key], arm["selected"])


def curve(saved):
    prior = {}
    for name, key, label, rows, controls, original in inputs(saved):
        check(len(rows) == 3, "expected three route lists")
        full = select(rows, sum(map(len, rows)))
        for depth in (32, 8):
            sources = [ids[:depth] for ids in rows]
            order = select(sources, sum(map(len, sources)))
            check(order == full[:len(order)], "non-prefix truncation")
            check(order[:8] == original, "historical top eight mismatch")
            previous = []
            for cap in BUDGETS:
                chosen = select(sources, cap)
                check(chosen == order[:cap] and chosen[:len(previous)] == previous, "prefix mismatch")
                extra = chosen[len(previous):]
                hits = [uid for uid in chosen if uid in controls]
                gained = [uid for uid in extra if uid in controls]
                comparison = ""
                identity = (name, key, depth, cap)
                if label == "original":
                    prior[identity] = set(chosen)
                else:
                    other = prior[identity]
                    union = other | set(chosen)
                    comparison = f"{len(other.intersection(chosen))}/{len(union)}" if union else "NA"
                yield dict(sample=name, point=key, plan=label, per_route=depth, budget=cap,
                           actual=len(chosen), added=len(extra), pool=len(order),
                           control_hits=len(hits) if controls else "NA", denominator=len(controls),
                           gained=" ".join(gained), variant_overlap=comparison,
                           full_control_ranks=" ".join(f"{u}@{full.index(u)+1 if u in full else 'missing'}"
                                                       for u in controls),
                           selected=" ".join(chosen))
                previous = chosen


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rescan", help="verify the pilot cache against a local v315 JSONL")
    args = parser.parse_args()
    saved = read(CACHE)
    if args.rescan:
        from pathlib import Path
        check(rebuild(Path(args.rescan)) == saved, "pilot cache changed")
    results = list(curve(saved))
    writer = csv.DictWriter(sys.stdout, fieldnames=list(results[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(results)
