"""Freeze a prospective rank-stratified omission audit. No quality or outcome files."""
import hashlib
import json
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
REV = "3461b17687d9fc4cb49ef7241456da2bd12ad730"
SOURCE = "docs/experiments/iterative-retrieval/feedback/results/prefix-runs.jsonl"

def rank_key(case, work):
    return hashlib.sha256((case + "\0" + work).encode()).hexdigest()

def main():
    rubric = json.loads((HERE / "rubric.json").read_text())
    raw = subprocess.check_output(["git", "show", f"{REV}:{SOURCE}"], cwd=HERE)
    sampled = set()
    full = set()
    strata = []
    for line in raw.splitlines():
        row = json.loads(line)
        if (row["model"], row["cohort"], row["cap"], row["rep"]) != ("luna","system","natural",1):
            continue
        if row["strategy"] not in {"FB0", "FB4"}:
            continue
        case = row["case"]
        ids = row["ranked"][:16]
        assert len(ids) == len(set(ids))
        full.update((case,w) for w in ids)
        for low, high in rubric["sample"]["bands"]:
            band = ids[low-1:high]
            picked = sorted(band, key=lambda w: rank_key(case,w))[:rubric["sample"]["maximum_per_stratum"]]
            sampled.update((case,w) for w in picked)
            strata.append({"case":case, "strategy":row["strategy"], "rank_band":[low, high],
                           "available":len(band), "selection":picked})
    assert len(strata) == 24
    out = {"source":f"{REV}:{SOURCE}", "source_sha256":hashlib.sha256(raw).hexdigest(),
           "rubric_sha256":hashlib.sha256((HERE/"rubric.json").read_bytes()).hexdigest(),
           "strata":strata, "works":[{"case_id":c, "work_id":w, "audited":(c,w) in sampled}
                                      for c,w in sorted(full)]}
    (HERE/"sample.json").write_text(json.dumps(out, ensure_ascii=False, indent=2)+"\n")
    print(f"{len(sampled)}/{len(full)} case-works selected")

if __name__ == "__main__":
    main()
