"""Replay all five standard roles through the production graph, with offline I/O."""

from collections import Counter
from contextlib import nullcontext
from dataclasses import replace
import io
import json
import os
from pathlib import Path
import threading
from xml.etree import ElementTree as ET

import httpx
import pymupdf
import pytest

from novelty_agent_framework.config import factory, load_application_config
from novelty_agent_framework.config.experiment import prepare_startup
from novelty_agent_framework.core.errors import WorkflowExecutionError
from novelty_agent_framework.core.trajectory import replay
from novelty_agent_framework.persistence import persist_paper_input
from novelty_agent_framework.processing.mineru_parser import MineruSettings
from novelty_agent_framework.processing.paper_processor import DefaultPaperProcessor
from novelty_agent_framework.tools.database_search import RetrievalSource, RetrievalSourceRegistry
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.database_search.providers.arxiv_materials import ArxivMaterialProvider
from novelty_agent_framework.tools.database_search.providers.arxiv_web import (
    ArxivWebSession, reset_shared_arxiv_web_gate,
)
from test_agent_legacy_replay import (
    CASE, FIXTURE, PAPER, SUMMARY_DATE, USAGE, Search, article, check_material, encoded, read, sha,
)


ROLES = ("point_extractor", "search_planner", "researcher", "reviewer", "coordinator")
LEGACY = read(FIXTURE / "replay.json")["calls"]


def source(context, origin):
    element, = context.findall(f".//*[@origin='{origin}']")
    return json.loads(element.text)


def call(name, *, ident=None, **arguments):
    # Deliberately reuse these IDs in both T-1 tasks. Only the enclosing
    # invocation and request identify which result the model actually saw.
    return [{"id": ident or name, "type": "function", "function": {"name": name, "arguments": encoded(arguments)}}]


def point(index, location):
    feature = CASE["materials"][index]["feature"]
    return {"claim": feature, "technical_features": [feature], "source_locations": [location]}


def extract(contract, scope, context, tools):
    if contract == "Generation":
        if not tools:
            return call("paper_read", segment_id=source(context, "segment_index")[0]["segment_id"])
        location = tools[0]["data"]["source_location"]
        broad = {**point(1, location), "claim": "在任意条件下更新调度队列"}
        return {"points": [point(0, location), broad]}
    location = context.find(".//*[@origin='paper_read']").get("source_id")
    version = scope["candidate_version"]
    if contract == "Correction":
        return {"candidate_version": version, "repairs": [{
            "target": "NP-2", "action": "revise", "reason": "补回触发条件", "points": [point(1, location)],
        }]}
    assert contract == "Review" and version in (1, 2)
    second = source(context, "extractor_generate")[1]
    revise = "任意条件" in second["claim"]
    assert revise == (version == 1)
    issue = {"code": "scope", "reason": "未说明新事件触发条件", "source_locations": [location]}
    return {
        "candidate_version": version,
        "point_reviews": [{"point_id": "NP-1", "status": "pass"}, {
            "point_id": "NP-2", "status": "revise" if revise else "pass", "issues": [issue] if revise else [],
        }],
        "missing_contributions": [],
        "comparisons": [{"point_ids": ["NP-1", "NP-2"], "relation": "distinct",
                         "reason": "计数与调度各自独立", "source_locations": [location]}],
    }


class SupplementalSearch(Search):
    """Only the revised queries for the second point hit a record."""

    def search(self, query, *, limit):
        original = query.replace(" trigger", "").replace(" scheduling", "")
        hits = super().search(original, limit=limit)
        return [] if "event" in query and query == original else hits


