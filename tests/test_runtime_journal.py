"""Exercise the production observer and physical dispatch boundary, including debug off."""

import json
from pathlib import Path
from urllib.error import URLError

import httpx
import pytest

from backend.env import ChatMessage, ModelProfile, OpenAICompatibleChatClient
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
