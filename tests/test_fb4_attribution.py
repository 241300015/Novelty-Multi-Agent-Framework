"""A planned third concept never counts as a hit without an actual return."""

from datetime import UTC, datetime
import json
from types import SimpleNamespace as Row

import pytest

from novelty_agent_framework.core.evidence_bindings import (
    record_search_routes, retrieved_routes, work_route_context,
)
from novelty_agent_framework.core.standard_evidence import EvidenceLedger
from novelty_agent_framework.core.recovery_planning import recovery_attempts
from novelty_agent_framework.core.recovery_policy import plan_recovery
from novelty_agent_framework.persistence import persist_retrieval_plans, persist_task_retrieval_audit
from novelty_agent_framework.schemas.domain import PaperInput
from novelty_agent_framework.schemas.references import ResearchBundle, SearchExecution, SearchExecutionStatus, SourceKind
from novelty_agent_framework.schemas.research import TaskResearchResult
from novelty_agent_framework.schemas.search_routes import FB4RouteDraftSet
from novelty_agent_framework.tools import EvidenceCardBuilder
from test_evidence_card_builder import prepare_store, scope
from test_fb4_planner import three_groups
from test_independent_search_routes import POINT, TASK
from test_standard_evidence import close


def case():
    plan = FB4RouteDraftSet.model_validate(three_groups(mixed=True)).bind(TASK)
    return Row(run_id="run", search_plan=plan, research_task=TASK, novelty_point=POINT)


def observation(stage="pair", ids=("A",), **overrides):
    pair = stage == "pair"
    variant = "S1-fb4-pair" if pair else "S1"
    hits = overrides.get("observed_hits", [{"rank": i, "source_record_id": ident, "selection": "selected"}
                                         for i, ident in enumerate(ids, 1)])
    parameters = dict(task_id=TASK.task_id, novelty_point_id=POINT.point_id, attempt=TASK.attempt,
                      fb4_receipt_version=1, provider_hit_count=len(hits), limit=8, observed_hits=hits,
                      strategy_id=variant, variant_id=variant, base_strategy="S1", level="direct_precedent",
                      route_policy="fb4", stage=stage, search_id="batch", trigger_execution_id=None if pair else "pair",
                      expression="C1 AND C2" if pair else "C1 AND C2 AND C3")
    return SearchExecution(execution_id=stage, run_id="run", source_id="arxiv", tool_name="database_search",
                           query=stage, parameters={**parameters, **overrides}, status="succeeded",
                           started_at=datetime(2026, 1, 1, tzinfo=UTC),
                           results=[dict(source_record_id=x, rank=i) for i, x in enumerate(ids, 1)])


def test_pair_only_return_keeps_planned_conditions_separate_at_record_and_work():
    request = case()
    observations = [observation(), observation("deepening", ("B",))]
    route, = record_search_routes(request, observations, "arxiv", "A")
    assert route["planned_expression"] == "C1 AND C2 AND C3" and "expression" not in route
    assert route["verify_on_read"] == request.search_plan.strategies[0].verify_on_read
    match, = route["matched_queries"]
    assert match["expression"] == "C1 AND C2" and match["execution_id"] == "pair"
    assert not record_search_routes(request, observations, "other", "A")
    records = [Row(source_kind=SourceKind.STRUCTURED_DATABASE, work_id="W", source_id="arxiv",
                   source_record_id=key) for key in ("A", "B")]
    bound = retrieved_routes(request, observations)
    context = work_route_context(request.search_plan, records, "W", bound)
    assert context["scope"] == "work_bound"
    assert [(m["source_record_id"], m["execution_id"]) for m in context["routes"][0]["matched_queries"]] == [
        ("A", "pair"), ("B", "deepening"),
    ]


@pytest.mark.parametrize("override", [{"expression": "C1 AND C3"}, {"attempt": 99},
                                      {"novelty_point_id": "other"}, {"route_policy": None},
                                      {"strategy_id": "S9", "variant_id": "S9"}, {"search_id": ""},
                                      {"attempt": None}])