class Chat:
    """All bindings come from the wire, with no reads of hidden graph state."""

    def __init__(self):
        self.parallel = threading.Barrier(2, timeout=45)
        self.sent = []
        self.errors = []

    def __call__(self, request, **kwargs):
        try:
            assert request.full_url == "http://127.0.0.1:8000/v1/chat/completions"
            wire = json.loads(request.data)
            messages = wire["messages"]
            schema = json.loads(messages[0]["content"].split("# 结束对象\n")[1])
            contract = schema["title"]
            self.sent.append((contract, sha(request.data)))
            context = ET.fromstring(messages[1]["content"])
            scope = json.loads(context.find("scope_xml/*").text)
            tools = [json.loads(m["content"]) for m in messages if m["role"] == "tool"]
            assert len(messages) == 2 + 2 * len(tools), messages[-1]["content"][:500]
            answer = self.reply(contract, scope, context, tools)
            native = isinstance(answer, list)
            reply = {"tool_calls": answer, "content": None} if native else {"content": encoded(answer)}
            return io.BytesIO(encoded({
                "id": sha(request.data), "model": wire["model"], "usage": USAGE,
                "choices": [{"message": {"role": "assistant", **reply},
                             "finish_reason": "tool_calls" if native else "stop"}],
            }).encode())
        except Exception as exc:
            self.errors.append(exc)
            raise

    def reply(self, contract, scope, context, tools):
        if contract in {"Generation", "Correction", "Review"}:
            return extract(contract, scope, context, tools)
        if contract == "StandardSupplementDraft":
            assert scope["point_ids"] == ["NP-2"]
            return {"trigger_code": scope["trigger_code"], "decisions": [{
                "point_id": "NP-2", "action": scope["action"], "reason": "按触发条件重查",
                "research_tasks": [{"language": "en", "description": "按新事件触发调度检索"}],
            }]}
        if contract == "RouteDraftSet":
            plan = LEGACY[{"NP-1": 4, "NP-2": 5}[scope["point_id"]]]["reply"]
            if scope["attempt"] == 1:
                return plan
            term = {"research_gap": " trigger", "replan_query": " scheduling"}[scope["task_type"]]
            return {"routes": [{**r, "concepts": [[r["concepts"][0][0] + term]]} for r in plan["routes"]]}
        if contract == "ResearchClose":
            if not tools:
                if scope["attempt"] == 1:
                    self.parallel.wait()
                return call("database_search", source_id="arxiv")
            if tools[-1]["status"] == "empty":
                return {"keep": [], "withdraw": [], "scope_note": "三个检索式均无命中",
                        "open_questions": ["其他措辞能否命中"], "no_evidence_reason": "本轮无命中"}
            assert tools[-1]["status"] == "ok", tools[-1]
            data = tools[-1]["data"]
            if len(tools) == 1:
                rid = data["results"][0]["source_record_id"]
                return call("reader", candidate={"source_record_id": rid, "part": "abstract"})
            if len(tools) == 2:
                span = data["spans"][0]["span_ref"]
                selection = {"span_ref": span, "interpretation": "对照文献直接说明此机制", "confidence": .9}
                return call("submit_evidence", card={**LEGACY[9]["reply"]["card"], "quote_selections": [selection]})
            return {"keep": [data["receipt_id"]], "withdraw": [], "scope_note": "仅核对合成摘要",
                    "open_questions": [], "no_evidence_reason": None}
        if contract == "StandardCardDraft":
            evidence = source(context, "card_evidence")
            assert evidence["publication_cutoff_year"] == scope["publication_cutoff_year"]
            assert evidence["publication_years"] == [2024]
            feature, = source(context, "target")["feature_catalog"]
            return {"support_status": "usable", "material_assessment": "作者说明了该机制",
                    "material_evidence_ids": [evidence["evidence_id"]], "supplement_request": None,
                    "feature_judgments": [{
                        "work_id": evidence["work_id"], "feature_id": feature["feature_id"],
                        "relation": "supported", "basis_type": "direct_statement", "source_context": "author_method",
                        "reason": "摘要直接说明该方法", "evidence_refs": [evidence["evidence_id"]],
                    }]}
        if contract == "StandardPointDraft":
            rows = sorted((json.loads(e.text) for e in context.findall("materials_xml/*")),
                          key=lambda row: row["card_id"])
            if len(rows) > 1:
                # Both supplements may surface the same Work. Compare the actual
                # retained passages before discarding one as duplicate support.
                if len(tools) < len(rows):
                    row = rows[len(tools)]
                    feature, = row["review"]["feature_comparisons"]
                    return call("reviewer_recheck", ident=f"recheck-{len(tools)}", card_id=row["card_id"],
                                work_id=feature["work_id"], feature_id=feature["feature_id"],
                                evidence_ids=feature["evidence_refs"], question="核对是否同一文献同一引文")
                assert all(t["status"] == "ok" for t in tools)
                assert len({r["review"]["feature_comparisons"][0]["work_id"] for r in rows}) == 1
                assert len({ET.fromstring(t["data"]["quotes"][0]["quote"]).text for t in tools}) == 1
            earlier = scope["publication_cutoff_year"] == 2025
            relation = "earlier_year" if earlier else "unverified"
            assert all(h["time_relation"] == relation for row in rows for h in row["selected_evidence"])
            assert all(t["data"]["quotes"][0]["time_relation"] == relation for t in tools)
            narrative = LEGACY[21]["reply"] if earlier else {
                "status": "insufficient_evidence", "verdict_reason": "技术机制有据，目标年份未知，发表先后待核。"}
            return {"adopt": [rows[0]["card_id"]], "narrative": narrative,
                    "discard": [{"card_id": r["card_id"], "reason": "同一文献同一引文重复"} for r in rows[1:]]}
        assert contract == "ReportNarrativeDraft", contract
        cards = json.loads(context.find(".//*[@source_id='adopted_cards']").text)
        conclusions = []
        for pid in scope:
            ids = [c["card_id"] for c in cards if c["novelty_point_id"] == pid]
            conclusions.append({
                "novelty_point_id": pid, "supporting_card_ids": ids, "counter_card_ids": [],
                "summary": "对照摘要描述了这一机制。发表先后见报告记录的年份限制。" if ids else "已查材料不足以判断。",
            })
        return {"conclusions": conclusions, "limitations": ["比较限于合成摘要。"]}


