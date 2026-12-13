import asyncio
from datetime import datetime, timezone

import pytest
from pydantic import ValidationError

from backend.env.model_client import ModelCallBudgetExceeded, ModelCallEvent
from novelty_agent_framework.config.factory import build_workflow
from novelty_agent_framework.config.loader import legacy_shape, load_application_config
from novelty_agent_framework.core.runtime_artifacts import (
    RuntimeArtifactManager, RuntimeDebugConfig, reviewer_summary_budget,
)
from novelty_agent_framework.schemas.research_tools import ReferenceReadRequest, ReviewerReadRequest


@pytest.mark.parametrize("legacy", [False, True])
def test_separate_reviewer_window(tmp_path, legacy):
    cfg = load_application_config(environ={}, overrides={
        "researcher": {"tools": {"reader": {"default_chars_per_read": 2000}}},
        "reviewer": {"read_window_chars": 32000, "summary_budget_mode": "independent"},
    })
    wf = build_workflow(legacy_shape(cfg) if legacy else cfg, output_root=tmp_path)
    reviewer = wf.services.reviewer
    assert reviewer.config.summary_budget_mode == "independent"
    tool = reviewer.tools.get("reader")
    assert tool.default_chars_per_read == tool.reader.max_chars_per_read == 32000
    args = dict(artifact_id="art", subject_paper_id="paper", max_chars=32000)
    assert ReferenceReadRequest.model_validate(ReviewerReadRequest(**args)).max_chars == 32000
    with pytest.raises(ValidationError):
        ReferenceReadRequest(**args)
    with pytest.raises(ValidationError):
        load_application_config(environ={}, overrides={"reviewer": {"read_window_chars": 32001}})


def test_summary_calls_are_point_local_and_keep_report_reserve(tmp_path):
    manager = RuntimeArtifactManager("paper", config=RuntimeDebugConfig(
        output_root=tmp_path, archive_root=tmp_path / "archive", max_model_calls=3))
    manager.reserve_synthesis_calls(1)

    def start(key):
        manager.record_model_call(ModelCallEvent(
            alias="local", provider="local", model="test", started_at=datetime.now(timezone.utc),
            duration_ms=0, message_count=1, call_id=key, phase="START"))

    async def summary(key):
        with reviewer_summary_budget(key, 1):
            await asyncio.sleep(0)
            start(key)
        with reviewer_summary_budget(key, 1), pytest.raises(ModelCallBudgetExceeded):
            start(key + "-second")

    async def run():
        start("ordinary")
        await asyncio.gather(summary("p1"), summary("p2"))
        assert manager.remaining_report_calls() == 2
        with pytest.raises(ModelCallBudgetExceeded):
            start("another-card")

    with manager:
        handle = manager.start_stage("review_evidence", {})
        asyncio.run(run())
        manager.finish_stage(handle, {})
        handle = manager.start_stage("synthesize_report", {})
        start("report")
        assert manager.remaining_report_calls() == 1
        manager.finish_stage(handle, {})


def test_luna_profile_and_experiment_overrides():
    profile = "config/profiles/openai-gpt6-luna.json"
    cfg = load_application_config(profile_path=profile, environ={})
    assert cfg.reviewer.read_window_chars == 16000
    assert cfg.reviewer.summary_budget_mode == "independent"
    assert cfg.researcher.tools.reader.default_chars_per_read == 8000
    baseline = load_application_config(profile_path=profile, environ={}, overrides={
        "reviewer": {"summary_budget_mode": "shared", "read_window_chars": 8000}})
    assert baseline.reviewer.summary_budget_mode == "shared"
    assert baseline.reviewer.read_window_chars == 8000
