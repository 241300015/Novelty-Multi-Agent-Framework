"""Exercise the production observer and physical dispatch boundary, including debug off."""

import json
from dataclasses import replace
from datetime import datetime, timezone
from io import BytesIO
from pathlib import Path
from urllib.error import URLError

import httpx
import pytest

from backend.env import ChatMessage, ModelCallEvent, ModelProfile, ModelResponse, OpenAICompatibleChatClient
from novelty_agent_framework.core.trajectory import TrajectoryError, dispose_continuations, replay
from backend.env.model_client import ModelCallBudgetExceeded, ModelClientError
from novelty_agent_framework.core.runtime_artifacts import (
    ProviderPhysicalBudgetExceeded, RuntimeArtifactManager, RuntimeDebugConfig,
)
from novelty_agent_framework.tools.database_search.providers.common import (
    HttpRequestPolicy, ResilientHttpClient,
)


def manager(root: Path, **options):
    return RuntimeArtifactManager("paper", run_id="run", config=RuntimeDebugConfig(
        output_root=root / "out", archive_root=root / "archive",
        max_model_calls=1, max_physical_provider_requests=1, **options))


def client():
    return OpenAICompatibleChatClient(ModelProfile(
        alias="fixture", model="fixture", base_url="https://example.test/v1",
        api_key="synthetic-private-key"))


@pytest.mark.parametrize("enabled", [False, True])
def test_debug_does_not_control_dispatch_budgets(tmp_path, monkeypatch, enabled):
    attempts = []

    def fail(request, **kwargs):
        attempts.append(request.data)
        raise URLError("synthetic outage")

    monkeypatch.setattr("urllib.request.urlopen", fail)
    physical = []
    with manager(tmp_path, enabled=enabled) as run, httpx.Client(
        transport=httpx.MockTransport(lambda req: physical.append(req) or httpx.Response(200))
    ) as http:
        transport = ResilientHttpClient(http, policy=HttpRequestPolicy(max_retries=0))
        for point in ("P1", "P2"):
            stage = run.start_stage("research", {"current_task": {"task_id": "T1", "novelty_point_id": point}})
            try:
                transport.get("https://example.test/")
                with pytest.raises(ProviderPhysicalBudgetExceeded):
                    transport.get("https://example.test/")
                with pytest.raises(ModelClientError if point == "P1" else ModelCallBudgetExceeded):
                    client().complete([ChatMessage("user", point)])
            finally:
                run.finish_stage(stage, {})
    assert len(physical) == 2 and len(attempts) == 1
    if not enabled:
        assert not list(tmp_path.iterdir())


def history(run):
    return list(replay(run.run_dir, run_id=run.run_id, paper_id=run.paper_id))


@pytest.mark.parametrize("debug,mode,retained", [
    (False, "metadata", False), (False, "approved", False),
    (True, "metadata", False), (True, "approved", True),
])
def test_replay_retention_and_denial(tmp_path, monkeypatch, debug, mode, retained):
    sent = []

    def send(request, **kwargs):
        sent.append(request.data)
        return BytesIO(json.dumps({"choices": [{"message": {
            "content": "OK", "reasoning_content": "private-native-state",
        }}], "usage": {"prompt_tokens": 3, "completion_tokens": 1}}).encode())

    monkeypatch.setattr("urllib.request.urlopen", send)
    with manager(tmp_path, enabled=debug, trajectory=mode) as run:
        client().complete([ChatMessage("user", "public fixture")])
        with pytest.raises(ModelCallBudgetExceeded):
            client().complete([ChatMessage("user", "not sent")])
        _, archive = run.finish_run("SUCCESS")
    events = history(run)
    by_kind = {e["kind"]: e for e in events}
    request = by_kind["model.request"]
    assert len(sent) == 1
    assert request["replayable"] is retained
    if retained:
        assert json.loads(sent[0]) == request["payload"]
        assert by_kind["model.response_parsed"]["payload"]["message"]["content"] == "OK"
    else:
        assert request["payload"] is None
        assert not (run.run_dir / "objects").exists()
    assert by_kind["model.denied"]["metrics"] == {"reserved": 1, "limit": 1}
    assert by_kind["model.response"]["metrics"]["input_tokens"] == 3
    assert by_kind["model.response"]["metrics"]["cost"] is None
    if archive:
        assert not (archive / "objects").exists()
    for path in tmp_path.rglob("*"):
        if path.is_file():
            assert b"private-native-state" not in path.read_bytes()
            assert b"synthetic-private-key" not in path.read_bytes()