def synthetic_pdf(path):
    with pymupdf.open() as doc:
        page = doc.new_page()
        page.insert_text((60, 72), PAPER.title, fontname="china-s", fontsize=18)
        page.insert_text((60, 112), "摘要", fontname="china-s", fontsize=14)
        page.insert_text((60, 140), PAPER.abstract, fontname="china-s", fontsize=12)
        page.insert_text((60, 182), PAPER.full_text, fontname="china-s", fontsize=12)
        # Give the normal 200-character quality gate a full page of selectable text.
        assert page.insert_textbox((60, 220, 510, 560), (
            "This synthetic paper is used for offline workflow tests. It describes two independent "
            "contributions. The example contains no empirical measurements or published results. "
            "Only the claims above are part of the evaluation. The supporting records are fictional."
        )) >= 0
        doc.save(path, no_new_id=True)
    return path


def process_pdf(path, settings, output):
    processor = DefaultPaperProcessor(
        parser=settings["parser"], min_chars_per_page=settings["quality_min_chars_per_page"],
        mineru_settings=MineruSettings(
            python_path=settings["mineru_python"], worker_path=settings["mineru_worker"],
            work_root=output / "mineru", timeout_seconds=180,
        ),
    )
    document = processor.process(path, paper_id=PAPER.paper_id)
    assert document.source == settings["parser"], document.parse_warnings
    assert PAPER.title in document.title and len(document.pages) == 1
    paper = processor.to_paper_input(document)
    persist_paper_input(document, paper, output_root=output)
    return paper


