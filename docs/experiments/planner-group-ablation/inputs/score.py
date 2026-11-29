"""Score ranked arXiv IDs against the seed judgments for one split."""

import argparse
import json
import re
from pathlib import Path


TOP_K = 20
ARXIV_ID = re.compile(
    r"(?P<work>\d{4}\.\d{4,5}|[a-z][a-z.-]*/\d{7})(?:v[1-9]\d*)?",
    re.IGNORECASE,
)


def work_id(value):
    if isinstance(value, str):
        match = ARXIV_ID.fullmatch(value.strip())
        if match:
            return match["work"].lower()
    raise ValueError(f"invalid arXiv ID {value!r}")


def score_case(ranking, papers):
    if not isinstance(ranking, list):
        raise ValueError("expected an array of arXiv IDs")
    unique_ids = list(dict.fromkeys(work_id(value) for value in ranking))
    shortlist = unique_ids[:TOP_K]
    known = {work_id(paper["arxiv_id"]): paper for paper in papers}
    core_ranks = []
    partial_hits = 0
    uncited_core_hits = 0
    unjudged = 0

    for rank, paper_id in enumerate(shortlist, start=1):
        paper = known.get(paper_id)
        if paper is None:
            unjudged += 1
        elif paper["grade"] == "core":
            core_ranks.append(rank)
            uncited_core_hits += int(not paper["in_target_bibliography"])
        elif paper["grade"] == "partial":
            partial_hits += 1

    return {
        "candidates_scored": len(shortlist),
        "core_hits": len(core_ranks),
        "known_core_total": sum(paper["grade"] == "core" for paper in papers),
        "first_core_rank": core_ranks[0] if core_ranks else None,
        "partial_hits": partial_hits,
        "uncited_core_hits": uncited_core_hits,
        "unjudged": unjudged,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("split", choices=("dev", "holdout"))
    parser.add_argument("results", type=Path, help="JSON object mapping case IDs to rankings")
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent / args.split
    judgments = json.loads((directory / "judgments.json").read_text(encoding="utf-8"))
    try:
        rankings = json.loads(args.results.read_text(encoding="utf-8-sig"))
        if not isinstance(rankings, dict) or rankings.keys() != judgments.keys():
            raise ValueError(f"expected exactly these case IDs: {', '.join(judgments)}")
        scores = {
            case_id: score_case(rankings[case_id], entry["papers"])
            for case_id, entry in judgments.items()
        }
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps({"split": args.split, "top_k": TOP_K, "cases": scores}, indent=2))


if __name__ == "__main__":
    main()
