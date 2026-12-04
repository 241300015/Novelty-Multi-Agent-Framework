"""Registered one-shot execution with synthetic papers, an isolated ledger and no network."""

import asyncio
from dataclasses import replace
from hashlib import sha256
import io
import json
from pathlib import Path
import socket
from types import SimpleNamespace
import urllib.request
from xml.etree import ElementTree as ET

import httpx
import pytest

from novelty_agent_framework.core.trajectory import replay
from novelty_agent_framework.experiments.holdout_study import Pin, freeze
from scripts import holdout_snapshot_sources as sources
from scripts import run_holdout_arm as runner
import test_agent_legacy_replay as legacy
from test_holdout_snapshot import SECOND, TITLES, atom, make_snapshot
from test_holdout_study import files
from test_standard_paper_fixture import plan
from test_standard_workflow import Chat, call, source


@pytest.fixture(autouse=True)
def isolated(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "synthetic-only-secret")

    def forbidden(*args, **kwargs):
        raise AssertionError("no network in holdout runner tests")

    monkeypatch.setattr(socket.socket, "connect", forbidden)
    monkeypatch.setattr(socket, "getaddrinfo", forbidden)


@pytest.fixture
def study(files, monkeypatch):
    monkeypatch.setattr(runner, "ROOT", files)
    decision = files / "anchored/eligibility.json"
    decision.write_text(json.dumps({**json.loads(decision.read_text()), "decision": "exclude",
                                    "basis": "prior development exposure"}))
    for key in ("timesaf", "sparsepool", "lohrec"):
        paper = files / key / "paper-input.json"
        body = json.loads(paper.read_bytes())
        body["full_text"] = "Fabricated example. " * 450
        paper.write_text(json.dumps(body))
        for name in ("eligibility.json", "selection.json"):
            binding = paper.with_name(name)
            row = json.loads(binding.read_bytes())
            row["input_sha256"] = sha256(paper.read_bytes()).hexdigest()
            binding.write_text(json.dumps(row))
    material, _ = make_snapshot(files, atom_verification=True)
    path = files / "registered/registration.json"
    digest = freeze(path, protocol=Path("protocol.md"), intake=Path("."), material=material, root=files)
    schedule = json.loads((path.parent / "schedule.json").read_text())

    def args(index):
        slot = dict(next(s for s in schedule if s["phase"] == "live") if index == "live" else schedule[index])
        slot.pop("repeat")
        return dict(registration=path, registration_sha256=digest, **slot)

    return args


def test_preflight_is_local_and_does_not_claim_or_spend(study, monkeypatch):
    first = runner.execute_one(**study(0))
    other = runner.execute_one(**study(1))
    live = runner.execute_one(**study("live"))
    assert first["phase"] == "offline" and live["phase"] == "live"
    assert first["input_sha256"] == other["input_sha256"] and first["arm"] != other["arm"]
    assert first["material_sha256"] == live["material_sha256"]
    assert first["available_usd"] == live["available_usd"] == "18.087149000"
    assert first["first_reservation_usd"] == "0.526024000"
    assert not (runner.ROOT / "registered/runs").exists()
    with pytest.raises(runner.Refused, match="previous_slot"):
        runner.execute_one(**study(1), execute=True)
    with pytest.raises(ValueError, match="digest"):
        runner.execute_one(**{**study(0), "registration_sha256": "0" * 64}, execute=True)
    with pytest.raises(runner.Refused, match="not_registered"):
        runner.execute_one(**{**study(0), "paper": "anchored"}, execute=True)
    monkeypatch.setenv("NOVELTY_RESEARCH_MODEL", "ignored")
    configs = [runner.configuration(runner.ROOT, mode) for mode in runner.ARMS]
    legacy, standard = configs
    for config in configs:
        assert set(config.models) == {runner.MODEL}
        assert config.project.workflow.metadata_verification_enabled
        assert config.project.workflow.metadata_sources == {"arxiv": {"enabled": True}}
        assert config.researcher.tools.database_search.full_text_limit_per_task == 0
        assert not config.researcher.tools.browser.enabled and not config.researcher.tools.web_search.enabled
        assert config.project.runtime_debug.trajectory == "approved"
    assert legacy.project == standard.project
    assert legacy.researcher.harness.per_tool_limits == standard.researcher.harness.per_tool_limits
    assert all(getattr(legacy, role).model == getattr(standard, role).model for role in runner.ROLES)


