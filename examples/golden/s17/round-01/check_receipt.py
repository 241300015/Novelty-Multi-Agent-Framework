"""Verify saved comparisons without loading a workflow or scanning the corpus."""
import hashlib
from replay_pair import HERE, ROOT, read, require

receipt = read(HERE / "receipt.json")
spec = read(HERE / "design.json")
target = spec["target"]
gold = read(ROOT / "academic.json")["by_point"]
base = read(ROOT / "replay.json")
require(receipt["corpus"] == base["corpus"], "corpus")
require(receipt["target"] == target and receipt["target_v1"] == spec["cutoff_exclusive"], "scope")
for name in ("case.json", "academic.json", "replay.json", "design.json"):
    path = (HERE if name == "design.json" else ROOT) / name
    require(hashlib.sha256(path.read_bytes()).hexdigest() == receipt["inputs"][name], name)
for k, r in receipt["routes"].items():
    require(len(r["A"]) == len(set(r["A"])), k)
    require(r["A"] == ([target] if all(r["target_terms"]) else []) + r["B"], k)
    require(target not in r["B"], k)
for i, (key, ids) in enumerate(gold.items()):
    tests = receipt["points"][key]
    for label in ("original", "variant"):
        for arm in ("A", "B"):
            row = tests[label + arm]
            lists = [receipt["routes"][n][arm] for n in row["routes"]]
            if arm == "B" and label == "original":
                for j, seq in enumerate(lists):
                    frozen = base["plans"]["reference"]["routes"][3*i+j]
                    require(seq[:8] == frozen["top"] and len(seq) == frozen["total"], key)
            order = []
            for rank in range(spec["per_query"]):
                for seq in lists:
                    if rank < len(seq) and seq[rank] not in order:
                        order.append(seq[rank])
            require(order[:spec["per_task"]] == row["selected"], key)
            require(len(order) == row["pool"] and list(map(len,lists)) == row["totals"], key)
            require(row["hits"] == sorted(set(ids) & set(row["selected"])), key)
            require(row["full_hits"] == sorted(set(ids) & set().union(*lists)), key)
            require(row["ranks"] == {x: order.index(x)+1 if x in order else None
                                    for x in ids+[target]}, key)
    a,b = (set(tests[n]["selected"]) for n in ("originalB","variantB"))
    require(tests["B_overlap"] == [len(a & b),len(a | b)], key)
    print(key, "OK", "B overlap", tests["B_overlap"])