def run(tmp_path, monkeypatch, request, *, scenario="normal", parser=None):
    from backend.env import ContextTokenMeasurement

    # The intercepted Chat service below reports synthetic input usage. Its
    # matching counter isolates the graph fixture from deployment estimates.
    build_registry = factory.build_model_registry

    def count(body):
        size = USAGE["prompt_tokens"]
        if scenario == "split_report" and "ReportNarrativeDraft" in body["messages"][0]["content"]:
            context = ET.fromstring(body["messages"][1]["content"])
            if len(json.loads(context.find("scope_xml/*").text)) > 1:
                size = 1_000_000
        return ContextTokenMeasurement(size, "synthetic_workflow_fixture")

    def fixture_registry(*args, **kwargs):
        models = build_registry(*args, **kwargs)
        for alias in models.aliases:
            models.client_for(alias)._token_counter = count
        return models

    monkeypatch.setattr(factory, "build_model_registry", fixture_registry)
    block = scenario == "budget"
    zero_hit = scenario in {"no_card", "supplement"}
    reset_shared_arxiv_web_gate()
    request.addfinalizer(reset_shared_arxiv_web_gate)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "synthetic-offline")
    output = tmp_path / "outputs"
    chat = Chat()
    monkeypatch.setattr("backend.env.model_client.urllib.request.urlopen", chat)
    pdf = synthetic_pdf(tmp_path / "target.pdf") if parser else None
    processing = {"parser": parser, "ocr_fallback_enabled": False, "llm_model": None,
                  "mineru_python": os.environ.get("NOVELTY_TEST_MINERU_PYTHON"),
                  "mineru_worker": str(FIXTURE.parents[2] / "scripts/mineru_worker.py")}
    profile = Path(__file__).resolve().parents[1] / "config/profiles/local-dev-4b.json"
    config = load_application_config(environ={}, profile_path=profile, overrides={
        **{role: {"execution_mode": "standard"} for role in ROLES},
        **({"coordinator": {"execution_mode": "standard", "standard": {"compression": {"enabled": True}}}}
           if scenario == "split_report" else {}),
        "project": {
            **({"processing": processing} if pdf else {}),
            "workflow": {"max_concurrency": 2, "max_rounds": 2 if scenario == "supplement" else 1,
                         "metadata_verification_enabled": False},
            "runtime_debug": {"enabled": True, "trajectory": "approved", "archive_root": str(tmp_path / "archive"),
                              **({"max_model_calls": 1} if block else {})},
        },
    })
    controls = {"summary_input_date": SUMMARY_DATE, "synthetic_usage": USAGE, "scenario": scenario}
    target = PAPER
    inputs = (FIXTURE / "input.json").read_bytes()
    if scenario == "supplement":
        # Isolate the zero-hit supplement from a second, unrelated date gap.
        # Only this synthetic variant supplies a target year. Freeze its exact input.
        controls["synthetic_target_year"] = 2025
        target = PAPER.model_copy(update={"metadata": {**PAPER.metadata, "publication_year": "2025"}})
        inputs = encoded({**CASE, "paper": target.model_dump(mode="json")}).encode()
    startup = prepare_startup(
        config, output_root=output, entrypoint="full_workflow" if pdf else "paper_input", input_path=pdf,
        input_contents={
            "test_standard_workflow.py": Path(__file__).read_bytes(),
            "test_agent_legacy_replay.py": Path(__file__).with_name("test_agent_legacy_replay.py").read_bytes(),
            "fixture-controls.json": encoded(controls).encode(),
            "input.json": inputs,
            "replay.json": (FIXTURE / "replay.json").read_bytes(),
        },
        runtime_controls=None if pdf else controls,
    )
    with httpx.Client(transport=httpx.MockTransport(article)) as transport:
        session = ArxivWebSession(client=transport, min_interval=0, max_retries=0)
        registry = RetrievalSourceRegistry()
        registry.register("arxiv", lambda unused: RetrievalSource(
            source_id="arxiv", query_adapter=ArxivQueryAdapter(),
            search_tool=SupplementalSearch() if zero_hit else Search(),
            material_provider_factory=lambda materials: ArxivMaterialProvider(materials, session=session),
        ))
        workflow = factory.build_standard_full_workflow(
            config, output_root=output, source_registry=registry, pdf_input=pdf,
        )
        paper = process_pdf(pdf, config.project.processing, output) if pdf else target
        if pdf:
            assert sha(pdf.read_bytes()) == startup["input"]["sha256"]
        reviewer = workflow.services.reviewer
        reviewer.config = replace(reviewer.config, summary_input_date=SUMMARY_DATE)
        try:
            expected = (pytest.raises(WorkflowExecutionError, match=r"model\.budget\.calls_exhausted")
                        if block else nullcontext())
            with expected:
                workflow.run(paper)
        finally:
            if chat.errors:
                raise chat.errors[0]
    workspace = output / PAPER.paper_id
    runtime = workspace / "runtime" / workflow.last_runtime_run_id
    events = list(replay(runtime, run_id=runtime.name, paper_id=PAPER.paper_id))
    requests = {e["request_id"]: e for e in events if e["kind"] == "model.request"}
    dispatched = [e for e in events if e["kind"] == "model.transport_invoked"]
    assert len(requests) == len(dispatched) == len(chat.sent)
    assert Counter(e["payload"]["request_body_sha256"] for e in dispatched) == Counter(d for _, d in chat.sent)
    for event in dispatched:
        assert requests[event["request_id"]]["payload_sha256"] == event["payload"]["request_body_sha256"]
    assert events[-1]["kind"] == "run.finished"
    assert events[-1]["metrics"]["model_reservations"] == len(chat.sent)
    if not block:
        assert read(workspace / "integrity/gate-a.json")["validation_passed"]
        assert read(workspace / "integrity/gate-b.json")["validation_passed"]
        assert events[-1]["status"] == "SUCCESS" and events[-1]["metrics"]["unresolved"] == 0
    return workspace, events, Counter(kind for kind, _ in chat.sent)


