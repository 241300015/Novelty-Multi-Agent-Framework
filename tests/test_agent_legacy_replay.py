"""Replay the legacy PaperInput graph with only HTTP/provider I/O substituted."""

from __future__ import annotations

from dataclasses import replace
import hashlib
import io
import json
from pathlib import Path
import re

import httpx
import pytest

from novelty_agent_framework.config import factory, load_application_config
from novelty_agent_framework.config.experiment import prepare_startup
from novelty_agent_framework.core.paper_reading import latest_reading_reference
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import PaperInput
from novelty_agent_framework.tools.database_search import RetrievalSource, RetrievalSourceRegistry
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.database_search.providers.arxiv_materials import ArxivMaterialProvider
from novelty_agent_framework.tools.database_search.providers.arxiv_web import ArxivWebSession, reset_shared_arxiv_web_gate


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


FIXTURE = Path(__file__).resolve().parent / "fixtures/agent_legacy"
CASE = read(FIXTURE / "input.json")
PAPER = PaperInput.model_validate(CASE["paper"])
SUMMARY_DATE = "2026-12-04"
USAGE = {"prompt_tokens": 10, "completion_tokens": 2, "total_tokens": 12}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encoded(value):
    return json.dumps(value, ensure_ascii=False)


# Only replace invocation-specific portions. Keep kind, version and choice
# number, including repeated references across messages and the final report.
VOLATILE = re.compile(
    r"(?<=\bx)[0-9a-f]{8}(?=:)"
    r"|(?<=\b[abcejw])[0-9a-f]{8}(?=_\d)"
    r"|(?<=\br[sv]_)[0-9a-f]{32}(?=_\d)"
    r"|(?<=\bspan_)[0-9a-f]{24}\b"
)


class Bindings:
    """Give each distinct runtime handle one stable name, reversible for replies."""

    def __init__(self, workspace):
        self.source = latest_reading_reference(workspace)
        index = workspace / self.source.index_path
        assert sha(index.read_bytes()) == self.source.sha256
        manifest = read(index)
        assert manifest["run_id"] == self.source.run_id
        artifact, = manifest["artifacts"]
        paper = index.parent / artifact["relative_path"]
        assert sha(paper.read_bytes()) == artifact["sha256"]
        assert PaperInput.model_validate(read(paper)) == PAPER
        self.names = {
            self.source.run_id: "<input-run>",
            self.source.sha256: "<verified-index-hash>",
        }

    def normalize(self, text):
        # Paths are strings inside the user message's serialized JSON.
        for path, name in ((self.source.workspace, "<workspace>"),
                           (self.source.index_path, "<snapshot>")):
            text = text.replace(encoded(encoded(path)[1:-1])[1:-1], name)
        for value in (self.source.run_id, self.source.sha256):
            text = text.replace(value, self.names[value])

        def remember(match):
            return self.names.setdefault(match[0], f"<handle-{len(self.names)}>")

        return VOLATILE.sub(remember, text)

    def reply(self, template):
        text = encoded(template)
        for value, name in self.names.items():
            text = text.replace(name, value)
        assert "<handle-" not in text
        return text


class Search:
    source_id = "arxiv"

    def search(self, query, *, limit):
        # Unknown requests are fixture errors, never a simulated zero-hit.
        material, = [m for m in CASE["materials"] if query in (
            f'all:"{m["term"]} mechanism"', f'all:"{m["term"]} method"', f'all:"{m["term"]} effect"',
        )]
        ident = material["id"]
        return [SearchHit(
            document_id=ident, external_id=ident + "v1", source_id=self.source_id,
            title=material["title"], abstract=material["abstract"], year=2024,
            url=f"https://example.test/{ident}", authors=("Synthetic Author",),
        )][:limit]


def article(request):
    assert request.url.host == "arxiv.org"
    material, = [m for m in CASE["materials"] if request.url.path == f"/html/{m['id']}v1"]
    return httpx.Response(
        200, text=f'<article class="ltx_document"><p>{material["abstract"]}</p></article>',
        headers={"content-type": "text/html; charset=utf-8"},
    )


