"""Offline graph regression for conditional retrieval and evidence attribution."""

from copy import deepcopy
from dataclasses import replace
from pathlib import Path

import pytest

from novelty_agent_framework.report_inputs import load_verified_report_inputs, report_digest
import test_standard_workflow as graph


PAIR = 'all:"frequency mechanism" AND all:"signal"'
FULL = PAIR + ' AND all:"array"'
OTHER = ['all:"frequency method"', 'all:"frequency effect"']


def freeze_search_fixture(monkeypatch):
    startup = graph.prepare_startup

    def freeze_fixture(*args, input_contents, **kwargs):
        path = Path(__file__)
        return startup(*args, input_contents={**input_contents, path.name: path.read_bytes()}, **kwargs)

    monkeypatch.setattr(graph, "prepare_startup", freeze_fixture)


def test_short_route_window_closes_without_retry_and_preserves_actual_origin(tmp_path, monkeypatch, request):
    """Replay the B return pattern through standard research, review, archiving and report seals."""
    queries = []

    class Search(graph.Search):
        def search(self, query, *, limit):
            if "frequency" not in query:
                return super().search(query, limit=limit)
            queries.append(query)
            if query not in OTHER:
                return []
            hit, = super().search(query, limit=limit)
            start = 0 if query == OTHER[0] else 8
            return [hit if i == 0 else replace(
                hit, document_id=f"2201.{91000+i}", external_id=f"2201.{91000+i}v1",
                title=f"Synthetic alternative {i}", abstract=f"Unrelated material {i}.",
                url=f"https://example.test/2201.{91000+i}",
            ) for i in range(start, start + 8)][:limit]

    freeze_search_fixture(monkeypatch)
    monkeypatch.setattr(graph, "Search", Search)
    workspace, events, calls = graph.run(tmp_path, monkeypatch, request, scenario="short_window")
    assert queries == ['all:"frequency mechanism"', *OTHER]
    assert calls["ReportNarrativeDraft"] == 1 and events[-1]["status"] == "SUCCESS"
    plan, = [p for p in graph.read(workspace / "retrieval-plans.json")["novelty_point_plans"]
             if p["novelty_point_id"] == "NP-1"]
    rows = plan["executed_queries"]
    assert [r["status"] for r in rows] == ["succeeded"] * 3
    assert [(r["result_marker"], r["observed_hit_count"], len(r["results"])) for r in rows] == [
        ("zero_hits", 0, 0), ("has_hits", 8, 4), ("has_hits", 8, 4),
    ]
    for row in rows[1:]:
        assert [h["selection"] for h in row["observed_hits"]].count("outside_window") == 4
    task = graph.read(next(workspace.glob("research-runs/NP-1/*/attempt-1.json")))
    assert task["status"] == "completed" and not task["execution_failures"]
    assert not task["card_generation_audit"][-1]["incomplete_plan_routes"]
    submit, = [entry for entry in task["card_generation_audit"] if entry.get("receipt_id")]
    assert submit["route_context"]["scope"] == "work_bound"
    route, = submit["route_context"]["routes"]
    assert route["level"] == rows[1]["level"]
    source = task["evidence"][0]["provenance"]["source_record_id"]
    assert [r["strategy_id"] for r in rows if any(
        item["source_record_id"] == source for item in r["results"]
    )] == [rows[1]["strategy_id"]]
    index, sealed = load_verified_report_inputs(workspace)
    archive, = (tmp_path / "archive").glob(f"*/{index['run_id']}/workspace/{workspace.name}")
    assert load_verified_report_inputs(archive) == (index, sealed)


