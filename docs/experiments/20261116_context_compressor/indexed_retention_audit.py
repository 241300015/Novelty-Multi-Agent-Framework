"""Frozen source-specific retention probes; substring checks are NOT semantic grades."""
import argparse
import json
import re
from pathlib import Path

# Each probe binds to the original source, never merely to any text in memory.
PROBES = [
    ("survey_attribution", "r0", [r"comprehensive survey|综述"]),
    ("graco_method_count_and_control", "r1", [r"17", r"random baseline|随机基线"]),
    ("cmg_ppr_results", "r2", [r"CMG", r"PPR", r"97\.5", r"98\.4"]),
    ("aurora_counterexample", "r3", [r"libimseti", r"does not reduce the equity gap|未.*(?:改善|降低).*公平|未.*降低.*差距"]),
    ("ricci_pool_mechanism", "r4", [r"Ricci", r"spectral clustering|谱聚类"]),
    ("herald_equal_storage", "r5", [r"BONSAI", r"identical storage budget|相同.*存储.*预算"]),
    ("herald_evaluation_conditions", "r5", [r"eight benchmark|8.*数据集|八.*数据集", r"four GNN|4.*架构|四.*架构"]),
    ("qubo_conditioning_control", "r6", [r"variable.count.preserving|固定.*变量|变量数.*保持", r"conditioning|条件化|条件数"]),
    ("qubo_measured_improvement", "r6", [r"33\.0", r"0\.06"]),
    ("recommendation_lpa_gain", "r7", [r"24", r"NDCG"]),
    ("recommendation_gnn_tradeoff", "r7", [r"50", r"substantial training and inference time|训练.*推理.*(?:时间|开销)"]),
]


def audit(case):
    directory = next((case / "workspace/context-sessions").iterdir())
    attempts = []
    for path in sorted(directory.glob("*validated-candidate.json")):
        data = json.loads(path.read_text())["data"]
        candidate = data["candidate"]
        memory = candidate["memory"]
        results = []
        for question, ref, patterns in PROBES:
            if ref not in data["frame"]["sources"]:
                continue
            original = data["frame"]["sources"][ref]["text"]
            assert all(re.search(p, original, re.I) for p in patterns), question
            claims = json.dumps([memory["source_notes"].get(ref), memory.get("details", {}).get(ref)], ensure_ascii=False)
            evidence = "\n".join(a["text"] for a in candidate["anchors"] if a["source_ref"] == ref)
            results.append({"probe": question, "source_ref": ref,
                "clues_in_notes": all(bool(re.search(p, claims, re.I)) for p in patterns),
                "clues_in_bound_originals": all(bool(re.search(p, evidence, re.I)) for p in patterns)})
        attempts.append({"snapshot": path.name, "checks": results,
            "notes_hits": sum(x["clues_in_notes"] for x in results),
            "bound_original_hits": sum(x["clues_in_bound_originals"] for x in results),
            "total": len(results), "memory": memory})
    return {"case": str(case), "method": "source-bound lexical probes, requires human semantic review", "commits": attempts}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("cases", type=Path, nargs="+")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.write_text(json.dumps([audit(p) for p in args.cases], ensure_ascii=False, indent=2) + "\n")