class Chat:
    def __init__(self, workspace):
        self.workspace = workspace
        self.bindings = None
        self.sent = []
        self.expected = read(FIXTURE / "replay.json")

    def __call__(self, request, **kwargs):
        assert request.full_url == "http://127.0.0.1:8000/v1/chat/completions"
        if self.bindings is None:
            self.bindings = Bindings(self.workspace)
        row = self.expected["calls"][len(self.sent)]
        self.sent.append(request.data)
        normalized = self.bindings.normalize(request.data.decode())
        (self.workspace.parent / f"wire-{len(self.sent):02}.json").write_bytes(request.data)
        if sha(normalized.encode()) != row["request_sha256"]:
            pytest.fail(f"legacy request {len(self.sent)} ({row['role']}) changed, inspect {self.workspace.parent}")
        reply = {"role": "assistant", "content": self.bindings.reply(row["reply"])}
        return io.BytesIO(encoded({
            "id": f"fixture-{len(self.sent)}", "model": json.loads(request.data)["model"],
            "choices": [{"message": reply, "finish_reason": "stop"}], "usage": USAGE,
        }).encode())


def check_correction(workspace):
    trace = read(workspace / "point_extraction_trace.json")
    failed, fixed = trace["calls"][:2]
    assert failed["validation_status"] == "failed" and fixed["validation_status"] == "passed"
    assert json.loads(failed["output"])["option_ids"] == ["not_issued"]
    correction, = trace["corrections"]
    assert correction["failure"]["code"] == "tool.arguments.schema_invalid"
    assert correction["status"] == "verified"
    assert trace["budgets"]["used"]["read"] == 2
    assert trace["budgets"]["reader_attempts"] == 1


def check_material(card, evidence, observed, audit, material, artifacts, originals):
    option = evidence["provenance"]["quotation_option_id"]
    assert audit["selected_options"] == [option]
    selected = audit["options"][option]
    assert selected["read_id"] == observed["read_id"] == evidence["provenance"]["read_id"]
    assert selected["artifact_id"] == observed["artifact_id"] == evidence["artifact_id"]
    assert observed["namespace"] == evidence["provenance"]["artifact_namespace"] == "research_reference"
    artifact = artifacts[observed["artifact_id"]]
    assert artifact["source_field"] == "abstract" and artifact["work_id"] == observed["work_id"]
    source_id = artifact["source_record_id"]
    assert source_id == selected["source_record_id"] == evidence["provenance"]["source_record_id"]
    original = originals[source_id]["abstract"]
    assert original == material["abstract"]
    assert sha(original.encode()) == artifact["sha256"] == observed["sha256"] == selected["sha256"]
    for key, offset in (("char_start", 0), ("char_end", len(original))):
        assert selected[key] == observed[key] == evidence["locator"][key] == offset
    assert card["sources"][0]["quote"] == evidence["quote"] == observed["text"] == original
    return source_id


