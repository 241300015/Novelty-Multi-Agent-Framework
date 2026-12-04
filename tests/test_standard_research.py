"""Run the production single-task boundary against the same materials as the frozen graph."""

import asyncio
from io import BytesIO
import json
from pathlib import Path

import pytest

from novelty_agent_framework.config import factory, load_application_config
from novelty_agent_framework.core.target_paper_identity import identity_from_paper
from novelty_agent_framework.schemas import NoveltyPoint, ResearchTask, TaskResearchRequest
from novelty_agent_framework.schemas.failures import RecoveryAction, RecoveryDecision
from novelty_agent_framework.schemas.search_routes import RouteDraftSet
from test_agent_legacy_replay import (
    ArxivQueryAdapter, CASE, FIXTURE, PAPER, RetrievalSource, RetrievalSourceRegistry, Search, read,
)


def task_request(recovery=None):
    task = ResearchTask(task_id="T-1", novelty_point_id="NP-1", task_type="initial", language="en")
    routes = read(FIXTURE / "replay.json")["calls"][4]["reply"]
    return TaskResearchRequest(
        subject_paper_id=PAPER.paper_id, run_id="standard-test", research_task=task,
        novelty_point=NoveltyPoint(point_id="NP-1", claim=CASE["materials"][0]["feature"],
                                  technical_features=[CASE["materials"][0]["feature"]]),
        search_plan=RouteDraftSet.model_validate(routes).bind(task),
        target_identity=identity_from_paper(PAPER), recovery=recovery,
    )


def researcher(tmp_path, monkeypatch, **options):
    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "fixture-only")
    profile = Path(__file__).resolve().parents[1] / "config/profiles/local-dev-4b.json"
    config = load_application_config(environ={}, profile_path=profile, overrides={
        "researcher": {"execution_mode": "standard", **options},
        "project": {"workflow": {"metadata_verification_enabled": False}},
    })
    if config.researcher.standard.status_mode != "off":
        # Only the intercepted transport below simulates support for standalone status.
        config.models[config.researcher.model.alias].capabilities.chat.legal_status_slot = "user"
    sources = RetrievalSourceRegistry()
    sources.register("arxiv", lambda _: RetrievalSource(
        source_id="arxiv", query_adapter=ArxivQueryAdapter(), search_tool=Search()))
    graph = factory.build_standard_full_workflow(config, output_root=tmp_path, source_registry=sources)
    return graph.services.task_researcher


def call(name, args, ident):
    return {"id": ident, "type": "function",
            "function": {"name": name, "arguments": json.dumps(args, ensure_ascii=False)}}


def end(*ids):
    return {"keep": list(ids), "withdraw": [], "scope_note": "Synthetic task only",
            "open_questions": ["Date not independently verified"],
            "no_evidence_reason": None if ids else "No eligible evidence retained"}


def run(monkeypatch, role, decide, request=None):
    sent, errors = [], []

    def respond(request, **kwargs):
        wire = json.loads(request.data)
        sent.append(wire)
        try:
            answer = decide(len(sent), wire)
        except Exception as exc:
            errors.append(exc)
            raise
        calls = isinstance(answer, list)
        message = ({"tool_calls": answer} if calls else {"content": json.dumps(answer)})
        return BytesIO(json.dumps({"model": wire["model"], "choices": [{
            "message": {"role": "assistant", **message}, "finish_reason": "tool_calls" if calls else "stop",
        }]}).encode())

    monkeypatch.setattr("urllib.request.urlopen", respond)
    result = asyncio.run(role.ainvoke(request or task_request()))
    if errors:
        raise errors[0]
    return result, sent


def test_reader_mixed_address_gets_actionable_feedback_without_dispatch(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch)
    candidate = {}

    def decide(turn, wire):
        if turn == 1:
            return [call("database_search", {"source_id": "arxiv"}, "find")]
        view = json.loads(wire["messages"][-1]["content"])
        if turn == 2:
            candidate.update(source_record_id=view["data"]["results"][0]["source_record_id"], part="abstract")
            return [call("reader", {"candidate": candidate, "namespace": "research_reference"}, "bad")]
        if turn == 3:
            assert view["status"] == "denied" and view["cost"]["dispatches"] == 0
            assert "inside candidate" in view["error"]["message"]
            assert candidate["source_record_id"] not in view["error"]["message"]
            return [call("reader", {"candidate": {**candidate, "namespace": "research_reference"}}, "retry")]
        assert view["status"] == "ok" and view["data"]["spans"]
        return end()

    result, _ = run(monkeypatch, role, decide)
    assert len(result.read_results) == 1


