"""Offline boundary probes at 3543c4a1d. No transport or real model."""
import asyncio
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from backend.env.model_client import (
    ModelCallBudgetExceeded, ModelCallEvent, _emit_model_call,
    reset_model_call_budget, set_model_call_budget,
)
from novelty_agent_framework.core.runtime_artifacts import (
    ProviderPhysicalBudgetExceeded, RuntimeArtifactManager, RuntimeDebugConfig,
    reviewer_summary_budget,
)
from novelty_agent_framework.tools.researcher_registry import (
    ResearcherToolRegistry, _correction_key,
)
from novelty_agent_framework.workflows.research_reading_policy import ResearchReadingPolicy
from novelty_agent_framework.schemas import NoveltyPoint, PaperInput
from novelty_agent_framework.workflows.novelty import NoveltyWorkflow


def reviewer_probe(error):
    calls = []

    class Modern:
        def review(self, request, **kwargs):
            calls.append(sorted(kwargs) or ["point"])
            raise error("internal review fault")

    with TemporaryDirectory() as root:
        workflow = SimpleNamespace(services=SimpleNamespace(reviewer=Modern()),
                                   config=SimpleNamespace(max_concurrency=1),
                                   output_root=Path(root))
        state = {"paper": PaperInput(paper_id="paper", title="sample", full_text="body"),
                 "novelty_points": [NoveltyPoint(point_id="p", claim="sample")]}
        result = asyncio.run(NoveltyWorkflow._review_evidence(workflow, state))
        print(error.__name__, calls, [issue.code for issue in result["issues"]])


def start(key):
    try:
        _emit_model_call(ModelCallEvent(
            alias="stub", provider="stub", model="stub", call_id=key,
            started_at=datetime.now(timezone.utc), duration_ms=0,
            phase="START", message_count=1,
            request_payload={"messages": [{"role": "user", "content": "sample"}]},
        ))
        return "allow"
    except ModelCallBudgetExceeded:
        return "deny"


def dispatch(runtime):
    try:
        runtime.reserve_provider_request(provider="stub", operation="search")
        return "allow"
    except ProviderPhysicalBudgetExceeded:
        return "deny"


def probe(enabled, compact):
    with TemporaryDirectory() as root:
        config = RuntimeDebugConfig(
            enabled=enabled, trace_mode=compact, output_root=Path(root),
            max_model_calls=1, max_physical_provider_requests=1,
        )
        seen = []
        token = set_model_call_budget(lambda event: seen.append(event.call_id))
        try:
            with RuntimeArtifactManager("paper", config=config) as runtime:
                ordinary = [start("a"), start("b")]
                provider = [dispatch(runtime), dispatch(runtime)]
                with reviewer_summary_budget("p", 1):
                    summary = [start("s1"), start("s2")]
                print(enabled, compact, ordinary, provider, summary, seen)
            with RuntimeArtifactManager("reserve", config=config) as runtime:
                runtime.reserve_synthesis_calls(1)
                print("reserved", runtime.synthesis_reserve_reached(), start("c"))
        finally:
            reset_model_call_budget(token)


if __name__ == "__main__":
    for flags in [(True, False), (True, True), (False, False), (False, True)]:
        probe(*flags)
    registry = ResearcherToolRegistry()
    policy = ResearchReadingPolicy(registry, SimpleNamespace(), max_chars=16000)
    for handle in ["artifact", ("source", "abstract")]:
        action = policy._read(handle, 0, "read")
        print("requested", action.arguments["max_chars"], "remaining", 14202)

    def key(attempt):
        scope = SimpleNamespace(run_id="r", subject_paper_id="paper",
                                novelty_point=SimpleNamespace(point_id="p"),
                                research_task=SimpleNamespace(task_id="t", attempt=attempt))
        return _correction_key(scope, "reader")

    print("same correction key across attempts", key(1) == key(2))
    for error in (ValueError, TypeError):
        reviewer_probe(error)