def check_citations(workspace, run_id):
    report = read(workspace / "report.json")
    assert read(workspace / "integrity/gate-a.json")["validation_passed"]
    assert read(workspace / "integrity/gate-b.json")["validation_passed"]
    manifest = read(workspace / "references/list.json")
    artifacts = {a["artifact_id"]: a for a in manifest["artifacts"]}
    originals = {s["source_record_id"]: s for s in manifest["source_records"]}
    reviews = {r["card_id"]: r for r in report["sources"]["card_reviews"]}
    assert len(report["conclusions"]) == 2
    reads = {}
    for index, material in enumerate(CASE["materials"], 1):
        point = f"NP-{index}"
        task = read(workspace / f"research-runs/{point}/T-1/attempt-1.json")
        assert (task["novelty_point_id"], task["task_id"], task["status"]) == (point, "T-1", "completed")
        card, = task["evidence_cards"]
        evidence, = task["evidence"]
        observed, = task["read_results"]
        reads[point, task["task_id"], 1] = observed
        audit, = task["card_generation_audit"]
        conclusion = report["conclusions"][index - 1]
        assert conclusion["novelty_point_id"] == evidence["novelty_point_id"] == point
        assert conclusion["supporting_card_ids"] == audit["card_ids"] == [card["card_id"]]
        assert card in report["sources"]["cards"]
        review = reviews[card["card_id"]]
        assert review["status"] == "completed" and review["novelty_point_id"] == point
        assert conclusion["feature_comparisons"] == review["review"]["feature_comparisons"]
        comparison, = conclusion["feature_comparisons"]
        assert comparison["evidence_refs"] == card["evidence_ids"] == [evidence["evidence_id"]]
        assert comparison["work_id"] == evidence["work_id"] == observed["work_id"]

        source_id = check_material(card, evidence, observed, audit, material, artifacts, originals)
        routes = task["search_executions"]
        assert {s["parameters"]["strategy_id"] for s in routes} == {"S1", "S2", "S3"}
        assert all(s["run_id"] == run_id and s["status"] == "succeeded"
                   and s["results"][0]["source_record_id"] == source_id for s in routes)
    return reads


def check_debug(runtime, chat):
    calls = sorted((runtime / "llm_calls").glob("*.json"))
    assert len(calls) == len(chat.sent)
    for path, body in zip(calls, chat.sent, strict=True):
        record = read(path)
        assert record["request_payload"] == json.loads(body)
        assert record["chat_transport_invoked"] and record["provider_usage"] == USAGE
        assert record["billing"]["status"] == "UNPRICED" and record["billing"]["amount"] is None


def check_reader_events(events, debug, reads):
    # Both Readers receive the same menu call ID. Their point and invocation
    # distinguish the artifacts, even when only the metadata index is retained.
    by_id = {e["event_id"]: e for e in events}
    finished = [e for e in events if e["kind"] == "tool.finished" and e["actor"] == "reader"]
    assert len(finished) == len(reads) == 2
    assert len({e["call_id"] for e in finished}) == 1
    assert len({e["invocation_id"] for e in finished}) == 2
    seen = set()
    for event in finished:
        parent_id, = event["parents"]
        parent = by_id[parent_id]
        assert parent["kind"] == "tool.request" and parent["operation_id"] == event["operation_id"]
        scope = event["point_id"], event["task_id"], event["attempt"]
        assert scope == (parent["point_id"], parent["task_id"], parent["attempt"])
        proposal_id, = parent["parents"]
        proposal = by_id[proposal_id]
        assert proposal["kind"] == "model.response"
        assert proposal["request_id"] == parent["request_id"]
        assert proposal["invocation_id"] == parent["invocation_id"] == event["invocation_id"]
        seen.add(scope)
        if debug:
            assert json.loads(proposal["payload"]["content"]) == parent["payload"]["arguments"]
            assert event["payload"]["raw_result"]["payload"]["read_result"] == reads[scope]
    assert seen == reads.keys()