def test_oversized_standard_report_preserves_all_points_and_seals(tmp_path, monkeypatch, request):
    from novelty_agent_framework.report_inputs import load_verified_report_inputs

    workspace, events, calls = run(tmp_path, monkeypatch, request, scenario="split_report")
    assert calls["ReportNarrativeDraft"] == 2
    split, = [e for e in events if e["kind"] == "report.partition"]
    merged, = [e for e in events if e["kind"] == "report.partition_merged"]
    parts = [e for e in events if e["kind"] == "report.point_drafted"]
    assert split["payload"]["point_ids"] == [e["point_id"] for e in parts] == ["NP-1", "NP-2"]
    assert {e["payload"]["batch"] for e in [*parts, merged]} == {split["payload"]["batch"]}
    assert len({e["invocation_id"] for e in parts}) == 2
    report = read(workspace / "report.json")
    assert len(report["sources"]["cards"]) == 2
    assert [c["novelty_point_id"] for c in report["conclusions"]] == ["NP-1", "NP-2"]
    for point in report["conclusions"]:
        card, = [c for c in report["sources"]["cards"] if c["novelty_point_id"] == point["novelty_point_id"]]
        assert point["supporting_card_ids"] == [card["card_id"]]
        assert point["verdict"] is None and point["review_status"] == "insufficient_evidence"
    index, sealed = load_verified_report_inputs(workspace)
    archive, = (tmp_path / "archive").glob(f"*/{index['run_id']}/workspace/{workspace.name}")
    assert load_verified_report_inputs(archive) == (index, sealed)


@pytest.mark.parametrize("boundary,expected", [
    ("count", 0), ("correction", 1), ("split", 1), ("reply", 1),
])
def test_report_stops_if_adopted_material_changes(tmp_path, monkeypatch, request, boundary, expected):
    from backend.env import OpenAICompatibleChatClient

    workspace = tmp_path / "outputs" / PAPER.paper_id
    manifest = workspace / "references/list.json"
    counts, sent, revoked = [], [], []
    measure, transport = OpenAICompatibleChatClient._measure, Chat.__call__

    def revoke():
        if not revoked:
            data = read(manifest)
            # All quoted text and its locations survive a version change.
            for artifact in data["artifacts"]:
                artifact["version_label"] = "changed-after-review"
            manifest.write_text(encoded(data), encoding="utf-8")
            revoked.append(True)

    def counted(self, payload, *args, **kwargs):
        result = measure(self, payload, *args, **kwargs)
        if "ReportNarrativeDraft" in payload["messages"][0]["content"]:
            counts.append(len(payload["messages"]))
            if boundary == "count" or (boundary == "correction" and counts[-1] > 2):
                revoke()
        return result

    def respond(self, req, **kwargs):
        if "ReportNarrativeDraft" not in json.loads(req.data)["messages"][0]["content"]:
            return transport(self, req, **kwargs)
        sent.append(True)
        assert len(sent) <= expected
        response = transport(self, req, **kwargs)
        if boundary == "correction":
            data = json.loads(response.read())
            data["choices"][0]["message"]["content"] = "{}"
            return io.BytesIO(encoded(data).encode())
        if boundary in {"reply", "split"}:
            revoke()
        return response

    monkeypatch.setattr(OpenAICompatibleChatClient, "_measure", counted)
    monkeypatch.setattr(Chat, "__call__", respond)
    with pytest.raises(WorkflowExecutionError, match=r"report\.material_verification_failed"):
        run(tmp_path, monkeypatch, request, scenario="split_report" if boundary == "split" else "normal")
    assert counts and revoked and len(sent) == expected
    assert not (workspace / "report.json").exists()
    assert not list((workspace / "report").glob("*.md"))
    diagnostic, = (workspace / "recovery").glob("*/report-materials.json")
    detail = read(diagnostic)
    assert set(detail) == {"schema_version", "status", "stage", "reason", "point_index"}
    assert detail["status"] == "blocked" and detail["point_index"] in (0, 1)