def test_discover_read_submit_reuse_and_repair_close(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch)
    assert not hasattr(role, "harness")
    keep = []

    def decide(turn, wire):
        tools = {d["function"]["name"]: d["function"] for d in wire["tools"]}
        assert {"database_search", "reader", "load_skill", "submit_evidence"} <= tools.keys()
        db = tools["database_search"]
        assert "必须优先" not in db["description"]
        assert "query" not in db["parameters"]["properties"]
        if turn == 1:
            return [call("database_search", {"source_id": "arxiv"}, "find")]
        view = json.loads(wire["messages"][-1]["content"])
        if turn == 2:
            assert view["status"] == "ok", view
            rid = view["data"]["results"][0]["source_record_id"]
            return [call("reader", {"candidate": {"source_record_id": rid, "part": "abstract"}}, "read")]
        if turn == 3:
            assert view["status"] == "ok", view
            span = view["data"]["spans"][0]["span_ref"]
            card = read(FIXTURE / "replay.json")["calls"][9]["reply"]["card"]
            card["quote_selections"] = [{"span_ref": span, "interpretation": "Same mechanism", "confidence": .9}]
            return [call("submit_evidence", {"card": card}, "submit"),
                    call("database_search", {"source_id": "arxiv"}, "again")]
        if turn == 4:
            assert view["status"] == "reused" and view["cost"]["dispatches"] == 0, view
            receipt = json.loads(wire["messages"][-2]["content"])
            assert receipt["status"] == "ok", receipt
            keep.append(receipt["data"]["receipt_id"])
            return end()  # Omitting the active receipt must elicit a repair.
        return end(*keep)

    result, sent = run(monkeypatch, role, decide)
    assert result.status == "completed", (result.warnings, result.execution_failures)
    assert len(sent) == 5 and all(row["tools"] == sent[0]["tools"] for row in sent)
    assert len(result.evidence_cards) == len(result.evidence) == len(result.read_results) == 1
    assert len(result.search_executions) == 3
    assert len(result.research_bundles) == 1
    assert result.card_generation_audit[-1]["retained_receipts"] == keep
    assert result.read_results[0].text == CASE["materials"][0]["abstract"]
    assert result.candidate_audit[0].card_ids == [result.evidence_cards[0].card_id]


def test_scoped_recovery_pair_denials_and_no_evidence(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch, standard={"todos_enabled": True})
    recovery = RecoveryDecision(point_id="NP-1", action=RecoveryAction.RETRY_REQUEST,
                                reason="Retry the bound plan once", source_id="arxiv")

    def decide(turn, wire):
        names = {d["function"]["name"] for d in wire["tools"]}
        assert names == {"database_search", "reader", "submit_evidence"}
        if turn == 1:
            return [call("reference_search", {"query": "x"}, "outside"),
                    call("database_search", {"source_id": "arxiv"}, "allowed"),
                    call("database_search", {"source_id": "arxiv"}, "second")]
        replies = wire["messages"][-3:]
        assert [r["tool_call_id"] for r in replies] == ["outside", "allowed", "second"]
        assert [json.loads(r["content"])["status"] for r in replies] == ["denied", "ok", "denied"]
        return end()

    result, sent = run(monkeypatch, role, decide, task_request(recovery))
    assert len(sent) == 2 and len(result.search_executions) == 3
    assert not result.evidence_cards and result.card_generation_audit[-1]["draft"]["no_evidence_reason"]


def test_exhaustion_has_no_verified_close(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch, harness={"max_turns": 1})
    result, sent = run(monkeypatch, role, lambda *_: [call("database_search", {"source_id": "arxiv"}, "a")])
    assert len(sent) == 1 and result.status == "partial"
    assert result.card_generation_audit[-1]["draft"] is None
    assert any(f.code.value == "harness.budget.turns_exhausted" for f in result.execution_failures)


