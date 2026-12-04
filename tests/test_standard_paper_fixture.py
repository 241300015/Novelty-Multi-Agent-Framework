"""Exercise the paid-run harness entirely offline, including its transport cap."""

import io
import json
import urllib.request
from xml.etree import ElementTree as ET

import pytest

from novelty_agent_framework.response_language import CHINESE_EXPLANATIONS
from novelty_agent_framework.schemas import ResearchTask
from novelty_agent_framework.schemas.search_routes import RouteDraftSet
from scripts import run_standard_paper_fixture as fixture
from test_standard_workflow import Chat, call, source


def plan():
    return {"routes": [
        {"level": level, "concepts": terms, "purpose": "Find synthetic records", "verify_on_read": "Check attribution"}
        for level, terms in (
            ("direct_precedent", [["frequency sketch", "other"], ["graph counters"]]),
            ("similar_mechanism", [["node occurrences"]]),
            ("similar_effect", [["frequency"], ["counter"]]),
        )
    ]}


def test_expanded_development_case_has_its_own_record_and_preserves_real_misses(tmp_path):
    target, original = fixture.sample()
    same_target, expanded = fixture.sample(expanded=True)
    assert target == same_target and original["id"] != expanded["id"]
    assert "node count" not in original["abstract"]
    routes = plan()
    routes["routes"][0]["concepts"] = [["frequency sketch"], ["node count"]]
    task = ResearchTask(task_id="T-1", novelty_point_id="NP-1", task_type="initial", language="en")
    for material, expected in ((original, 0), (expanded, 1)):
        catalog = fixture.LocalCatalog(material, tmp_path)
        query = catalog.compile(RouteDraftSet.model_validate(routes).bind(task))[0]
        assert len(catalog.search(query.query, limit=1)) == expected


def test_unordered_development_index_still_requires_every_concept(tmp_path):
    _, material = fixture.sample(expanded=True)
    routes = plan()
    routes["routes"][0]["concepts"] = [["graph node frequency sketch"], ["node occurrence count"]]
    routes["routes"][1]["concepts"] = [["frequency sketch"], ["absent term"]]
    task = ResearchTask(task_id="T-1", novelty_point_id="NP-1", task_type="initial", language="en")
    for unordered in (False, True):
        catalog = fixture.LocalCatalog(material, tmp_path, all_words=unordered)
        first, missing, _ = catalog.compile(RouteDraftSet.model_validate(routes).bind(task))
        assert bool(catalog.search(first.query, limit=1)) is unordered
        assert catalog.search(missing.query, limit=1) == []


def test_catalog_searches_only_its_declared_fields_and_bound_plans(tmp_path):
    _, material = fixture.sample()
    catalog = fixture.LocalCatalog(material, tmp_path)
    task = ResearchTask(task_id="T-1", novelty_point_id="NP-1", task_type="initial", language="en")
    both, abstract, missing = catalog.compile(RouteDraftSet.model_validate(plan()).bind(task))
    for item in (both, abstract):
        hit, = catalog.search(item.query, limit=1)
        assert hit.abstract == material["abstract"] and hit.title == material["title"]
    assert catalog.search(missing.query, limit=1) == []
    with pytest.raises(ValueError, match="fixture_missing_query"):
        catalog.search('all:"frequency sketch"', limit=1)
    assert catalog.queries == {"fixture_match": 2, "fixture_no_match": 1, "fixture_missing_query": 1}


@pytest.mark.parametrize("limit", [1, 20, 25])
def test_dispatch_rejects_other_models_endpoints_and_counts_failures(tmp_path, limit):
    attempts = []

    def fail(request):
        attempts.append(request)
        raise TimeoutError

    guard = fixture.Dispatch(tmp_path, fail, limit=limit)
    model = json.dumps({"model": fixture.MODEL}).encode()
    with pytest.raises(ValueError):
        guard(urllib.request.Request("https://example.test/v1/chat/completions", model))
    with pytest.raises(ValueError):
        guard(urllib.request.Request(fixture.ENDPOINT, b'{"model":"other"}'))
    request = urllib.request.Request(fixture.ENDPOINT, model)
    for _ in range(limit):
        with pytest.raises(TimeoutError):
            guard(request)
    with pytest.raises(ValueError, match="limit"):
        guard(request)
    assert len(attempts) == len(guard.path.read_text().splitlines()) == limit
    with pytest.raises(ValueError):
        fixture.Dispatch(tmp_path, fail, limit=26)


def test_review_recheck_must_match_both_the_original_and_the_observed_range():
    from scripts.verify_standard_paper_fixture import check_recheck, digest

    text = "abc"
    version = digest(text.encode())
    proof = dict(origin_card_id="C", source_record_id="S", artifact_id="A", artifact_hash=version,
                 read_id="R", char_start=1, char_end=3, exact_quote="bc")
    read = dict(read_id="R", artifact_id="A", artifact_hash=version, char_start=0, char_end=3, text_sha256=version)
    review = {"review_evidence": [proof], "reader_observations": [read]}
    args = (proof, review, "C", {"artifact_id": "A"}, {"source_record_id": "S"}, text)
    check_recheck(*args)
    proof["exact_quote"] = "ab"
    with pytest.raises(ValueError, match="interval"):
        check_recheck(*args)
    proof["exact_quote"] = "bc"
    read.update(char_end=2, text_sha256=digest(b"ab"))
    with pytest.raises(ValueError, match="outside"):
        check_recheck(*args)


