"""Full-paper extraction keeps source authority and budgets in the Harness."""
import asyncio
import json

import pytest

from backend.env import ModelResponse
from backend.env.model_client import ModelClientError
from novelty_agent_framework.agents.point_extractor import NoveltyPointExtractorAgent, build_paper_digest
from novelty_agent_framework.core.extractor_harness import ExtractorHarnessError
from novelty_agent_framework.core.paper_reading import PaperReader
from novelty_agent_framework.persistence import persist_workflow_input
from novelty_agent_framework.schemas import PaperInput
from novelty_agent_framework.workflows import NoveltyWorkflow
from test_extractor_controlled import Client, baseline


def paper():
    return PaperInput(paper_id="same", title="中文", abstract="摘要", full_text="前文" * 2000 + "末段关键方法")


def draft(source="S3"):
    return {"points": [{"claim": "提出新方法", "technical_features": ["按时间聚合"],
                        "source_locations": [source]}]}


def extract(tmp_path, handler, **config):
    doc = paper()
    _, ref = persist_workflow_input(doc, output_root=tmp_path, with_reading_reference=True)
    agent = NoveltyPointExtractorAgent(Client(handler), harness_config=config)
    digest = build_paper_digest(doc).model_copy(update={"paper_source": ref})
    points = agent.extract(digest, previous_brief=None, attempt=1)
    return agent, points


def test_default_workflow_full_text_once_and_rebinds_same_paper_id(tmp_path, monkeypatch):
    loads = []
    original = PaperReader.load

    def counted(self):
        loads.append(self.reference)
        return original(self)

    monkeypatch.setattr(PaperReader, "load", counted)
    requests = []

    class Wire:
        def complete(self, messages, *, options):
            req = messages[-1].content
            schema = options.response_format["json_schema"]["schema"]
            assert list(schema["properties"]) == ["points"]
            assert "anyOf" not in str(schema)
            assert "paper:input-" not in req and "full_text[" not in req and "workspace" not in req
            assert req.count("末段关键方法") == 1 and req.count("前文") == 2000
            assert "full_text_excerpt" not in req and "preview" not in req
            requests.append(req)
            return ModelResponse(content=json.dumps(draft()))

    workflow = NoveltyWorkflow.default(output_root=tmp_path)
    agent = workflow.point_extractor = NoveltyPointExtractorAgent(Wire())
    for i in range(2):
        doc = paper()
        doc.full_text += str(i)
        result = asyncio.run(workflow._extract_points({"paper": doc}))
        assert len(loads) == len(requests) == i + 1
        assert "末段关键方法" + str(i) in requests[-1]
        p, = result["novelty_points"]
        assert p.point_id == "NP-1"
        ref = loads[-1]
        assert p.source_locations == [f"paper:{ref.run_id}:{ref.sha256}:full_text[4000:{len(doc.full_text)}]"]
        trace = agent.last_trace
        assert trace["semantic_review_passed"] is False and not trace["reviews"]
        assert trace["execution_status"] == "completed" and trace["approved_points"] == []
        assert trace["budgets"]["used"] == {"generate": 1, "review": 0, "read": 0}
        assert result["point_coverage"]["read_chars"] == len(doc.full_text)
        assert result["point_coverage"]["unread_segments"] == []


@pytest.mark.parametrize("bad", [draft("S4"), draft("paper:fake"), {"points": []}, "broken",
    {"points": [{"claim": " ", "technical_features": ["ok"], "source_locations": ["S1"]}]}])
def test_only_contract_error_triggers_one_correction(tmp_path, bad):
    def handler(ctx):
        if "correction" in ctx:
            assert "paper:input-" not in str(ctx)
            return draft()
        return bad

    agent, _ = extract(tmp_path, handler)
    assert len(agent.last_trace["calls"]) == 2
    first, second = agent.model_client.messages
    assert second[:2] == first and [m.role for m in second[2:]] == ["assistant", "user"]
    assert agent.last_trace["corrections"][0]["status"] == "verified"
    assert agent.last_trace["calls"][0]["source_handles"] == agent.last_trace["calls"][1]["source_handles"]


