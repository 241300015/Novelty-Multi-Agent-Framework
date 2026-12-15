"""Offline audit of model admission, metering, concurrency and cancellation.

Run at repo root with PYTHONPATH=backend/src:. python -B docs/audit/2026-12-16/budget_probe.py
All data is synthetic. No network, real credentials, or repository writes.
"""

import asyncio
from contextlib import contextmanager
from decimal import Decimal
from io import BytesIO
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Event
from unittest.mock import patch

from backend.env.context_admission import ContextAdmissionConfig, ContextTokenMeasurement
from backend.env.model_client import (
    ChatMessage, ModelCallBudgetExceeded, ModelCallOptions, ModelClientError,
    ModelContextAdmissionError, ModelProfile, OpenAICompatibleChatClient,
    model_budget_reservations_remaining, observe_model_calls, reset_model_call_budget,
)
from novelty_agent_framework.agents import NoveltyCoordinatorAgent
from novelty_agent_framework.core.runtime_artifacts import (
    RuntimeArtifactManager, RuntimeDebugConfig, reviewer_summary_budget,
)
from novelty_agent_framework.services.workflow_service import NoveltyWorkflowService
from novelty_agent_framework.schemas import NoveltyBrief, NoveltyPoint, PaperInput
from novelty_agent_framework.workflows.novelty import _insufficient_point_review


MESSAGES = [ChatMessage(role="user", content="offline fixture")]
OPTIONS = ModelCallOptions(max_tokens=8)


def client(too_long=False):
    profile = ModelProfile(
        alias="stub", model="deepseek-ai/DeepSeek-V4-Flash",
        base_url="https://example.invalid/v1", api_key="offline-fixture",
        context_window=32 if too_long else 8192,
        context_admission=ContextAdmissionConfig(mode="enforce"),
    )
    return OpenAICompatibleChatClient(
        profile, token_counter=lambda _: ContextTokenMeasurement(30 if too_long else 10, "stub")
    )


class Transport:
    def __init__(self):
        self.invalid = False
        self.calls = []
        self.entered = Event()
        self.release = Event()
        self.release.set()

    def __call__(self, request, **kwargs):
        assert request.full_url == "https://example.invalid/v1/chat/completions"
        self.calls.append(request.data)
        self.entered.set()
        assert self.release.wait(timeout=10)
        payload = json.loads(request.data)
        content = json.dumps({"conclusions": [{"novelty_point_id": "NP-1", "summary": "材料不足。"}]}) \
            if payload.get("response_format") else "ok"
        response = {
            "choices": [] if self.invalid else [{"message": {"content": content}}],
            "usage": {"prompt_tokens": 10, "completion_tokens": 1, "total_tokens": 11},
        }
        return BytesIO(json.dumps(response).encode())


@contextmanager
def fixture(*, recording="compact", runtime_limit=1, web_limit=4):
    with TemporaryDirectory() as tmp, patch("urllib.request.urlopen", new=Transport()) as transport:
        root = Path(tmp)
        config = RuntimeDebugConfig(
            enabled=recording != "off", trace_mode=recording == "compact",
            output_root=root / "outputs", archive_root=root / "archive",
            max_model_calls=runtime_limit,
        )
        service = NoveltyWorkflowService(
            workflow_factory=None, runs_root=root / "web",
            run_model_budget_rmb=Decimal(1), run_model_max_attempts=web_limit,
        )
        token = service._activate_budget("test")
        path = root / "web/test/budget-ledger.json"
        try:
            with RuntimeArtifactManager("fixture", config=config, diagnostics=()) as runtime:
                yield runtime, transport, lambda: json.loads(path.read_text())["attempts"]
        finally:
            reset_model_call_budget(token)


def attempt(model):
    try:
        model.complete(MESSAGES, options=OPTIONS)
        return "ok"
    except ModelCallBudgetExceeded as exc:
        return "web-cap" if "run model budget exhausted" in str(exc) else "runtime-cap"
    except ModelContextAdmissionError:
        return "context"
    except ModelClientError as exc:
        assert exc.failure_reason == "model.response.envelope_invalid"
        return "invalid"


async def contend(mode, web_limit, expected):
    with fixture(recording=mode, web_limit=web_limit) as (_, transport, ledger):
        model = client()
        transport.release.clear()
        first = asyncio.create_task(model.acomplete(MESSAGES, options=OPTIONS))
        try:
            assert await asyncio.to_thread(transport.entered.wait, 5)
            second = asyncio.create_task(model.acomplete(MESSAGES, options=OPTIONS))
            # Both contend while the first request is still in the transport.
            for _ in range(500):
                if len(transport.calls) == 2 or second.done():
                    break
                await asyncio.sleep(0.005)
            assert len(transport.calls) == 2 or second.done()
        finally:
            transport.release.set()
        results = await asyncio.gather(first, second, return_exceptions=True)
        assert all(not isinstance(x, BaseException) or isinstance(x, ModelCallBudgetExceeded)
                   for x in results), results
        assert len(transport.calls) == len(ledger()) == expected
        print("concurrent", mode, web_limit, len(transport.calls), len(ledger()))


