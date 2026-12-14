"""Score three-way calibration decisions, not unrestricted model outputs."""
import json
import argparse
from collections import Counter
from build import HERE, LABELS, SAMPLES, VERSION, load, require, sha


def score(rows, version=VERSION):
    require(version in SAMPLES, "unknown version")
    root = HERE/("v"+version)
    key = "keys/quiz.jsonl"
    raw = (root/key).read_bytes()
    require(sha(raw) == load(root/"manifest.json")["files"][key]["sha256"], "key changed")
    gold = {r["id"]: r for r in map(json.loads, raw.splitlines())}
    answers = {}
    for row in rows:
        qid = row["id"]
        require(qid in gold and qid not in answers, "unknown or duplicate id: " + qid)
        require(row["label"] in LABELS, "invalid label: " + qid)
        answers[qid] = row["label"]
    cells = Counter((r["label"], answers.get(k, "missing")) for k,r in gold.items())
    errors = [dict(id=k, point=r["point"], feature=r["feature"], expected=r["label"],
                   received=answers.get(k, "missing")) for k,r in gold.items() if answers.get(k) != r["label"]]
    return dict(total=len(gold), submitted=len(answers), correct=len(gold)-len(errors),
                confusion={a:{b:cells[a,b] for b in (*LABELS, "missing")} for a in LABELS}, errors=errors)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("predictions")
    parser.add_argument("--version", choices=SAMPLES, default=VERSION)
    args = parser.parse_args()
    with open(args.predictions, encoding="utf-8-sig") as source:
        print(json.dumps(score((json.loads(line) for line in source if line.strip()), args.version), indent=2))