def test_failed_correction_or_transport_never_triggers_staged_retry(tmp_path):
    with pytest.raises(ExtractorHarnessError, match="invalid output persisted"):
        extract(tmp_path, lambda _: draft("S100"))
    with pytest.raises(ExtractorHarnessError, match="timeout"):
        extract(tmp_path, lambda _: TimeoutError("timeout"))


def test_bounded_reading_uses_original_pipeline(tmp_path):
    agent, _ = extract(tmp_path, baseline, max_read_segments=1)
    assert agent.last_trace["route_reason"] == "read_budget"
    assert agent.last_trace["semantic_review_passed"]
    assert agent.last_trace["budgets"]["reader_attempts"] == 1


def test_context_rejection_falls_back_without_exposing_unselected_sources(tmp_path):
    def handler(ctx):
        if ctx["phase"] == "full_paper":
            return ModelClientError("window", failure_reason="model.context_limit")
        if ctx["phase"] == "reading_scope":
            assert all(o["kind"] != "read_all" for o in ctx["options"])
        return baseline(ctx)

    agent, _ = extract(tmp_path, handler)
    assert agent.last_trace["route_reason"] == "context_limit"
    assert agent.last_trace["budgets"]["used"]["generate"] == 2
    assert agent.last_trace["calls"][1]["source_handles"].keys() == {"S1"}


@pytest.mark.parametrize("server,window,expected", [(120, 200, True), (119, 200, False), (200, 119, False)])
def test_llama_cpp_counts_template_and_reserves_output(monkeypatch, server, window, expected):
    from backend.env import ChatMessage, ModelCallOptions
    from backend.env import context_admission
    from backend.env.model_client import OpenAICompatibleChatClient, ModelProfile

    def request(url, *, data, **kwargs):
        if url.endswith("/props"):
            return {"default_generation_settings": {"n_ctx": server}}
        if url.endswith("/apply-template"):
            assert data["messages"][-1]["content"] == "正文"
            return {"prompt": "templated"}
        assert url.endswith("/tokenize") and data["content"] == "templated"
        return {"tokens": [0] * 100}

    monkeypatch.setattr(context_admission, "_json_request", request)
    client = OpenAICompatibleChatClient(ModelProfile(alias="local", model="local", context_window=window))
    fit = client.full_paper_fit([ChatMessage(role="user", content="正文")],
                                ModelCallOptions(max_tokens=20), counter="llama_cpp")
    assert fit["fits"] is expected
    assert fit["window"] == min(server, window) and fit["prompt_tokens"] == 100


@pytest.mark.parametrize("reason", [None, "tokenizer_request_failed"])
def test_preflight_rejection_does_not_charge_generation_or_carry_sources(tmp_path, reason):
    class Limited(Client):
        def full_paper_fit(self, messages, options, *, counter):
            assert options.stable_prefix_messages == 2
            return {"fits": False, "source": "test", "reason": reason}

    doc = paper()
    _, ref = persist_workflow_input(doc, output_root=tmp_path, with_reading_reference=True)
    agent = NoveltyPointExtractorAgent(Limited(baseline), harness_config={"generation_calls": 1})
    digest = build_paper_digest(doc).model_copy(update={"paper_source": ref})
    agent.extract(digest, previous_brief=None, attempt=1)
    assert agent.last_trace["route_reason"] == ("counter_unavailable" if reason else "context_limit")
    assert agent.last_trace["calls"][0]["role"] == "read"
    assert agent.last_trace["calls"][0]["source_handles"] == {"S1": f"paper:{ref.run_id}:{ref.sha256}:abstract"}
    assert agent.last_trace["budgets"]["used"]["generate"] == 1


def test_local_profile_selects_full_paper_template_and_counter():
    from novelty_agent_framework.config import load_application_config, build_workflow
    for model in ("4b", "9b"):
        config = load_application_config(environ={}, profile_path=f"config/profiles/local-dev-{model}.json")
        extractor = build_workflow(config).point_extractor
        endpoint = config.models["local-qwen2.5-7b"].base_url
        assert endpoint.endswith(":8000/v1" if model == "4b" else ":8001/v1")
        assert extractor.harness_config.strategy == "auto"
        assert extractor.harness_config.full_paper_counter == "llama_cpp"
