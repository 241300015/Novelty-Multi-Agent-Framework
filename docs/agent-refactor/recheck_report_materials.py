"""Read-only B report receipt check. Run from the repository root with dotenv disabled."""
import json
import os
from pathlib import Path
import sys

from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import (
    EvidenceCard, NoveltyPoint, NoveltyPointReview, PaperInput, ResearchTask, TaskResearchResult,
)
from novelty_agent_framework.workflows.report_materials import _inputs, report_material_check


def offline(event, args):
    if event in {"socket.connect", "socket.getaddrinfo"}:
        raise RuntimeError("network disabled in this replay")


def read(path):
    return json.loads(path.read_bytes())


def replay(group):
    work = Path("outputs/refactor/live-b-fb4") / group / "dev-music-b-abstract"
    results = [TaskResearchResult.model_validate(read(path))
               for path in sorted((work / "research-runs").glob("*/*/attempt-*.json"))]
    state = {
        "run_id": read(work / "report-inputs.json")["run_id"],
        "paper": PaperInput.model_validate(read(work / "paper-input/others/paper.json")),
        "novelty_points": [NoveltyPoint.model_validate(p)
                           for p in read(work / "novelty-points.json")["novelty_points"]],
        "novelty_reviews": [NoveltyPointReview.model_validate(r)
                            for r in read(work / "novelty-reviews.json")["reviews"]],
        "evidence_cards": [EvidenceCard.model_validate(c)
                           for c in read(work / "evidence-cards.json")["accepted_evidence_cards"]],
        "task_research_results": results,
        "raw_evidence": [e for result in results for e in result.evidence],
        "all_research_tasks": [ResearchTask.model_validate(t)
                               for plan in read(work / "retrieval-plans.json")["novelty_point_plans"]
                               for t in plan["research_tasks"]],
    }
    check = report_material_check(state, ReferenceStore(work.parent), standard=group.startswith("standard/"))
    check()
    check()
    rows = list(_inputs(state))
    return [sum(len(request.cards) for _, request in rows),
            sum(len(request.evidence) for _, request in rows),
            sum(len(review.review_evidence) for review, _ in rows)]


if __name__ == "__main__":
    if not __debug__ or os.getenv("PYTHON_DOTENV_DISABLED") != "1":
        raise SystemExit("Enable assertions and set PYTHON_DOTENV_DISABLED=1")
    sys.addaudithook(offline)
    expected = {"standard/0001": [2, 7, 2], "standard/0002": [7, 15, 14],
                "legacy/0001": [12, 31, 47], "legacy/0002": [22, 50, 102]}
    observed = {group: replay(group) for group in expected}
    assert observed == expected
    print(json.dumps({"fields": ["cards", "task_evidence", "review_evidence"],
                      "checks_per_group": 2, "groups": observed}, indent=2))