def synthesis(runtime, model):
    coordinator = NoveltyCoordinatorAgent(model_client=model, model_options=ModelCallOptions(max_tokens=256))
    point = NoveltyPoint(point_id="NP-1", claim="fixture")
    stage = runtime.start_stage("synthesize_report", {})
    try:
        draft = coordinator.synthesize_draft(
            PaperInput(paper_id="fixture", title="fixture", full_text="body"),
            brief=NoveltyBrief(novelty_points=[point], paper_summary="fixture"),
            evidence=[], novelty_reviews=[_insufficient_point_review("NP-1", "fixture")],
            rejected_evidence=[], insufficient_final_evidence_points=[],
        )
    except ModelCallBudgetExceeded as exc:
        assert "run model budget exhausted" in str(exc)
        runtime.fail_stage(stage, exc)
        return "web-cap"
    assert draft.conclusions[0].novelty_point_id == "NP-1"
    runtime.finish_stage(stage, {"draft": draft.model_dump(mode="json")})
    return "ok"


def reserve(web_limit, expected, *, independent=True):
    with fixture(runtime_limit=4, web_limit=web_limit) as (runtime, transport, ledger):
        model = client()
        assert attempt(model) == "ok"
        runtime.reserve_synthesis_calls(1)
        assert attempt(model) == "ok"
        assert attempt(model) == "runtime-cap"
        with reviewer_summary_budget("NP-1", 2 if independent else None):
            # Shared mode stops before summary when the reserve is reached.
            if independent or not runtime.synthesis_reserve_reached():
                assert [attempt(model), attempt(model)] == ["ok", "ok"]
        before = (runtime.remaining_report_calls(), model_budget_reservations_remaining())
        result = synthesis(runtime, model)
        print("independent" if independent else "shared", web_limit, before, result, len(transport.calls))
        prior = 4 if independent else 2
        assert before == (2, None if web_limit is None else web_limit - prior)
        assert result == expected
        assert len(transport.calls) == len(ledger()) == prior + int(result == "ok")


def failed_call(kind):
    with fixture(runtime_limit=2, web_limit=1) as (runtime, transport, ledger):
        transport.invalid = kind == "invalid"
        assert attempt(client(too_long=kind == "context")) == kind
        entry, = ledger()
        record, = runtime._llm_call_records
        assert entry["reserved_rmb"] > 0 and entry["status"] == "failed_billing_unknown"
        assert len(transport.calls) == int(kind == "invalid")
        assert bool(record["provider_usage"]) == (kind == "invalid")
        assert record["billing"]["status"] == ("USAGE_UNAVAILABLE" if kind == "context" else "PRICED")
        assert attempt(client()) == "web-cap"
        assert len(transport.calls) == int(kind == "invalid") and runtime.remaining_report_calls() == 1
        print(kind, len(transport.calls), runtime.remaining_report_calls(),
              entry["status"], record["billing"]["status"])


async def cancel(after_complete):
    with fixture() as (runtime, transport, ledger):
        completed = Event()
        resume = Event()
        drained = Event()

        def observer(event):
            if event.phase == "COMPLETE":
                # The real Web ledger and Runtime observer have both already run.
                completed.set()
                assert resume.wait(10)
                drained.set()

        if not after_complete:
            transport.release.clear()
            resume.set()
        with observe_model_calls(observer):
            task = asyncio.create_task(client().acomplete(MESSAGES, options=OPTIONS))
            try:
                gate = completed if after_complete else transport.entered
                assert await asyncio.to_thread(gate.wait, 5)
                task.cancel()
                try:
                    await task
                except asyncio.CancelledError:
                    pass
                else:
                    raise AssertionError("expected cancellation")
                summary, _ = runtime.finish_run("INTERRUPTED")
            finally:
                transport.release.set()
                resume.set()
            assert await asyncio.to_thread(drained.wait, 5)
        row, = runtime._llm_call_records
        entry, = ledger()
        final = json.loads(summary.read_text())
        assert final["run"]["status"] == "INTERRUPTED"
        assert final["llm_usage"]["totals"]["input_tokens"] == 10
        assert row["status"] == "CANCELLED" and not row["transport_inflight_unknown"]
        detail = "transport_completion_before_cancel" if after_complete else "late_completion"
        assert row[detail]["status"] == "SUCCESS"
        assert len(transport.calls) == 1
        assert entry["status"] == ("cancelled_transport_outcome_unknown" if after_complete else "response_received")
        assert entry["usage_estimate_status"] == "PRICED"
        print(detail, row["status"], entry["status"], entry["usage_estimate_status"])


async def main():
    for mode, web_limit, expected in (
        ("compact", 2, 1), ("full", 2, 1), ("off", 2, 2), ("off", 1, 1),
    ):
        await contend(mode, web_limit, expected)
    reserve(4, "web-cap")
    reserve(4, "ok", independent=False)
    reserve(6, "ok")
    reserve(None, "ok")
    failed_call("context")
    failed_call("invalid")
    await cancel(False)
    await cancel(True)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so audit assertions stay active.")
    asyncio.run(main())