@pytest.mark.parametrize("field,value", [
    ("references", ["extra"]), ("metadata", {"contact": "unapproved"}),
    ("full_text", "%PDF-1.5"), ("full_text", "file:///not-input"), ("full_text", "data:text/plain;base64,aaa"),
])
def test_only_the_approved_text_shape_can_enter_the_graph(tmp_path, monkeypatch, field, value):
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    paper = {"paper_id": "paper-" + "a" * 24, "title": "Synthetic", "full_text": "excerpt", field: value}
    path = tmp_path / "input.json"
    path.write_text(json.dumps(paper))
    item = SimpleNamespace(input=Pin.bind(tmp_path, path), paper_id=paper["paper_id"])
    with pytest.raises(runner.Refused, match="unapproved_"):
        runner.selected_input(item)


@pytest.mark.parametrize("url", [
    "https://arxiv.org/pdf/1234.12345v1", "https://arxiv.org/html/1234.12345v1",
    "https://arxiv.org/abs/1234.12345", "https://other.example/api/query",
    "https://arxiv.org/abs/1234.12345v1",
    "https://export.arxiv.org/api/query?search_query=a&extra=forbidden",
    "http://export.arxiv.org/api/query", "https://arxiv.org:8443/abs/1234.12345v1",
])
def test_live_http_is_limited_to_versioned_metadata_and_atom(url):
    with pytest.raises(runner.Refused):
        runner.allow_arxiv(httpx.Request("GET", url), "live")
    for approved in (sources.search_url("all:graph", 2), sources.ids_url([SECOND]), sources.confirmation_url([SECOND])):
        runner.allow_arxiv(httpx.Request("GET", approved), "live")
        for phase, request in [
            ("offline", httpx.Request("GET", approved)),
            ("live", httpx.Request("POST", approved)),
            ("live", httpx.Request("GET", approved, headers={"Authorization": "forbidden"})),
        ]:
            with pytest.raises(runner.Refused):
                runner.allow_arxiv(request, phase)


def test_direct_chat_and_wrong_endpoint_never_reach_opener(monkeypatch):
    sent = []
    monkeypatch.setattr(urllib.request.OpenerDirector, "open", lambda *a, **kw: sent.append(1))
    body = json.dumps(dict(model=runner.MODEL, service_tier="default", reasoning_effort="none")).encode()
    with runner.transports("offline"):
        with pytest.raises(runner.Refused, match="outside_chat_scope"):
            runner.allow_chat(urllib.request.Request("https://other.example", body))
        with pytest.raises(RuntimeError):
            urllib.request.urlopen(urllib.request.Request(runner.CHAT, body), timeout=1)
        for private in ("/home/person/paper", "C:/Users/person/paper", "synthetic-only-secret"):
            data = json.dumps({**json.loads(body), "messages": [{"role": "user", "content": private}]}).encode()
            with pytest.raises(runner.Refused, match="unapproved_local_content"):
                runner.allow_chat(urllib.request.Request(runner.CHAT, data))
    assert not sent
    assert runner.NoRedirect().redirect_request(None, None, 307, None, None, runner.CHAT) is None


