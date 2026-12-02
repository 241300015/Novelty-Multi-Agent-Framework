"""Coordinator JSON 解析韧性与 synthesize 重试契约。"""

from __future__ import annotations

import json
from io import BytesIO
from pathlib import Path

import pytest

from backend.env import ModelResponse, PromptLibrary
from novelty_agent_framework.agents import NoveltyCoordinatorAgent
from novelty_agent_framework.config import build_model_registry, load_application_config
from novelty_agent_framework.schemas import (
    NoveltyBrief,
    NoveltyPoint,
    NoveltyPointReview,
    NoveltyReport,
    NoveltyVerdict,
    PaperInput,
    ReportNarrativeDraft,
    ReviewStatus,
)

PROMPTS_ROOT = Path("backend/src/novelty_agent_framework/prompts")


class SequenceClient:
    """按顺序返回预设内容的模型客户端，并记录调用次数。"""

    def __init__(self, *contents: str) -> None:
        self.contents = list(contents)
        self.calls = 0

    def complete(self, messages, *, options=None):
        content = self.contents[min(self.calls, len(self.contents) - 1)]
        self.calls += 1
        return ModelResponse(content=content)


def _paper() -> PaperInput:
    return PaperInput(paper_id="paper-1", title="测试论文", full_text="正文")


def _brief() -> NoveltyBrief:
    return NoveltyBrief(
        paper_summary="摘要",
        research_problem="测试论文",
        novelty_points=[
            NoveltyPoint(point_id="NP-1", claim="claim", claim_en="claim_en")
        ],
        research_tasks=[],
    )


def _report_json() -> str:
    return json.dumps(
        {
            "conclusions": [
                {
                    "novelty_point_id": "NP-1",
                    "summary": "存在部分技术差异",
                    "supporting_card_ids": [],
                    "counter_card_ids": [],
                }
            ],
            "limitations": [],
        },
        ensure_ascii=False,
)


def _review() -> NoveltyPointReview:
    return NoveltyPointReview(
        novelty_point_id="NP-1",
        status=ReviewStatus.REVIEWED,
        verdict=NoveltyVerdict.PARTIALLY_NOVEL,
        verdict_reason="存在已知重合，但完整组合仍有差异。",
        confidence=0.8,
    )


def _agent(client: SequenceClient) -> NoveltyCoordinatorAgent:
    return NoveltyCoordinatorAgent(
        model_client=client,
        prompts=PromptLibrary(PROMPTS_ROOT),
    )


def test_synthesize_accepts_markdown_fenced_json() -> None:
    prefix = "```json\n"
    suffix = "\n```"
    client = SequenceClient(prefix + _report_json() + suffix)
    report = _agent(client).synthesize(
        _paper(),
        brief=_brief(),
        evidence=[],
        novelty_reviews=[_review()],
        rejected_evidence=[],
        insufficient_final_evidence_points=[],
    )
    assert isinstance(report, NoveltyReport)
    assert report.paper_id == "paper-1"
    assert report.conclusions[0].verdict is NoveltyVerdict.PARTIALLY_NOVEL
    assert client.calls == 1


def test_synthesize_retries_once_when_first_response_is_not_json() -> None:
    client = SequenceClient("抱歉，输出如下：\n不是 JSON", _report_json())
    report = _agent(client).synthesize(
        _paper(),
        brief=_brief(),
        evidence=[],
        novelty_reviews=[_review()],
        rejected_evidence=[],
        insufficient_final_evidence_points=[],
    )
    assert isinstance(report, NoveltyReport)
    assert client.calls == 2


def test_synthesize_fails_after_both_attempts() -> None:
    client = SequenceClient("still not json", "still not json")
    agent = _agent(client)
    with pytest.raises(ValueError, match="draft_contract_error"):
        agent.synthesize(
            _paper(),
            brief=_brief(),
            evidence=[],
            novelty_reviews=[_review()],
            rejected_evidence=[],
            insufficient_final_evidence_points=[],
        )
    assert client.calls == 2


@pytest.mark.parametrize(
    ("profile", "supports_schema"),
    [("local-dev-4b", True), ("local-dev-9b", True), ("local-workflow", False)],
)
def test_report_synthesis_uses_schema_only_for_opted_in_deployments(
    profile, supports_schema, monkeypatch
) -> None:
    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "local")
    requests = []

    def respond(request, *, timeout):
        requests.append(json.loads(request.data))
        envelope = {"choices": [{"finish_reason": "stop", "message": {"content": _report_json()}}]}
        return BytesIO(json.dumps(envelope).encode())

    monkeypatch.setattr("backend.env.model_client.urllib.request.urlopen", respond)
    configuration = load_application_config(
        profile_path=Path("config/profiles") / f"{profile}.json", environ={}
    )
    registry = build_model_registry(configuration)
    client = registry.client_for(configuration.coordinator.model.alias)
    draft = NoveltyCoordinatorAgent(model_client=client).synthesize_draft(
        _paper(),
        brief=_brief(),
        evidence=[],
        novelty_reviews=[_review()],
        rejected_evidence=[],
        insufficient_final_evidence_points=[],
    )

    assert [item.novelty_point_id for item in draft.conclusions] == ["NP-1"]
    payload, = requests
    assert payload["response_format"] == {"type": "json_object"}
    if supports_schema:
        assert payload["json_schema"] == ReportNarrativeDraft.model_json_schema()
    else:
        assert "json_schema" not in payload