def test_misbound_returns_cannot_supply_fb4_context(override):
    assert not record_search_routes(case(), [observation(**override)], "arxiv", "A")


def test_a_missing_preselection_receipt_cannot_be_counted_as_an_empty_search():
    original = observation(ids=(), observed_hits=[{"rank": 1, "selection": "outside_window"}])
    for hits in (None, []):
        row = original.model_dump()
        if hits is None:
            del row["parameters"]["observed_hits"]
        else:
            row["parameters"]["observed_hits"] = hits
        with pytest.raises(ValueError, match="provider receipt"):
            SearchExecution.model_validate(row)
    with pytest.raises(ValueError, match="provider receipt"):
        observation(observed_hits=[])


def test_outside_window_hit_cannot_be_replaced_by_a_broad_query_record():
    pair = observation()
    deep = observation("deepening", ids=(), observed_hits=[{"rank": 1, "selection": "outside_window"}])
    deep.results = pair.results
    with pytest.raises(ValueError, match="provider ranks"):
        SearchExecution.model_validate(deep.model_dump())
    route, = record_search_routes(case(), [pair, deep], "arxiv", "A")
    assert [q["execution_id"] for q in route["matched_queries"]] == ["pair"]
    del deep.parameters["fb4_receipt_version"]
    historical = SearchExecution.model_validate(deep.model_dump())
    assert not historical.has_bound_fb4_results()


def test_deepening_requires_positive_pair_from_the_same_search_even_out_of_order():
    request = case()
    deep = observation("deepening", ("B",))
    for preceding in ([], [observation(search_id="other")], [observation(ids=())]):
        assert not record_search_routes(request, [deep, *preceding], "arxiv", "B")
    assert record_search_routes(request, [deep, observation()], "arxiv", "B")
    partial = observation(ids=(), observed_hits=[{"rank": 1, "selection": "unmapped"}])
    partial.status = SearchExecutionStatus.PARTIAL
    assert record_search_routes(request, [partial, deep], "arxiv", "B")


def bundle(status="positive"):
    deep = observation("deepening", ("B",))
    sent = status == "positive"
    return ResearchBundle(
        bundle_id="b", producer="test", search_executions=[observation(), *([deep] if sent else [])],
        route_decisions=[dict(
            search_id="batch", attempt=TASK.attempt,
            source_id="arxiv", task_id=TASK.task_id, novelty_point_id=POINT.point_id, strategy_id="S1",
            base_strategy="S1", level="direct_precedent", expression="C1 AND C2 AND C3", stage="deepening",
            status=status, reason=status, query=deep.query if sent else None, execution_id="deepening" if sent else None,
            trigger_execution_id="pair", requests_used=2 if sent else 1, requests_budget=6,
            per_query_limit=8, candidate_output_limit=8, hit_count=1 if sent else None,
        )],
    )


def test_positive_pair_requires_its_linked_deepening_but_empty_pair_is_terminal():
    def incomplete(events, bundles):
        scope = Row(_request=case(), _searches={e.execution_id: e for e in events})
        return [r["strategy_id"] for r in EvidenceLedger._coverage(scope, bundles)["incomplete_plan_routes"]]

    b = bundle()
    assert incomplete([observation(ids=())], []) == []
    assert incomplete([observation(ids=(), observed_hits=[{"rank": 1, "selection": "outside_window"}])], []) == ["S1"]
    assert incomplete([observation()], [bundle("compile_failed")]) == ["S1"]
    assert incomplete(b.search_executions, [b]) == []
    b.route_decisions[0].trigger_execution_id = "other"
    assert incomplete(b.search_executions, [b]) == ["S1"]
    for field, value in (("query", "unrelated"), ("expression", "C999"), ("hit_count", 99)):
        b = bundle()
        setattr(b.route_decisions[0], field, value)
        assert incomplete(b.search_executions, [b]) == ["S1"]