def test_live_transport_keeps_raw_exclusions_and_independent_version_checks(tmp_path, monkeypatch):
    path, _ = make_snapshot(tmp_path, atom_verification=True)
    monkeypatch.setattr(runner, "ROOT", tmp_path)
    monkeypatch.setattr(sources, "ROOT", tmp_path)
    monkeypatch.setattr(sources, "time", SimpleNamespace(time=lambda: 100.0, sleep=lambda _: None))
    requests = []

    def get(self, request):
        requests.append(request.url)
        rows = [(SECOND, TITLES[SECOND])]
        if "search_query" in request.url.params:
            rows.append(("2604.12648v2", "Same source, another version"))
        return httpx.Response(200, content=atom(rows), request=request)

    monkeypatch.setattr(httpx.HTTPTransport, "handle_request", get)
    audit = tmp_path / "live/retrieval.jsonl"
    with runner.transports("live"), runner.retrieval("live", Pin.bind(tmp_path, path), audit) as source:
        hits = source.search('all:"graph pooling"', limit=2)
        assert [hit.external_id for hit in hits] == [SECOND]
        result = source.validator().metadata_retrieval.retrieve(sources.edition_query(SECOND))
        assert result.status == "complete"
    rows = [json.loads(line) for line in audit.read_text().splitlines()]
    assert rows[0]["excluded"][0]["reason"] == "same_source"
    assert str(requests[-1]) == sources.confirmation_url([SECOND])
    assert sum(r["physical_requests"] for r in rows) == len(requests)
    for row in rows:
        for item in row["sources"]:
            assert sources.contents(audit.parent, item)


def test_both_roles_keep_each_failed_archive_and_charge_attempts_once(study, monkeypatch):
    requests = []

    def timeout(self, request, **kwargs):
        requests.append(request.data)
        raise TimeoutError("private failure text")

    monkeypatch.setattr(urllib.request.OpenerDirector, "open", timeout)
    for i in (0, 1):
        start = len(requests)
        info = runner.execute_one(**study(i))
        path = runner.ROOT / info["output"]
        receipt = runner.execute_one(**study(i), execute=True)
        assert receipt["status"] == "failed" and receipt["run_id"], receipt
        assert receipt["budget"]["run"]["unknown"] == len(requests) - start > 0
        assert receipt["trace"]["wire_hashes_match"] and receipt["trace"]["missing_parsed_replies"] > 0
        assert json.loads((path / "receipt.json").read_text()) == receipt
        assert "private failure text" not in (path / "receipt.json").read_text()
        assert (path / "launch.json").is_file() and (path / "archive-inspection.json").is_file()
        with pytest.raises(runner.Refused, match="already_claimed"):
            runner.execute_one(**study(i), execute=True)
    assert all(b"%PDF-" not in body and b"synthetic registration" not in body for body in requests)
    assert all(str(runner.ROOT).encode() not in body and b"paper-input/snapshots/" not in body for body in requests)


def test_final_local_refusal_releases_reservation_without_dispatch(study, monkeypatch):
    sent = []

    def refuse(request):
        raise runner.Refused("unapproved_local_content")

    monkeypatch.setattr(runner, "allow_chat", refuse)
    monkeypatch.setattr(urllib.request.OpenerDirector, "open", lambda *a, **kw: sent.append(1))
    receipt = runner.execute_one(**study(0), execute=True)
    costs = receipt["budget"]["run"]
    assert receipt["status"] == "failed" and not sent
    assert costs["not_dispatched"] > 0 and not (costs["pending"] or costs["unknown"] or costs["settled"])
    assert receipt["trace"]["sent"] == 0 and receipt["trace"]["wire_hashes_match"]


@pytest.mark.parametrize("interruption", [KeyboardInterrupt, asyncio.CancelledError])
def test_cancelled_launch_stays_claimed_and_never_sends(study, monkeypatch, interruption):
    def interrupt(*args):
        raise interruption

    monkeypatch.setattr(runner, "retrieval", interrupt)
    result = runner.execute_one(**study(0), execute=True)
    assert result["status"] == "cancelled" and result["budget"]["run"]["settled"] == 0
    assert result["error_type"] == interruption.__name__
    assert result["retrieval_sha256"] is None
    with pytest.raises(runner.Refused, match="already_claimed"):
        runner.execute_one(**study(0), execute=True)