def check_replay(runtime, chat, debug, reads):
    from novelty_agent_framework.core.trajectory import replay

    events = list(replay(runtime, run_id=runtime.name, paper_id=PAPER.paper_id))
    requests = [e for e in events if e["kind"] == "model.request"]
    dispatched = [e for e in events if e["kind"] == "model.transport_invoked"]
    responses = [e for e in events if e["kind"] == "model.response"]
    assert len({e["request_id"] for e in requests}) == len(chat.sent)
    assert [r["metrics"]["reserved"] for r in requests] == list(range(1, 26))
    assert sum(e["metrics"]["input_tokens"] for e in responses) == 250
    assert sum(e["metrics"]["output_tokens"] for e in responses) == 50
    assert all(e["metrics"]["cost"] is None for e in responses)
    for request, dispatch, response, body in zip(requests, dispatched, responses, chat.sent, strict=True):
        assert request["request_id"] == dispatch["request_id"] == response["request_id"]
        assert request["payload_sha256"] == sha(body)
        if debug:
            assert encoded(request["payload"]).encode() == body
            assert dispatch["payload"]["request_body_sha256"] == sha(body)
            row = chat.expected["calls"][request["metrics"]["reserved"] - 1]
            assert response["payload"]["content"] == chat.bindings.reply(row["reply"])
        else:
            assert request["payload"] is None and request["gap_reason"] == "retention_disabled"
    failed, corrected = [e for e in events if e["kind"] == "extractor.verify" and e["actor"] == "read"]
    assert failed["status"] == "FAILED" and failed["code"] == "tool.arguments.schema_invalid"
    assert corrected["status"] == "SUCCESS"
    for index, check in enumerate((failed, corrected)):
        assert check["parents"] == [responses[index]["event_id"]]
        assert check["request_id"] == responses[index]["request_id"]
        assert check["metrics"]["role_used"] == index + 1
    if debug:
        assert corrected["payload"]["corrected"]
    check_reader_events(events, debug, reads)
    assert events[-1]["kind"] == "run.finished" and events[-1]["status"] == "SUCCESS"
    assert events[-1]["metrics"]["unresolved"] == 0
    assert events[-1]["metrics"]["model_reservations"] == len(chat.sent)
    assert events[-1]["metrics"]["provider_reservations"] == 2


@pytest.mark.parametrize("trajectory", ["off", "approved"])
@pytest.mark.parametrize("debug", [True, False])
def test_legacy(tmp_path, monkeypatch, request, debug, trajectory):
    reset_shared_arxiv_web_gate()
    request.addfinalizer(reset_shared_arxiv_web_gate)
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "synthetic-offline")
    output = tmp_path / "outputs"
    workspace = output / PAPER.paper_id
    chat = Chat(workspace)
    monkeypatch.setattr("backend.env.model_client.urllib.request.urlopen", chat)
    runtime_options = {"enabled": debug, "archive_root": str(tmp_path / "archive")}
    if trajectory != "off":  # The frozen commit must accept the unmodified default config.
        runtime_options["trajectory"] = trajectory
    config = load_application_config(environ={}, overrides={"project": {
        "workflow": {"max_concurrency": 1, "max_rounds": 1, "metadata_verification_enabled": False},
        "runtime_debug": runtime_options,
    }})
    prepare_startup(
        config, output_root=output, entrypoint="paper_input",
        input_contents={name: (FIXTURE / name).read_bytes() for name in ("input.json", "replay.json")},
        runtime_controls={"summary_input_date": SUMMARY_DATE, "synthetic_usage": USAGE},
    )
    with httpx.Client(transport=httpx.MockTransport(article)) as transport:
        session = ArxivWebSession(client=transport, min_interval=0, max_retries=0)
        registry = RetrievalSourceRegistry()
        registry.register("arxiv", lambda unused: RetrievalSource(
            source_id="arxiv", query_adapter=ArxivQueryAdapter(), search_tool=Search(),
            material_provider_factory=lambda materials: ArxivMaterialProvider(materials, session=session),
        ))
        workflow = factory.build_standard_full_workflow(config, output_root=output, source_registry=registry)
        reviewer = workflow.services.reviewer
        reviewer.config = replace(reviewer.config, summary_input_date=SUMMARY_DATE)
        result = workflow.run(PAPER)

    assert len(chat.sent) == len(chat.expected["calls"]) == 25
    normalized = chat.bindings.normalize(encoded(result.model_dump(mode="json")))
    assert sha(normalized.encode()) == chat.expected["result_sha256"]
    run_id = workflow.last_runtime_run_id
    source = chat.bindings.source
    snapshot = Path(source.index_path).parent.name
    assert source.run_id == (run_id if debug else f"input-{snapshot}")
    check_correction(workspace)
    reads = check_citations(workspace, run_id)
    runtime = workspace / "runtime" / run_id
    if debug:
        check_debug(runtime, chat)
    if trajectory == "approved":
        check_replay(runtime, chat, debug, reads)
    else:
        assert not (runtime / "events.jsonl").exists()