def test_status_todo_conflict_keeps_authoritative_rev_and_read_address(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch, standard={"status_mode": "append", "todos_enabled": True})

    def decide(turn, wire):
        messages = wire["messages"]
        assert messages[-1]["role"] == "user"
        tail = messages[-1]["content"]
        if turn == 1:
            assert "<agent_status " in tail
            return [call("rewrite_todo_list", {"expected_rev": 0, "items": [
                {"id": "r", "text": "Read abstract", "status": "pending"}]}, "plan"),
                call("update_todo_status", {"expected_rev": 0, "id": "r", "status": "in_progress"}, "stale")]
        envelope = json.loads(tail)
        status = envelope["agent_status"]
        assert envelope == {
            "source": "agent_status", "origin": "runtime", "user_amendment": False,
            "grants_authority": False, "agent_status": status,
        }
        assert envelope["user_amendment"] is envelope["grants_authority"] is False
        assert status["seq"] == turn
        assert messages[-2]["role"] == "tool"
        reply = json.loads(messages[-2]["content"])
        assert "agent_status" not in reply
        assert status["plan"]["todo_rev"] == 1
        if turn == 2:
            assert [m["role"] for m in messages] == ["system", "user", "assistant", "tool", "tool", "user"]
            assert [m["tool_call_id"] for m in messages[-3:-1]] == ["plan", "stale"]
            assert "agent_status" not in json.loads(messages[-3]["content"])
            assert reply["status"] == "error" and reply["data"]["rev"] == 1
            assert reply["data"]["changed_ids"] == ["r"]
            return [call("database_search", {"source_id": "arxiv"}, "search")]
        if turn == 3:
            rid = reply["data"]["results"][0]["source_record_id"]
            return [call("reader", {"candidate": {"source_record_id": rid, "part": "abstract"}}, "read")]
        page, = status["progress"]["recent_pages"]
        assert page["char_start"] == 0 and page["char_end"] == len(CASE["materials"][0]["abstract"])
        return end()

    result, sent = run(monkeypatch, role, decide)
    assert len(sent) == 4
    for older, newer in zip(sent, sent[1:]):
        assert newer["messages"][:len(older["messages"])] == older["messages"]
    assert result.status == "completed" and not result.execution_failures
    assert result.card_generation_audit[-1]["draft"]["no_evidence_reason"]


def test_denied_read_budget_is_a_gap_even_after_a_valid_close(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch, harness={"max_total_tool_calls": 1})

    def decide(turn, wire):
        if turn == 1:
            return [call("database_search", {"source_id": "arxiv"}, "search")]
        view = json.loads(wire["messages"][-1]["content"])
        if turn == 2:
            rid = view["data"]["results"][0]["source_record_id"]
            return [call("reader", {"candidate": {"source_record_id": rid, "part": "abstract"}}, "read")]
        assert view["status"] == "denied"
        return end()

    result, _ = run(monkeypatch, role, decide)
    assert result.status == "partial" and not result.read_results
    assert [f.code.value for f in result.execution_failures] == ["harness.budget.tool_calls_exhausted"]


def test_wire_binds_only_observed_route_and_distinguishes_failed_from_empty(tmp_path, monkeypatch):
    original = Search.search

    def mixed(self, query, *, limit):
        if "effect" in query:
            raise TimeoutError("synthetic outage")
        if "method" in query:
            return []
        return original(self, query, limit=limit)

    monkeypatch.setattr(Search, "search", mixed)
    role = researcher(tmp_path, monkeypatch)

    def decide(turn, wire):
        if turn == 1:
            return [call("database_search", {"source_id": "arxiv"}, "search")]
        view = json.loads(wire["messages"][-1]["content"])
        data = view["data"]
        assert view["status"] == "partial"
        assert {(e["strategy_id"], e["status"], e["returned_records"]) for e in data["route_outcomes"]} == {
            ("S1", "succeeded", 1), ("S2", "succeeded", 0), ("S3", "failed", 0),
        }
        route, = data["results"][0]["route_context"]["routes"]
        assert route["strategy_id"] == "S1" and route["verify_on_read"] == "Check mechanism."
        return end()

    result, _ = run(monkeypatch, role, decide)
    assert result.status == "partial" and result.execution_failures


def test_caller_cancellation_propagates_after_recording_interruption(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch)

    async def cancel(*args, **kwargs):
        raise asyncio.CancelledError

    monkeypatch.setattr(role.model_client, "acomplete", cancel)
    with pytest.raises(asyncio.CancelledError):
        asyncio.run(role.ainvoke(task_request()))


def test_only_explicit_directive_helpers_are_visible(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch, standard={
        "todos_enabled": True, "recovery_auxiliary_tools": {"retry_request": ["load_skill"]},
    })
    recovery = RecoveryDecision(point_id="NP-1", action=RecoveryAction.RETRY_REQUEST,
                                reason="One scoped retry", source_id="arxiv")

    def decide(turn, wire):
        assert {t["function"]["name"] for t in wire["tools"]} == {
            "reader", "database_search", "submit_evidence", "load_skill",
        }
        return end()

    run(monkeypatch, role, decide, task_request(recovery))


def test_optional_plan_denial_does_not_change_business_status(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch, standard={"todos_enabled": True}, harness={"max_total_tool_calls": 1})

    def decide(turn, wire):
        if turn == 1:
            return [call("database_search", {"source_id": "arxiv"}, "discover"),
                    call("rewrite_todo_list", {"expected_rev": 0, "items": []}, "plan")]
        view = json.loads(wire["messages"][-1]["content"])
        assert view["error"]["code"] == "harness.budget.tool_calls_exhausted"
        return end()

    result, _ = run(monkeypatch, role, decide)
    assert result.status == "completed" and not result.execution_failures