def claim_writer(run):
    # No continuation exists here. Disposal still needs the exclusive lease.
    return dispose_continuations(run.run_dir, run_id=run.run_id, paper_id=run.paper_id,
                                 expected_head=run.trajectory_head_sha256)


@pytest.mark.parametrize("debug", [False, True])
def test_dispatched_cancellation_waits_for_late_transport_accounting(tmp_path, debug):
    start = ModelCallEvent("fixture", "chat", "fixture", datetime.now(timezone.utc),
                           0, 1, phase="START", call_id="attempt-1")
    with manager(tmp_path, enabled=debug, trajectory="metadata") as run:
        run.record_model_call(start)
        run.record_model_call(replace(start, phase="TRANSPORT_INVOKED"))
        run.record_model_call(replace(start, phase="CANCELLED"))
        run.finish_run("INTERRUPTED")
    with pytest.raises(TrajectoryError, match="busy"):
        claim_writer(run)
    run.record_model_call(replace(start, phase="COMPLETE", response=ModelResponse(
        "late", usage={"prompt_tokens": 16, "completion_tokens": 2})))
    assert claim_writer(run) == 0
    events = {e["kind"]: e for e in history(run)}
    assert events["run.finished"]["metrics"]["unresolved"] == 1
    late = events["model.response"]
    assert events["model.cancelled"]["event_id"] in late["parents"]
    assert late["metrics"]["reserved"] == 1
    assert late["metrics"]["input_tokens"] == 16
    if debug:
        summaries = [run.run_dir / "summary.json", *run.config.archive_root.rglob("summary.json")]
        assert len(summaries) == 2
        for path in summaries:
            summary = json.loads(path.read_text())
            assert summary["llm_usage"]["totals"]["input_tokens"] == 16


def test_deactivate_can_precede_finish_and_final_writer_releases_while_retained(tmp_path):
    run = manager(tmp_path, enabled=False, trajectory="metadata")
    run.activate()
    run.deactivate()
    with pytest.raises(TrajectoryError, match="busy"):
        claim_writer(run)
    with run:
        handle = run.start_tool_call("read", agent_arguments={}, resolved_arguments={})
    run.finish_run("INTERRUPTED")
    with pytest.raises(TrajectoryError, match="busy"):
        claim_writer(run)
    run.finish_tool_call(handle, raw_result=None, normalized_result=None, succeeded=False,
                         failure_phase="UNRESOLVED")
    with pytest.raises(TrajectoryError, match="busy"):
        claim_writer(run)
    run.finish_tool_call(handle, raw_result=None, normalized_result={})
    assert claim_writer(run) == 0
    run.close()
    run.close()
    assert history(run)[-1]["kind"] == "tool.finished"


def test_caller_cancellation_before_dispatch_waits_for_worker_refusal(tmp_path):
    start = ModelCallEvent("fixture", "chat", "fixture", datetime.now(timezone.utc),
                           0, 1, phase="START", call_id="attempt")
    with manager(tmp_path, enabled=False, trajectory="metadata") as run:
        run.record_model_call(start)
        run.record_model_call(replace(start, phase="CANCELLED"))
        run.finish_run("INTERRUPTED")
    with pytest.raises(TrajectoryError, match="busy"):
        claim_writer(run)
    run.record_model_call(replace(start, phase="CANCELLED", details={"transport_invoked": False}))
    assert claim_writer(run) == 0


def test_completed_run_releases_after_context_exit_even_with_retained_reference(tmp_path):
    with manager(tmp_path, enabled=False, trajectory="metadata") as run:
        run.finish_run("SUCCESS")
    assert claim_writer(run) == 0
    assert history(run)[-1]["kind"] == "run.finished"


def test_failed_journal_commit_never_dispatches_or_resets_allowance(tmp_path, monkeypatch):
    def broken(*args, **kwargs):
        raise OSError("simulated full disk")

    from novelty_agent_framework.core import trajectory
    with manager(tmp_path, enabled=False, trajectory="metadata") as run:
        monkeypatch.setattr(trajectory, "_head", broken)
        monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: pytest.fail("sent"))
        from backend.env.model_client import ModelTraceError
        with pytest.raises(ModelTraceError):
            client().complete([ChatMessage("user", "not sent")])
        with pytest.raises(trajectory.TrajectoryError):
            run.reserve_provider_request(provider="source", operation="search")
    with pytest.raises(trajectory.TrajectoryError):
        history(run)