def test_failed_transport_keeps_the_single_attempt_and_no_private_error(tmp_path, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "synthetic-offline")

    def fail(request, **kwargs):
        raise TimeoutError("synthetic-private-detail")

    output = tmp_path / "failed"
    summary = fixture.run(output, send=fail, limit=1)
    assert summary["run_status"] == "FAILED" and not summary["report_with_card"]
    assert summary["missing_usage"] == 1 and summary["tokens_observed"]["input_tokens"] is None
    assert summary["dispatches"] == 1 and summary["wire_hashes_match"]
    assert "synthetic-private-detail" not in (output / "summary.json").read_text()


@pytest.mark.parametrize("late_error", [False, True])
def test_offline_full_run_with_selected_deployment(tmp_path, monkeypatch, late_error):
    monkeypatch.setenv("OPENAI_API_KEY", "synthetic-offline")
    fake = Chat()
    requests = []

    def send(request, **kwargs):
        payload = json.loads(request.data)
        requests.append(payload)
        messages = payload["messages"]
        kind = json.loads(messages[0]["content"].split("# 结束对象\n")[1])["title"]
        context = ET.fromstring(messages[1]["content"])
        scope = json.loads(context.find("scope_xml/*").text)
        tools = [json.loads(m["content"]) for m in messages if m["role"] == "tool"]
        if kind == "Generation" and not tools:
            answer = call("paper_read", segment_id=source(context, "segment_index")[0]["segment_id"])
        elif kind == "Generation":
            claim = fixture.sample()[0].abstract
            answer = {"points": [{"claim": claim, "technical_features": [claim],
                                  "source_locations": [tools[0]["data"]["source_location"]]}]}
        elif kind == "Review":
            answer = {"candidate_version": scope["candidate_version"],
                      "point_reviews": [{"point_id": "NP-1", "status": "pass"}],
                      "missing_contributions": [], "comparisons": []}
        elif kind == "RouteDraftSet":
            answer = plan()
        elif kind == "ResearchClose" and not tools:
            answer = call("database_search", source_id="arxiv")
        elif kind == "StandardPointDraft":
            answer = {"adopt": scope["completed_card_ids"], "discard": [], "narrative": {
                "status": "insufficient_evidence", "supplement_request": {"reason": "时间待核"},
            }}
        else:
            answer = fake.reply(kind, scope, context, tools)
        native = isinstance(answer, list)
        reply = {"tool_calls": answer, "content": None} if native else {"content": json.dumps(answer)}
        return io.BytesIO(json.dumps({
            "model": fixture.MODEL, "choices": [{"message": {"role": "assistant", **reply},
                                               "finish_reason": "tool_calls" if native else "stop"}],
            "usage": {"prompt_tokens": 100, "completion_tokens": 10, "total_tokens": 110},
        }).encode())

    output = tmp_path / "run"
    if late_error:
        from types import SimpleNamespace
        build = fixture.factory.build_standard_full_workflow

        def with_failed_close(*args, **kwargs):
            graph = build(*args, **kwargs)

            def fail_after_report(paper):
                graph.run(paper)
                raise OSError("late archive error")

            return SimpleNamespace(run=fail_after_report)

        monkeypatch.setattr(fixture.factory, "build_standard_full_workflow", with_failed_close)
    summary = fixture.run(output, send=send, limit=20)
    if late_error:
        from scripts.verify_standard_paper_fixture import verify
        assert summary["run_status"] == "SUCCESS" and summary["adopted_cards"] == 1
        assert not summary["report_with_card"] and summary["error_type"] == "OSError"
        with pytest.raises(ValueError, match="runner or inspection"):
            verify(output)
        return
    assert summary["report_with_card"] and not summary["live"], summary
    assert summary["adopted_cards"] == 1 and summary["missing_usage"] == 0
    assert 0 < len(requests) == summary["dispatches"] <= summary["limit"] == 20
    assert summary["fixture_queries"] == {"fixture_match": 2, "fixture_no_match": 1}
    for payload in requests:
        system, task = payload["messages"][:2]
        if '"title":"RouteDraftSet"' in system["content"]:
            assert CHINESE_EXPLANATIONS not in system["content"]
            constraint = ET.fromstring(task["content"]).find(".//*[@source_id='route_language']")
            assert constraint.attrib["trust"] == "runtime"
            assert all(key in constraint.text for key in ("English", "purpose", "verify_on_read", "concepts"))
        else:
            assert CHINESE_EXPLANATIONS in system["content"]
    assert "synthetic-offline" not in (output / "dispatch.jsonl").read_text()
    from scripts.verify_standard_paper_fixture import verify

    checked = verify(output)
    assert checked["adopted_cards"] == 1 and checked["cited_features"] > 0
    assert not checked["live"]
    dispatches = output / "dispatch.jsonl"
    dispatches.write_bytes(dispatches.read_bytes() * 2)
    with pytest.raises(ValueError, match="dispatch or model"):
        verify(output)
    with pytest.raises(FileExistsError):
        fixture.run(output, send=send, limit=20)
