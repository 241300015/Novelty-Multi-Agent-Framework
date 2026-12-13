"""Compare admissible outcomes on real completed handoffs, without resampling models."""
import json
import sys
from pathlib import Path
from scripts.run_reviewer_budget_groups import frozen

from backend.env.luna_chat import prepare_luna_payload
from novelty_agent_framework.agents.evidence_reviewer import _summary_model_rows
from novelty_agent_framework.core.reviewer_choices import SummaryChoices
from novelty_agent_framework.core.reviewer_summary import SummaryVerification
from novelty_agent_framework.schemas.research import NoveltyPointReviewRequest
from novelty_agent_framework.workflows.reviewer_summary_policy import ReviewerSummaryPolicy


def replay(root, source):
    state = frozen(source)
    points = {p.point_id: p for p in state["novelty_points"]}
    results = []
    for path in sorted(root.glob("?/MF*/runtime/*/reviewer_events/*.json")):
        event = json.loads(path.read_text())
        if event["phase"] != "summary_result":
            continue
        rows = event["rows"]
        pid = event["point_id"]
        cards = [c for c in state["evidence_cards"] if c.novelty_point_id == pid]
        ids = {eid for card in cards for eid in card.evidence_ids}
        request = NoveltyPointReviewRequest(subject_paper_id=state["paper"].paper_id,
            novelty_point=points[pid], cards=cards,
            tasks=[t for t in state["all_research_tasks"] if t.novelty_point_id == pid],
            evidence=[e for e in state["raw_evidence"] if e.novelty_point_id == pid and e.evidence_id in ids])
        choices = SummaryChoices(_summary_model_rows(rows))
        policy = ReviewerSummaryPolicy(request, choices,
            SummaryVerification(request, rows, max_chars=32000, max_requests=2))
        if event["harness_state"]["discarded_card_ids"]:
            raise ValueError("not an unchanged handoff")
        key = next(k for k,v in policy.actions.items() if v[0] == "finish")
        policy.resolve(policy.selection({"option_id":key}, "replay"))
        schema = policy.draft_schema()
        wire = prepare_luna_payload({"model":"gpt-6-luna","messages":[], "response_format":{
            "type":"json_schema", "json_schema":{"name":"reviewer_summary_narrative",
                                                "strict":True,"schema":schema}}})
        fields = list(wire["response_format"]["json_schema"]["schema"]["properties"])
        raw = json.loads(event["raw_model_output"])
        legacy_confidence = raw["status"] == "insufficient_evidence" and raw["confidence"] is not None
        actual = policy.assemble(dict(raw, confidence=None) if legacy_confidence else raw)
        # Counterfactual checks only. Never write a replacement business judgment.
        abstention = dict(raw, status="insufficient_evidence", verdict=None, confidence=None)
        alternative = policy.assemble(abstention)
        assert actual.feature_comparisons == alternative.feature_comparisons
        assert fields[0] == "verdict_reason"
        results.append(dict(group=path.relative_to(root).parts[0], point=pid,
            legacy_confidence=legacy_confidence, previous_status=raw["status"], first_field_before=next(iter(raw)), first_field_after=fields[0],
            previous_allowed_abstention=event["draft_schema"]["properties"]["status"]["enum"] == ["insufficient_evidence"],
            now_allows_abstention=alternative.verdict is None))
    return results


if __name__ == "__main__":
    data = replay(Path(sys.argv[1]), Path(sys.argv[2]))
    print(json.dumps(data, ensure_ascii=False, indent=2))