def test_report_replays_original_grants_even_before_first_count(tmp_path, monkeypatch, request):
    from novelty_agent_framework.workflows import report_materials as materials

    original = materials.report_material_check
    captured = []

    def capture(state, store, **kwargs):
        captured.append((state, store, kwargs))
        return original(state, store, **kwargs)

    monkeypatch.setattr(materials, "report_material_check", capture)
    workspace, _, _ = run(tmp_path, monkeypatch, request)
    (state, store, options), = captured
    assert options["standard"]
    check = original(state, store, **options)
    check()
    result = next(r for r in state["task_research_results"] if r.evidence_cards)
    close, = [a for a in result.card_generation_audit if a.get("kind") == "research_close"]
    item = result.evidence[0]
    audit, = [a for a in result.card_generation_audit if a.get("receipt_id") == item.provenance["receipt_id"]]
    with monkeypatch.context() as patch:
        patch.setitem(audit["options"], item.provenance["span_ref"], {})
        with pytest.raises(materials.ReportMaterialStop, match="receipts"):
            original(state, store, **options)()
    with monkeypatch.context() as patch:
        # A real task read alone cannot authorize a different, unselected interval.
        binding = audit["options"][item.provenance["span_ref"]]
        for source in (binding, item.provenance):
            patch.setitem(source, "char_start", item.locator.char_start + 1)
        with pytest.raises(materials.ReportMaterialStop, match="receipts"):
            original(state, store, **options)()
    with monkeypatch.context() as patch:
        patch.setitem(close, "close_verified", False)
        check()  # Partial research can still retain individually verified receipts.
        patch.setitem(close, "retained_receipts", [])
        with pytest.raises(materials.ReportMaterialStop, match="receipts"):
            check()
    with monkeypatch.context() as patch:
        patch.setattr(result, "read_results", [])
        with pytest.raises(materials.ReportMaterialStop, match="receipts"):
            check()
    with monkeypatch.context() as patch:
        rid = result.evidence[0].provenance["read_id"]
        duplicate = next(r for r in result.read_results if r.read_id == rid).model_copy(deep=True)
        patch.setattr(result, "read_results", [*result.read_results, duplicate])
        check()
        duplicate.text = "different observation"
        with pytest.raises(materials.ReportMaterialStop, match="receipts"):
            check()
    manifest = workspace / "references/list.json"
    saved = manifest.read_bytes()
    for change in ("summary", "identity", "version", "target"):
        data = json.loads(saved)
        if change == "identity":
            for record in data["source_records"]:
                record["external_id"] = "different-id"
        elif change == "target":
            for work in data["works"]:
                work["title"] = state["paper"].title
        else:
            for artifact in data["artifacts"]:
                if change == "summary":
                    artifact["provenance"]["content_origin"] = "llm_summary"
                else:
                    artifact["version_label"] = "new-edition"
        try:
            manifest.write_text(encoded(data), encoding="utf-8")
            with pytest.raises(materials.ReportMaterialStop, match="receipts"):
                original(state, store, **options)()
        finally:
            manifest.write_bytes(saved)
    check()


def check_extraction(workspace, events):
    trace = read(workspace / "point_extraction_trace.json")
    calls = {c["invocation_id"]: c for c in trace["calls"]}
    assert len(calls) == len(trace["calls"]) == 4
    rendered = [e for e in events if e["kind"] == "prompt.rendered" and e["actor"].startswith("standard/extractor_")]
    assert {(e["invocation_id"], e["actor"]) for e in rendered} == {
        (ident, "standard/" + call["role"]) for ident, call in calls.items()
    }
    requests = [e for e in events if e["kind"] == "model.request" and e.get("stage_name") == "extract_points"]
    assert Counter(e["invocation_id"] for e in requests) == {k: c["turns"] for k, c in calls.items()}
    assert trace["semantic_review_passed"] and trace["reading"]["unread_segments"] == []
    assert [(r["candidate_version"], r["point_reviews"][1]["status"]) for r in trace["reviews"]] == [
        (1, "revise"), (2, "pass"),
    ]
    correction, = trace["corrections"]
    assert correction["patch"]["repairs"][0]["target"] == "NP-2"
    assert [p["claim"] for p in trace["approved_points"]] == [m["feature"] for m in CASE["materials"]]
    observed, = trace["reading"]["reads"]
    ref = trace["reading"]["reference"]
    index = workspace / ref["index_path"]
    assert sha(index.read_bytes()) == ref["sha256"]
    artifact, = read(index)["artifacts"]
    paper_path = index.parent / artifact["relative_path"]
    assert sha(paper_path.read_bytes()) == artifact["sha256"]
    body = read(paper_path)["full_text"]
    assert observed["text"] == body
    location = f"paper:{ref['run_id']}:{ref['sha256']}:full_text[0:{len(body)}]"
    assert all(p["source_locations"] == [location] and p["claim"] in body for p in trace["approved_points"])