def test_late_writer_cannot_be_frozen_as_a_terminal_receipt(study, monkeypatch):
    path = runner.ROOT / runner.execute_one(**study(0))["output"]
    pending = []

    def interrupt(*args):
        paper_id = json.loads((path / "launch.json").read_text())["paper_id"]
        run = path / paper_id / "runtime/run-pending"
        run.mkdir(parents=True)
        pending.append(runner._writer(run, fresh=True))
        raise KeyboardInterrupt

    acquire = runner.stable_run
    monkeypatch.setattr(runner, "stable_run", lambda output, receipt: acquire(output, receipt, wait_seconds=0))
    monkeypatch.setattr(runner, "retrieval", interrupt)
    try:
        receipt = runner.execute_one(**study(0), execute=True)
    finally:
        for lease in pending:
            lease.close()
    assert receipt["status"] == "pending" and receipt["reason"] == "runtime_writer_pending"
    assert (path / "pending.json").exists() and not (path / "receipt.json").exists()
    with pytest.raises(runner.Refused, match="previous_slot_unfinished"):
        runner.execute_one(**study(1), execute=True)


@pytest.mark.parametrize("change", [{"available_usd": "0.10"}, {"pending": 1}])
def test_insufficient_first_reservation_or_unsettled_prior_call_never_claims_slot(study, monkeypatch, change):
    original = runner.summary
    monkeypatch.setattr(runner, "summary", lambda *a, **kw: {**original(*a, **kw), **change})
    with pytest.raises(runner.Refused, match="budget_unavailable"):
        runner.execute_one(**study(0), execute=True)
    assert not (runner.ROOT / "registered/runs").exists()


def test_isolated_legacy_matches_all_frozen_requests_except_two_local_file_fields(tmp_path, monkeypatch, request):
    build = runner.factory.build_standard_full_workflow
    normalize = legacy.Bindings.normalize
    checked = []

    def isolated_graph(*args, **kwargs):
        graph = build(*args, **kwargs)
        agent = graph.point_extractor
        agent.harness_config = replace(agent.harness_config, hide_input_paths=True)
        return graph

    def compare(self, text):
        if "messages" in json.loads(text):
            runner.check_public_text(text)
            assert self.source.workspace not in text and self.source.index_path not in text
            marker = r'\"paper_source\": {'
            checked.append(text.count(marker))
            # Restore historical placeholders only in the copy used for hash
            # comparison. The actual Chat payload still omits local paths.
            text = text.replace(marker, marker + r'\"workspace\": \"<workspace>\", \"index_path\": \"<snapshot>\", ')
        return normalize(self, text)

    monkeypatch.setattr(runner.factory, "build_standard_full_workflow", isolated_graph)
    monkeypatch.setattr(legacy.Bindings, "normalize", compare)
    legacy.test_legacy(tmp_path, monkeypatch, request, debug=True, trajectory="approved")
    assert checked == [1] * 4 + [0] * 21