@pytest.mark.parametrize("selected", ["pair", "deepening"])
def test_fb4_credits_only_the_query_that_found_the_adopted_candidate(
    tmp_path, monkeypatch, request, selected,
):
    queries, visible = [], []

    class Search(graph.Search):
        def search(self, query, *, limit):
            if "frequency" not in query:
                return super().search(query, limit=limit)
            queries.append(query)
            assert 0 < limit <= 8
            if query in OTHER:
                return []
            hit, = super().search('all:"frequency mechanism"', limit=limit)
            assert query in {PAIR, FULL}
            if query == (PAIR if selected == "pair" else FULL):
                return [hit]
            # The other query returns a different record. Neither query may
            # take credit for the other one's evidence.
            return [replace(hit, document_id="2201.90003", external_id="2201.90003v1",
                            url="https://example.test/2201.90003", title="Separate array study",
                            abstract="Synthetic comparison for the alternate record.")]

    original_reply = graph.Chat.reply

    def reply(self, contract, scope, context, tools):
        answer = original_reply(self, contract, scope, context, tools)
        if contract == "RouteDraftSet" and scope["point_id"] == "NP-1":
            answer = deepcopy(answer)
            answer["routes"][0]["concepts"].extend([["signal"], ["array"]])
        if contract == "ResearchClose" and len(tools) == 1:
            data = tools[0]["data"]
            if any(row.get("stage") == "pair" for row in data["route_outcomes"]):
                visible.append(data)
                if selected == "deepening":
                    rid = data["results"][1]["source_record_id"]
                    return graph.call("reader", candidate={"source_record_id": rid, "part": "abstract"})
        return answer

    monkeypatch.setattr(graph, "Search", Search)
    monkeypatch.setattr(graph.Chat, "reply", reply)
    freeze_search_fixture(monkeypatch)
    workspace, events, calls = graph.run(tmp_path, monkeypatch, request, scenario="fb4")
    assert calls["RouteDraftSet"] == 2 and calls["ReportNarrativeDraft"] == 1
    assert queries == [PAIR, FULL, *OTHER]

    plans = {p["novelty_point_id"]: p for p in graph.read(
        workspace / "retrieval-plans.json"
    )["novelty_point_plans"]}
    plan = plans["NP-1"]
    assert plan["search_plans"][0]["route_policy"] == "fb4"
    assert "route_policy" not in plans["NP-2"]["search_plans"][0]
    assert len(plans["NP-2"]["executed_queries"]) == 3
    executed = plan["executed_queries"]
    assert [r["query"] for r in executed] == queries
    assert [r["stage"] for r in executed] == ["pair", "deepening", "full", "full"]
    assert [r["result_marker"] for r in executed] == ["has_hits", "has_hits", "zero_hits", "zero_hits"]
    decisions = plan["route_decisions"]
    assert [r["execution_id"] for r in decisions] == [r["execution_id"] for r in executed]
    pair, deeper = decisions[:2]
    assert pair["hit_count"] == deeper["hit_count"] == 1
    assert deeper["trigger_execution_id"] == pair["execution_id"]
    added = "2201.90003" if selected == "pair" else graph.CASE["materials"][0]["id"]
    assert deeper["additional_selected_keys"] == deeper["additional_keys"] == [f"source:arxiv:{added}v1"]
    assert [r["requests_used"] for r in decisions] == [1, 2, 3, 4]

    view, = visible
    pair_hit, narrow_hit = view["results"]
    assert pair_hit["source_record_id"] != narrow_hit["source_record_id"]
    for hit, row, expression in zip(
        (pair_hit, narrow_hit), executed[:2], ("C1 AND C2", "C1 AND C2 AND C3"), strict=True,
    ):
        assert hit["source_record_id"] == row["results"][0]["source_record_id"]
        assert hit["route_context"]["scope"] == "record_bound"
        route, = hit["route_context"]["routes"]
        assert route["strategy_id"] == "S1"
        assert route["planned_expression"] == "C1 AND C2 AND C3"
        match, = route["matched_queries"]
        assert match["execution_id"] == row["execution_id"]
        assert match["source_record_id"] == hit["source_record_id"]
        assert match["expression"] == row["expression"] == expression

    task = graph.read(workspace / "research-runs/NP-1/T-1/attempt-1.json")
    assert task["status"] == "completed"
    read, = task["read_results"]
    evidence, = task["evidence"]
    card, = task["evidence_cards"]
    submit, close = task["card_generation_audit"]
    chosen = pair_hit if selected == "pair" else narrow_hit
    assert evidence["provenance"]["source_record_id"] == chosen["source_record_id"]
    assert evidence["provenance"]["read_id"] == read["read_id"]
    assert card["evidence_ids"] == [evidence["evidence_id"]]
    assert close["retained_receipts"] == close["draft"]["keep"] == [submit["receipt_id"]]
    route, = submit["route_context"]["routes"]
    assert route["matched_queries"] == chosen["route_context"]["routes"][0]["matched_queries"]

    report = graph.read(workspace / "report.json")
    conclusion, = [c for c in report["conclusions"] if c["novelty_point_id"] == "NP-1"]
    assert conclusion["supporting_card_ids"] == [card["card_id"]]
    assert card in report["sources"]["cards"]
    assert events[-1]["status"] == "SUCCESS"
    index, sealed = load_verified_report_inputs(workspace)
    gate = graph.read(workspace / "integrity/gate-b.json")
    assert index["require_gate_b"] and gate["validation_passed"]
    assert index["approved_report_sha256"] == gate["report_sha256"] == report_digest(report)
    archive, = (tmp_path / "archive").glob(f"*/{index['run_id']}/workspace/{workspace.name}")
    assert load_verified_report_inputs(archive) == (index, sealed)
    for suffix in ("report", "concise"):
        path = Path("report") / f"{workspace.name}-{suffix}.md"
        assert (workspace / path).stat().st_size > 0
        assert (workspace / path).read_bytes() == (archive / path).read_bytes()