def check_citations(workspace, events):
    report = read(workspace / "report.json")
    manifest = read(workspace / "references/list.json")
    originals = {s["source_record_id"]: s for s in manifest["source_records"]}
    artifacts = {a["artifact_id"]: a for a in manifest["artifacts"]}
    reviews = {r["card_id"]: r for r in report["sources"]["card_reviews"]}
    by_id = {e["event_id"]: e for e in events}
    parsed = {e["request_id"]: e for e in events if e["kind"] == "model.response_parsed"}
    seen = set()
    assert len(report["conclusions"]) == 2
    for index, material in enumerate(CASE["materials"], 1):
        pid = f"NP-{index}"
        task = read(workspace / f"research-runs/{pid}/T-1/attempt-1.json")
        assert task["status"] == "completed"
        card, = task["evidence_cards"]
        evidence, = task["evidence"]
        observed, = task["read_results"]
        audit, close = task["card_generation_audit"]
        conclusion, = [c for c in report["conclusions"] if c["novelty_point_id"] == pid]
        assert conclusion["supporting_card_ids"] == audit["card_ids"] == [card["card_id"]]
        assert card in report["sources"]["cards"]
        review = reviews[card["card_id"]]
        assert review["status"] == "completed" and review["novelty_point_id"] == pid
        assert conclusion["feature_comparisons"] == review["review"]["feature_comparisons"]
        timing = conclusion["summary_harness_state"]["publication_timing"][evidence["evidence_id"]]
        assert timing["publication_years"] == evidence["provenance"]["publication_years"]
        assert timing["time_relation"] == "unverified" and conclusion["verdict"] is None
        assert any("发表先后待核" in text and pid in text for text in report["limitations"])
        judgment, = conclusion["feature_comparisons"]
        assert judgment["evidence_refs"] == card["evidence_ids"] == [evidence["evidence_id"]]
        assert judgment["work_id"] == evidence["work_id"] == observed["work_id"]
        assert close["retained_receipts"] == close["draft"]["keep"] == [audit["receipt_id"]]
        assert audit["selected_options"] == [evidence["provenance"]["span_ref"]]
        ledger = {e["kind"]: e["payload"] for e in events if e["kind"].startswith("evidence.")
                  and e["payload"].get("invocation_id") == close["invocation_id"]}
        assert ledger["evidence.read"]["span_refs"] == audit["selected_options"]
        assert ledger["evidence.read"]["read_id"] == observed["read_id"]
        assert ledger["evidence.submit"]["receipt"]["card_id"] == card["card_id"]
        assert ledger["evidence.submit"]["receipt"]["receipt_id"] == audit["receipt_id"]
        assert ledger["evidence.close"]["keep"] == close["retained_receipts"]
        source_id = check_material(card, evidence, observed, audit, material, artifacts, originals)
        routes = task["search_executions"]
        assert len(routes) == 3 and all(r["status"] == "succeeded" and
                                       r["results"][0]["source_record_id"] == source_id for r in routes)

        # Walk backwards through a native call with the same wire ID in both tasks.
        finished, = [e for e in events if e["kind"] == "tool.finished" and e["actor"] == "reader"
                     and e["point_id"] == pid]
        request = by_id[finished["parents"][0]]
        response = by_id[request["parents"][0]]
        wire = parsed[request["request_id"]]
        assert request["kind"] == "tool.request" and response["kind"] == "model.response"
        assert request["request_id"] == response["request_id"]
        for event in (wire, response, request, finished):
            assert (event["point_id"], event["task_id"], event["attempt"]) == (pid, "T-1", 1)
            assert event["invocation_id"] == close["invocation_id"]
        seen.add(close["invocation_id"])
        proposal, = wire["payload"]["message"]["tool_calls"]
        assert proposal["id"] == request["call_id"] == finished["call_id"] == "reader"
        assert proposal["function"]["arguments"] == request["payload"]["arguments"]["raw"]
        assert request["payload"]["resolved"]["candidate"]["source_record_id"] == source_id
        assert finished["payload"]["raw_result"]["payload"]["read_results"] == [observed]
    assert len(seen) == 2