def test_real_standard_graph_reconciles_public_chat_and_registered_input(study, monkeypatch):
    fake = Chat()
    sent = []

    def respond(self, request, **kwargs):
        sent.append(request.data)
        payload = json.loads(request.data)
        messages = payload["messages"]
        kind = json.loads(messages[0]["content"].split("# 结束对象\n")[1])["title"]
        context = ET.fromstring(messages[1]["content"])
        scope = json.loads(context.find("scope_xml/*").text)
        tools = [json.loads(m["content"]) for m in messages if m["role"] == "tool"]
        if kind == "Generation" and len(tools) < 3:
            segments = source(context, "segment_index")
            answer = call("paper_read", segment_id=segments[len(tools)]["segment_id"])
            answer[0]["id"] = f"study-read-{len(tools)}"
        elif kind == "Generation":
            claim = "Fabricated example"
            answer = {"points": [{"claim": claim, "technical_features": [claim],
                                  "source_locations": [tools[0]["data"]["source_location"]]}]}
        elif kind == "Review":
            answer = {"candidate_version": scope["candidate_version"],
                      "point_reviews": [{"point_id": "NP-1", "status": "pass"}],
                      "missing_contributions": [], "comparisons": []}
        elif kind == "RouteDraftSet":
            answer = plan()
            answer["routes"][0]["concepts"] = [["graph pooling"]]
        elif kind == "ResearchClose" and not tools:
            answer = call("database_search", source_id="arxiv")
        elif kind == "StandardCardDraft":
            evidence = source(context, "card_evidence")
            feature, = source(context, "target")["feature_catalog"]
            assert evidence["publication_years"] == [2019]
            answer = {"support_status": "usable", "material_assessment": "摘要直接说明计数",
                      "material_evidence_ids": [evidence["evidence_id"]], "supplement_request": None,
                      "feature_judgments": [{
                          "work_id": evidence["work_id"], "feature_id": feature["feature_id"],
                          "relation": "supported", "basis_type": "direct_statement", "source_context": "author_method",
                          "reason": "摘要明确说明", "evidence_refs": [evidence["evidence_id"]],
                      }]}
        elif kind == "StandardPointDraft":
            answer = {"adopt": scope["completed_card_ids"], "discard": [], "narrative": {
                "status": "insufficient_evidence", "supplement_request": {"reason": "时间待核"},
            }}
        else:
            answer = fake.reply(kind, scope, context, tools)
        native = isinstance(answer, list)
        reply = {"tool_calls": answer, "content": None} if native else {"content": json.dumps(answer)}
        return io.BytesIO(json.dumps({
            "model": runner.MODEL, "service_tier": "default",
            "choices": [{"message": {"role": "assistant", "reasoning_content": "private-test-thought", **reply},
                         "finish_reason": "tool_calls" if native else "stop"}],
            "usage": {"prompt_tokens": 100, "completion_tokens": 10, "total_tokens": 110,
                      "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 0}},
        }).encode())

    monkeypatch.setattr(urllib.request.OpenerDirector, "open", respond)
    job = study(0)
    path = runner.ROOT / runner.execute_one(**job)["output"]
    result = runner.execute_one(**job, execute=True)
    assert result["status"] == "completed" and result["artifact_sha256"], result
    assert len(sent) == result["budget"]["run"]["settled"] > 0
    assert result["trace"]["wire_hashes_match"] and not result["trace"]["payload_gaps"]
    assert result["trace"]["tool_events"]["tool.request"] == result["trace"]["tool_events"]["tool.finished"] > 0
    assert result["started_at"] <= result["budget_started_at"] <= result["budget_finished_at"] <= result["finished_at"]
    audit = [json.loads(line) for line in (path / "retrieval.jsonl").read_text().splitlines()]
    assert result["retrieval_sha256"] == sha256((path / "retrieval.jsonl").read_bytes()).hexdigest()
    assert any(row["operation"] == "verify" and row["outcome"] == "ok" for row in audit)
    assert not any(row["physical_requests"] for row in audit)
    runtime = path / result["paper_id"] / "runtime" / result["run_id"]
    events = list(replay(runtime, run_id=runtime.name, paper_id=result["paper_id"]))
    trace = json.loads((path / result["paper_id"] / "point_extraction_trace.json").read_bytes())
    assert trace["budgets"]["used"]["generate"] == 4
    assert trace["budgets"]["used"]["read"] == 3
    assert [json.dumps(e["payload"], ensure_ascii=False).encode() for e in events if e["kind"] == "model.request"] == sent
    inputs, = (path / ".startup").glob("*/inputs/paper-input.json")
    assert sha256(inputs.read_bytes()).hexdigest() == result["input_sha256"]
    assert not list(inputs.parent.glob("*.pdf"))
    assert "private-test-thought" not in json.dumps(events)
    for file in path.rglob("*"):
        if file.is_file():
            data = file.read_bytes()
            assert b"synthetic-only-secret" not in data and b"private-test-thought" not in data
    (path / "retrieval.jsonl").write_bytes(b"")
    with pytest.raises(runner.Refused, match="previous_receipt_mismatch"):
        runner.execute_one(**study(1), execute=True)