def test_unsent_step_survives_persistence_outside_the_query_count(tmp_path):
    b = bundle("compile_failed")
    result = TaskResearchResult(task_id=TASK.task_id, novelty_point_id=POINT.point_id, status="partial",
                                research_bundles=[b], steps_used=1)
    paper = PaperInput(paper_id="paper", title="Test", full_text="Test")
    path = persist_task_retrieval_audit(paper, [TASK], [result], search_plans=[case().search_plan],
                                        rounds=1, output_root=tmp_path)
    point, = json.loads(path.read_bytes())["novelty_point_plans"]
    query, = point["executed_queries"]
    assert query["expression"] == "C1 AND C2" and query["execution_id"] == "pair"
    decision, = point["route_decisions"]
    assert decision["status"] == "compile_failed" and decision["query"] is None
    assert point["query_plan"]["queries"] == ["pair"]


def test_fb4_increment_is_counted_by_route_and_deduplicated_across_points(tmp_path):
    decision = bundle().route_decisions[0].model_dump(mode="json")
    rows = [dict(decision, novelty_point_id=point, additional_keys=["A", "B"],
                 additional_selected_keys=["A"]) for point in ("P1", "P2")]
    rows.append(dict(rows[0], source_id="other"))
    path = persist_retrieval_plans(PaperInput(paper_id="paper", title="Example", full_text="Example"),
                                   [], rounds=1, output_root=tmp_path, route_decisions=rows)
    assert json.loads(path.read_bytes())["fb4_totals"] == {
        "additional_keys": {"route_occurrences": 6, "distinct_in_run": 4},
        "additional_selected_keys": {"route_occurrences": 3, "distinct_in_run": 2},
    }


def test_fb4_close_and_interruption_reconstruct_serialized_bundle(tmp_path):
    builder = EvidenceCardBuilder(prepare_store(tmp_path))
    request = scope().model_copy(update={
        "novelty_point": POINT, "research_task": TASK, "search_plan": case().search_plan, "run_id": "run",
    })
    b = bundle()
    ledger = EvidenceLedger(builder, request)
    ledger.observe_search(b.search_executions)
    committed = ledger.close(close(), research_bundles=[b])
    assert ledger.close(close()) == committed
    restored = EvidenceLedger.restore(builder, request, invocation_id=ledger.invocation_id)
    assert restored.close(close()) == committed
    interrupted = EvidenceLedger(builder, request)
    interrupted.observe_search(b.search_executions)
    result = interrupted.interrupted("cancelled", research_bundles=[b.model_dump(mode="json")])
    assert result.research_bundles == [b]
    assert not result.card_generation_audit[-1]["incomplete_plan_routes"]


def test_no_visible_candidates_does_not_mean_provider_returned_nothing():
    from novelty_agent_framework.agents.independent_search_planner import _route_input

    e = observation(ids=(), observed_hits=[{"rank": 1, "selection": "outside_window"}])
    result = TaskResearchResult(task_id=TASK.task_id, novelty_point_id=POINT.point_id, status="completed",
                                search_executions=[e], steps_used=1)
    attempt, = recovery_attempts([TASK], [result], run_id="run")
    fact, = attempt.model_dump(mode="json")["searches"]
    assert fact["candidate_count"] == 0 and fact["observed_hit_count"] == 1
    follow_up = TASK.model_copy(update={"supplement_context": {"previous_attempts": [attempt.model_dump(mode="json")]}})
    shown, = _route_input(POINT, follow_up)["follow_up"]["previous_attempts"][0]["searches"]
    assert shown["candidate_count"] == 0 and shown["observed_hit_count"] == 1
    args = dict(paper_id="paper", run_id="run", points=[POINT], results=[result], reviews=[],
                insufficient=[], round_number=1, max_rounds=2)
    assert "coverage.no_match" not in str(plan_recovery(**args))
    result.search_executions = [observation(ids=(), observed_hits=[])]
    assert "coverage.no_match" in str(plan_recovery(**args))