def test_parallel_report(tmp_path, monkeypatch, request):
    workspace, events, counts = run(tmp_path, monkeypatch, request)
    assert counts == {
        "Generation": 2, "Review": 2, "Correction": 1, "RouteDraftSet": 2, "ResearchClose": 8,
        "StandardCardDraft": 2, "StandardPointDraft": 2, "ReportNarrativeDraft": 1,
    }
    check_extraction(workspace, events)
    check_citations(workspace, events)


def test_budget_stops_before_second_transport(tmp_path, monkeypatch, request):
    workspace, events, counts = run(tmp_path, monkeypatch, request, scenario="budget")
    assert counts == {"Generation": 1}
    assert events[-1]["status"] == "FAILED"
    denied, = [e for e in events if e["kind"] == "model.denied"]
    assert denied["code"] == "model_call_budget_exhausted"
    assert not read(workspace / "point_extraction_trace.json")["approved_points"]
    assert not (workspace / "report.json").exists()


def test_no_card_at_round_limit_keeps_insufficient_evidence(tmp_path, monkeypatch, request):
    workspace, _, counts = run(tmp_path, monkeypatch, request, scenario="no_card")
    assert counts["StandardCardDraft"] == counts["StandardPointDraft"] == 1
    assert not counts["StandardSupplementDraft"]
    report = read(workspace / "report.json")
    missing, = [c for c in report["conclusions"] if c["novelty_point_id"] == "NP-2"]
    assert missing["review_status"] == "insufficient_evidence" and missing["verdict"] is None
    assert not missing["supporting_card_ids"] and not missing["feature_comparisons"]


def test_zero_hit_closes_without_card_then_replans_only_that_point(tmp_path, monkeypatch, request):
    workspace, events, counts = run(tmp_path, monkeypatch, request, scenario="supplement")
    assert counts["StandardSupplementDraft"] == 2 and counts["RouteDraftSet"] == 4
    first = read(workspace / "research-runs/NP-2/T-1/attempt-1.json")
    assert first["evidence_cards"] == [] and first["evidence"] == []
    assert len(first["search_executions"]) == 3
    assert all(e["status"] == "succeeded" and not e["results"] for e in first["search_executions"])
    close, = first["card_generation_audit"]
    assert close["draft"]["no_evidence_reason"] == "本轮无命中"
    report = read(workspace / "report.json")
    planned = [d for d in report["recovery_decisions"] if d["coordinator_status"] == "planned"]
    assert {(d["point_id"], d["action"]) for d in planned} == {
        ("NP-2", "research_gap"), ("NP-2", "replan_query"),
    }
    rechecks = [e for e in events if e["kind"] == "tool.finished" and e["actor"] == "reviewer_recheck"]
    assert len(rechecks) == 2 and all(e["status"] == "SUCCESS" for e in rechecks)
    tasks = [read(workspace / f"research-runs/NP-2/{tid}/attempt-2.json")
             for d in planned for tid in d["planned_task_ids"]]
    cards = {t["evidence_cards"][0]["card_id"]: t["evidence_cards"][0] for t in tasks}
    assert len(cards) == 2
    conclusion, = [c for c in report["conclusions"] if c["novelty_point_id"] == "NP-2"]
    retained, = conclusion["supporting_card_ids"]
    comparison, = conclusion["feature_comparisons"]
    assert conclusion["verdict"] == "not_novel"
    assert all(row["time_relation"] == "earlier_year" and row["publication_cutoff_year"] == 2025
               for row in conclusion["summary_harness_state"]["publication_timing"].values())
    assert comparison["evidence_refs"] == cards[retained]["evidence_ids"]
    discarded, = set(cards) - {retained}
    assert conclusion["report_disposition"]["discarded_card_ids"] == [discarded]
    assert conclusion["highly_relevant_works"][0]["card_ids"] == [retained]
    assert {e["code"] for e in report["execution_failures"]} == {"evidence.missing", "coverage.no_match"}


@pytest.mark.parametrize("parser", ["text_layer"] + (["mineru"] if os.getenv("NOVELTY_TEST_MINERU_PYTHON") else []))
def test_pdf_to_report(tmp_path, monkeypatch, request, parser):
    # MinerU is opt-in because its worker and cached weights live outside the main environment.
    monkeypatch.setenv("HF_HUB_OFFLINE", "1")
    workspace, events, _ = run(tmp_path, monkeypatch, request, parser=parser)
    check_extraction(workspace, events)
    check_citations(workspace, events)
