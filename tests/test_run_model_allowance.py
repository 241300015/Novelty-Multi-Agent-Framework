"""Synthetic transports exercise the shared run budgets without provider access."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextvars import copy_context
from dataclasses import replace
from decimal import Decimal
from io import BytesIO
import json
import threading
import time

import pytest

from backend.env import (
    ChatMessage, ContextAdmissionConfig, ContextTokenMeasurement, ModelCallBudgetExceeded, ModelClientError,
    ModelContextAdmissionError, ModelProfile, OpenAICompatibleChatClient,
    reset_model_call_budget, set_model_call_budget,
)
from novelty_agent_framework.config import build_workflow, load_application_config
from novelty_agent_framework.config.experiment import (
    ConfigurationPreflightError, freeze_config, preflight_config, prepare_startup,
)
from novelty_agent_framework.core.runtime_artifacts import (
    ProviderPhysicalBudgetExceeded, RuntimeArtifactManager, RuntimeDebugConfig,
    current_runtime_artifacts, provider_request_budget_task,
)
from novelty_agent_framework.core.standard_loop import LoopState
from novelty_agent_framework.core.trajectory import replay
from test_standard_loop import Client, DONE, LoopLimits, run
from test_standard_status import START, first, status


MESSAGES = [ChatMessage("user", "test")]
USAGE = {
    "prompt_tokens": 10, "completion_tokens": 4, "total_tokens": 14,
    "prompt_tokens_details": {"cached_tokens": 5},
    "completion_tokens_details": {"reasoning_tokens": 3},
}


def response(usage):
    return BytesIO(json.dumps({"choices": [{"message": {"content": "ok"}}], "usage": usage}).encode())


def client(*, measured=True, credential="fixture", model="fixture"):
    profile = ModelProfile(alias="stub", model=model, base_url="https://invalid.test/v1",
                           api_key=credential, context_window=128, defaults={"max_tokens": 10})
    counter = (lambda body: ContextTokenMeasurement(10, "synthetic")) if measured else None
    return OpenAICompatibleChatClient(profile, token_counter=counter)


def settings(tmp_path, **options):
    prices = tmp_path / "rates.json"
    prices.write_text(json.dumps({
        "currency": "RMB", "unit_tokens": 100, "timezone": "UTC",
        "models": {"fixture": {"default": {"input": 2, "cached_input": 1, "output": 3}}},
    }))
    return RuntimeDebugConfig(**{
        "output_root": tmp_path / "runs", "archive_root": tmp_path / "archive",
        "enabled": False, "llm_pricing_path": prices, **options,
    })


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: pytest.fail("unexpected transport"))


def test_settles_once_at_catalog_rates_and_updates_status_and_audit(tmp_path, monkeypatch):
    config = settings(tmp_path, enabled=True, trajectory="approved", max_run_model_tokens=34,
                      max_run_model_cost_rmb=Decimal("0.77"), max_run_seconds=60)
    sent = []
    def send(*a, timeout):
        assert 0 < timeout <= 60
        sent.append(manager.budget_snapshot())
        return response(USAGE)

    monkeypatch.setattr("urllib.request.urlopen", send)
    with RuntimeArtifactManager("p", config=config) as manager:
        client().complete(MESSAGES)
        assert sent[0]["model_tokens"]["used"] == 20
        assert Decimal(sent[0]["model_cost_rmb"]["used"]) == Decimal("0.5")
        view = first(status().prepare(LoopState("i", START, LoopLimits(2, 1)), seconds_left=10, tools=[]))
        assert view["remaining"]["run_model_tokens"] == 20
        assert Decimal(view["remaining"]["cost"]) == Decimal("0.50")
        assert 0 < view["remaining"]["run_seconds"] <= 60
        client().complete(MESSAGES)
        with pytest.raises(ModelCallBudgetExceeded, match="tokens_exhausted"):
            client().complete(MESSAGES)
        assert len(sent) == 2
        assert manager.budget_snapshot()["model_usage_unsettled"] == 0
        manager.finish_run("SUCCESS")
        summary = json.loads((manager.run_dir / "summary.json").read_text())
        assert summary["model_budget"]["model_tokens"]["used"] == 28
        assert Decimal(summary["model_budget"]["model_cost_rmb"]["used"]) == Decimal("0.54")
        events = list(replay(manager.run_dir, run_id=manager.run_id, paper_id="p"))
        assert [e["status"] for e in events if e["kind"] == "model.allowance"] == [
            "held", "settled", "held", "settled",
        ]
        assert any(e["kind"] == "model.denied" and e["code"] == "run_model_tokens_exhausted" for e in events)


@pytest.mark.parametrize("limits", [{"max_run_model_tokens": 20}, {"max_run_model_cost_rmb": "0.5"}])
def test_parallel_attempts_share_one_allowance_and_missing_usage_stays_held(tmp_path, monkeypatch, limits):
    sent = []
    entered, release = threading.Event(), threading.Event()
    def send(*a, **kw):
        sent.append(1)
        entered.set()
        assert release.wait(5)
        return response(None)

    monkeypatch.setattr("urllib.request.urlopen", send)
    with RuntimeArtifactManager("p", config=settings(tmp_path, **limits)) as manager:
        with ThreadPoolExecutor(max_workers=1) as pool:
            first_call = pool.submit(copy_context().run, client().complete, MESSAGES)
            try:
                assert entered.wait(3)
                with pytest.raises(ModelCallBudgetExceeded, match="exhausted"):
                    client().complete(MESSAGES)
            finally:
                release.set()
            first_call.result()
        with pytest.raises(ModelCallBudgetExceeded, match="exhausted"):
            client().complete(MESSAGES)
        assert sent == [1]
        assert manager.budget_snapshot()["model_usage_unsettled"] == 1


def test_only_proven_non_dispatch_releases_and_partial_usage_keeps_cost(tmp_path, monkeypatch):
    config = settings(tmp_path, max_run_model_tokens=60, max_run_model_cost_rmb="1")
    with RuntimeArtifactManager("p", config=config) as manager:
        with pytest.raises(ModelClientError):
            client(credential="").complete(MESSAGES)
        with pytest.raises(ModelContextAdmissionError):
            client(measured=False).complete(MESSAGES)
        with pytest.raises(ModelCallBudgetExceeded, match="price_unavailable"):
            client(model="unpriced").complete(MESSAGES)
        assert manager.budget_snapshot()["model_tokens"]["used"] == 0
        monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: response({"total_tokens": 14}))
        client().complete(MESSAGES)
        monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: (_ for _ in ()).throw(TimeoutError()))
        with pytest.raises(ModelClientError):
            client().complete(MESSAGES)
        snap = manager.budget_snapshot()
        assert snap["model_tokens"]["used"] == 34
        assert Decimal(snap["model_cost_rmb"]["remaining"]) == 0
        assert snap["model_usage_unsettled"] == 2
        with pytest.raises(ModelCallBudgetExceeded, match="cost_exhausted"):
            client().complete(MESSAGES)


def test_cancel_retains_inflight_reserve_until_late_usage(tmp_path, monkeypatch):
    entered, release = threading.Event(), threading.Event()
    def send(*a, **kw):
        entered.set()
        assert release.wait(5)
        return response(USAGE)

    monkeypatch.setattr("urllib.request.urlopen", send)
    async def scenario(manager):
        pending = asyncio.create_task(client().acomplete(MESSAGES))
        try:
            assert await asyncio.to_thread(entered.wait, 3)
            pending.cancel()
            with pytest.raises(asyncio.CancelledError):
                await pending
            assert manager.budget_snapshot()["model_tokens"]["remaining"] == 0
            manager.finish_run("INTERRUPTED")
        finally:
            release.set()
        async with asyncio.timeout(4):
            while manager.publication_pending():
                await asyncio.sleep(0.01)

    with RuntimeArtifactManager("p", config=settings(tmp_path, enabled=True, max_run_model_tokens=20)) as manager:
        asyncio.run(scenario(manager))
        assert manager.budget_snapshot()["model_tokens"]["used"] == 14
        summary = json.loads((manager.run_dir / "summary.json").read_text())
        assert summary["model_budget"]["model_tokens"]["used"] == 14


def test_overrun_stops_other_clients_and_conflicting_cost_owners_refuse(tmp_path, monkeypatch):
    config = settings(tmp_path, max_run_model_tokens=100, max_run_model_cost_rmb="1")
    token = set_model_call_budget(lambda event: None)
    try:
        with pytest.raises(ValueError, match="one model cost"):
            RuntimeArtifactManager("p", config=config).activate()
    finally:
        reset_model_call_budget(token)
    with RuntimeArtifactManager("p", config=config) as manager:
        with pytest.raises(ValueError, match="one model cost"):
            set_model_call_budget(lambda event: None)
        monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: response({
            "prompt_tokens": 12, "completion_tokens": 10,
        }))
        client().complete(MESSAGES)
        assert manager.budget_snapshot()["model_usage_blocked"]
        assert manager.budget_snapshot()["model_tokens"]["used"] == 22
        with pytest.raises(ModelCallBudgetExceeded, match="bound_invalid"):
            client().complete(MESSAGES)


@pytest.mark.parametrize("limits", [
    {"max_run_model_tokens": 5}, {"max_run_model_cost_rmb": "1"}, {"max_run_seconds": 30},
])
def test_live_budget_never_restarts_with_an_empty_balance(tmp_path, limits):
    config = settings(tmp_path, enabled=True, trajectory="approved", public_resume_ttl_seconds=60, **limits)
    with RuntimeArtifactManager("p", config=config) as manager:
        stage = manager.start_stage("run_research_task", {})
        with manager.invocation("i"):
            assert not manager.public_resume_enabled
            assert not manager.save_continuation({"approved": "synthetic"})
        with pytest.raises(ValueError, match="cannot prove remaining"):
            RuntimeArtifactManager.reopen_single_task("p", config=config, run_id=manager.run_id,
                                                     expected_head=manager.trajectory_head_sha256)
        manager.finish_stage(stage, {})


def test_shorter_role_or_run_deadline_wins_and_no_more_dispatch(tmp_path):
    with RuntimeArtifactManager("p", config=settings(tmp_path, max_run_seconds=5)) as manager:
        stub = Client(DONE, DONE)
        run(stub, limits=LoopLimits(2, 2, timeout_seconds=1))
        run(stub, limits=LoopLimits(2, 2, timeout_seconds=30))
        assert 0 < stub.sent[0][1].timeout_seconds <= 1
        assert 1 < stub.sent[1][1].timeout_seconds <= 5
        manager.deadline = time.monotonic() - 1
        assert run(stub).reason == "deadline_exhausted"
        assert len(stub.sent) == 2
        with pytest.raises(ModelCallBudgetExceeded, match="run_deadline"):
            client().complete(MESSAGES)
        with pytest.raises(ProviderPhysicalBudgetExceeded, match="run_deadline"):
            manager.reserve_provider_request(provider="x", operation="read")


def test_outer_deadline_survives_cooperative_cancellation_cleanup(tmp_path):
    async def scenario():
        with RuntimeArtifactManager("p", config=settings(tmp_path, max_run_seconds=0.04)) as manager:
            with pytest.raises(TimeoutError, match="run_deadline"):
                async with manager.time_limit():
                    try:
                        await asyncio.sleep(5)
                    except asyncio.CancelledError:
                        pass

    asyncio.run(scenario())


def test_last_deadline_check_corrects_marker_and_releases_without_sending(tmp_path, monkeypatch):
    from backend.env.dispatch_limits import run_limits

    config = settings(tmp_path, enabled=True, trajectory="metadata", max_run_seconds=60,
                      max_run_model_tokens=20)
    with RuntimeArtifactManager("p", config=config) as manager:
        save = manager._write_model_record

        def expire_after_marker(key, record):
            save(key, record)
            if any(e["phase"] == "TRANSPORT_INVOKED" for e in record.get("timeline", [])):
                run_limits.set(replace(run_limits.get(), deadline=time.monotonic() - 1))

        monkeypatch.setattr(manager, "_write_model_record", expire_after_marker)
        with pytest.raises(TimeoutError, match="run_deadline"):
            client().complete(MESSAGES)
        assert manager.budget_snapshot()["model_tokens"]["used"] == 0
        manager.finish_run("FAILED")
        record = json.loads(next((manager.run_dir / "llm_calls").glob("*.json")).read_text())
        assert record["chat_transport_invoked"] is False
        assert record["timeline"][-1]["phase"] == "NOT_DISPATCHED"
        summary = json.loads((manager.run_dir / "summary.json").read_text())
        assert summary["llm_usage"]["totals"]["chat_transport_calls"] == 0
        events = list(replay(manager.run_dir, run_id=manager.run_id, paper_id="p"))
        assert any(e["kind"] == "model.not_dispatched" for e in events)
        assert [e["metrics"]["tokens"] for e in events if e["kind"] == "model.allowance"] == [20, 0]


def test_provider_reservation_write_crossing_deadline_cannot_start_a_request(tmp_path, monkeypatch):
    with RuntimeArtifactManager("p", config=settings(tmp_path, max_run_seconds=60)) as manager:
        events = []

        def record(kind, *a, **kw):
            events.append(kind)
            if kind == "provider.reserved":
                manager.deadline = time.monotonic() - 1

        monkeypatch.setattr(manager, "record_event", record)
        with pytest.raises(ProviderPhysicalBudgetExceeded, match="run_deadline"):
            manager.reserve_provider_request(provider="x", operation="read")
        assert events == ["provider.reserved", "provider.not_dispatched"]
        assert manager.budget_snapshot()["run_provider_requests_used"] == 1


def test_cancellation_at_final_marker_waits_for_worker_proof_to_release(tmp_path, monkeypatch):
    from backend.env import model_client

    marked, release = threading.Event(), threading.Event()
    emit = model_client._emit_model_call

    def pause(event):
        emit(event)
        if event.phase == "TRANSPORT_INVOKED":
            marked.set()
            assert release.wait(5)

    monkeypatch.setattr(model_client, "_emit_model_call", pause)

    async def scenario():
        with RuntimeArtifactManager("p", config=settings(tmp_path, max_run_model_tokens=20)) as manager:
            pending = asyncio.create_task(client().acomplete(MESSAGES))
            try:
                assert await asyncio.to_thread(marked.wait, 3)
                pending.cancel()
                with pytest.raises(asyncio.CancelledError):
                    await pending
                assert manager.budget_snapshot()["model_tokens"]["remaining"] == 0
            finally:
                release.set()
            async with asyncio.timeout(3):
                while manager.publication_pending():
                    await asyncio.sleep(0.01)
            assert manager.budget_snapshot()["model_tokens"]["remaining"] == 20

    asyncio.run(scenario())


def test_config_preflight_and_audit_cover_manager_entrypoints_only(tmp_path):
    cfg = load_application_config(environ={})
    debug = cfg.project.runtime_debug
    debug.max_run_model_cost_rmb = Decimal("0.25")
    debug.llm_pricing_path = str(settings(tmp_path).llm_pricing_path)
    debug.max_run_model_tokens = 123
    debug.max_run_seconds = 120.0
    issues = preflight_config(cfg, environ={}, active_roles=("researcher",), require_reviewer=False)
    assert "model_price_unavailable" in {item["code"] for item in issues}
    for entry in ("paper_input", "single_task", "unknown"):
        limits = freeze_config(cfg, entrypoint=entry)["execution_audit"]["limits"]
        owner = "RuntimeArtifactManager" if entry != "unknown" else None
        assert limits["max_run_model_cost_rmb"]["owner"] == owner
        assert limits["max_run_model_tokens"]["configured"] == 123
        assert limits["max_run_seconds"]["configured"] == 120.0


def test_explicit_estimate_reserves_upper_bound_before_settling(tmp_path, monkeypatch):
    config = settings(tmp_path, max_run_model_tokens=500)
    profile = replace(client().profile, context_window=1000, context_admission=ContextAdmissionConfig(
        hosted_text_estimate={"source": "fixture", "error_upper_bound_tokens": 17, "margin_tokens": 3},
    ))
    with RuntimeArtifactManager("p", config=config) as manager:
        def send(request, **kwargs):
            assert manager.budget_snapshot()["model_tokens"]["used"] == len(request.data) + 17 + 10
            return response(USAGE)

        monkeypatch.setattr("urllib.request.urlopen", send)
        OpenAICompatibleChatClient(profile).complete(MESSAGES)
        assert manager.budget_snapshot()["model_tokens"]["used"] == 14


def test_tiny_known_cost_is_not_rounded_to_free_and_invalid_output_still_consumes_usage(tmp_path, monkeypatch):
    config = settings(tmp_path, max_run_model_cost_rmb="0.0000000002")
    config.llm_pricing_path.write_text(json.dumps({
        "currency": "RMB", "unit_tokens": 1000000, "timezone": "UTC",
        "models": {"fixture": {"default": {"input": "0.00001", "output": "0.00001"}}},
    }))
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: BytesIO(
        json.dumps({"choices": [], "usage": USAGE}).encode()))
    with RuntimeArtifactManager("p", config=config) as manager:
        with pytest.raises(ModelClientError):
            client().complete(MESSAGES)
        snap = manager.budget_snapshot()
        assert Decimal(snap["model_cost_rmb"]["used"]) == Decimal("0.00000000014")
        with pytest.raises(ModelCallBudgetExceeded, match="cost_exhausted"):
            client().complete(MESSAGES)


def test_factory_preserves_limits_and_web_rejects_two_rmb_owners(tmp_path, monkeypatch):
    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "fixture")
    config = load_application_config(environ={})
    debug = config.project.runtime_debug
    prices = settings(tmp_path).llm_pricing_path
    catalog = json.loads(prices.read_text())
    catalog["models"] = {p.model: catalog["models"]["fixture"] for p in config.models.values()}
    prices.write_text(json.dumps(catalog))
    debug.llm_pricing_path = str(prices)
    debug.max_run_model_tokens = 3000
    debug.max_run_model_cost_rmb = Decimal("1.234567890")
    debug.max_run_seconds = 90.0
    for profile in config.models.values():
        profile.context_admission.counter = "vllm"
    with pytest.raises(ConfigurationPreflightError, match="duplicate_model_cost_budget"):
        prepare_startup(config, entrypoint="workflow_service", output_root=tmp_path,
                        runtime_controls={"model_budget_rmb": "20"})
    snapshot = prepare_startup(config, entrypoint="paper_input", output_root=tmp_path)
    assert "model-pricing.json" in snapshot["code"]["source_snapshot"]["snapshot_files"]
    workflow = build_workflow(config, output_root=tmp_path)
    actual = workflow.config.runtime_debug
    assert actual.max_run_model_tokens == 3000
    assert actual.max_run_model_cost_rmb == debug.max_run_model_cost_rmb
    assert actual.max_run_seconds == 90.0
    prices.write_text(json.dumps(catalog, indent=2))
    with pytest.raises(ValueError, match="model pricing changed"):
        prepare_startup(config, entrypoint="paper_input", output_root=tmp_path)
    with pytest.raises(ValueError, match="model pricing changed"):
        RuntimeArtifactManager("p", config=actual, runtime_config=workflow.runtime_config)


def test_interrupted_child_run_restores_outer_stage_and_task_without_leaking(tmp_path):
    config = settings(tmp_path)
    with RuntimeArtifactManager("outer", config=config) as outer:
        stage = outer.start_stage("outer-stage", {})
        with outer.invocation("outer-role"), provider_request_budget_task("task"):
            before = outer.budget_snapshot()["provider_requests"]
            with pytest.raises(RuntimeError, match="interrupted"):
                with RuntimeArtifactManager("inner", config=config) as inner:
                    assert inner.bound_invocation_id is None
                    assert inner.budget_snapshot()["provider_requests"]["budget_id"] == '["unscoped",null]'
                    inner.start_stage("abandoned", {})
                    raise RuntimeError("interrupted")
            assert current_runtime_artifacts() is outer
            assert outer.bound_invocation_id == "outer-role"
            assert outer.budget_snapshot()["provider_requests"] == before
        outer.finish_stage(stage, {})
    with RuntimeArtifactManager("next", config=config) as fresh:
        assert fresh.bound_invocation_id is None
        assert fresh.budget_snapshot()["provider_requests"]["budget_id"] == '["unscoped",null]'


@pytest.mark.parametrize("usage,reason", [
    ({"prompt_tokens": 10, "completion_tokens": 11}, "budget/model_usage_bound_invalid"),
    (None, "model_usage/"),
    ({"total_tokens": 14}, "model_usage/"),
])
def test_final_synthesis_cannot_publish_an_unreconciled_run(tmp_path, monkeypatch, usage, reason):
    from novelty_agent_framework.core.errors import WorkflowExecutionError
    from test_standard_publication import PAPER, draft, workflow

    flow = workflow(tmp_path)
    flow.config = replace(flow.config, runtime_debug=settings(
        tmp_path, output_root=tmp_path, max_run_model_cost_rmb="10",
    ))
    original = flow.services.coordinator.synthesize
    sent = []

    def last_call(*args, **kwargs):
        sent.append(client().complete(MESSAGES))
        return original(*args, **kwargs)

    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: response(usage))
    monkeypatch.setattr(flow.services.coordinator, "synthesize", last_call)
    with pytest.raises(WorkflowExecutionError, match="未核对"):
        flow.run(PAPER)
    assert len(sent) == 1
    assert any(item.startswith(reason) for item in draft(flow)["pending"])
    assert not (tmp_path / PAPER.paper_id / "report.json").exists()


def test_only_required_dimensions_gate_publication_and_unsettled_writes_survive_finish(tmp_path, monkeypatch):
    config = settings(tmp_path, enabled=True, trajectory="approved", max_run_model_tokens=20)
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: response({"total_tokens": 14}))
    with RuntimeArtifactManager("p", config=config) as manager:
        client().complete(MESSAGES)
        assert manager.publication_pending() == []
        manager.require_reconciliation("uncertain_write")
        with pytest.raises(ModelCallBudgetExceeded, match="reconciliation_required"):
            manager.require_settled_budget()
        manager.finish_run("FAILED")
        final = list(replay(manager.run_dir, run_id=manager.run_id, paper_id="p"))[-1]
        assert final["kind"] == "run.finished"
        assert final["code"] == "reconciliation_required"
        assert final["metrics"]["unsettled_writes"] == final["metrics"]["unresolved"] == 1
        assert final["metrics"]["unresolved_calls"] == 0
        assert final["payload"]["publication_pending"] == ["uncertain_write/run"]
