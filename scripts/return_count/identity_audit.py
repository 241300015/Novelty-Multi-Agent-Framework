"""Independently replay metadata cross-checks before any card-level inference."""
from collections import Counter, defaultdict
import json
from pathlib import Path

from novelty_agent_framework.core.metadata_verification import compare_metadata
from novelty_agent_framework.ports import MetadataQuery
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService
from .adjudicate import FrozenVersionMetadata


def main():
    out_dir = Path(__file__).resolve().parents[2] / "docs/experiments/retrieval-return-count"
    materials = json.loads((out_dir / "materials/index.json").read_text())["works"]
    pools = json.loads((out_dir / "freeze/pools.json").read_text())
    results = []
    identities = defaultdict(set)
    for case, strategies in pools.items():
        for strategy, pool in strategies.items():
            source = FrozenVersionMetadata({key: materials[key] for key in pool["ranked"]}, pool)
            service = MetadataRetrievalService([source])
            for key in pool["ranked"]:
                row = materials[key]
                if row["metadata_status"] != "available":
                    status, reasons = "unavailable", [{"reason": row["metadata_status"]}]
                else:
                    query = MetadataQuery(title=row["title"], authors=tuple(row["authors"]),
                                          year=int(row["first_public_date"][:4]))
                    status, _, findings = compare_metadata(query, service.retrieve(query))
                    reasons = [{"code": finding.code, "fields": finding.fields, "reason": finding.reason}
                               for finding in findings]
                identities[case, key].add(status)
                results.append({"case": case, "strategy": strategy, "arxiv_id": key,
                                "status": status, "findings": reasons})
    counts = Counter(",".join(sorted(states)) for states in identities.values())
    result = {"scope": "potential metadata compatibility before a card exists, complete frozen pools",
              "unit": "distinct case and arXiv work", "counts": counts, "rows": results}
    (out_dir / "metadata-compatibility.json").write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    print(dict(counts))


if __name__ == "__main__":
    main()