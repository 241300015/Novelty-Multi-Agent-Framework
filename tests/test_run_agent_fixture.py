"""Public single-task smoke runner, with no external model or material access."""

import asyncio
from io import BytesIO
import json
from pathlib import Path

import httpx
import pytest

from scripts.run_agent_fixture import Catalog, run, sample
from scripts.summarize_agent_fixture import verify
from test_standard_research import call, end


PROFILE = Path(__file__).resolve().parents[1] / "config/profiles/openai-gpt6-luna.json"


def test_absent_route_and_unapproved_material_are_fixture_gaps():
    material, _ = sample()
    catalog = Catalog(material)
    with pytest.raises(ValueError, match="fixture_missing_query"):
        catalog.search('all:"another topic"', limit=1)
    with pytest.raises(ValueError, match="fixture_missing_article"):
        catalog.article(httpx.Request("GET", "https://arxiv.org/pdf/other"))
    with httpx.Client(transport=httpx.MockTransport(catalog.article)) as client:
        doc = client.get(f'https://arxiv.org/html/{material["id"]}v1')
        assert material["abstract"] in doc.text


@pytest.mark.parametrize("unsettled", [False, True])
def test_real_runner_with_fake_chat_closes_and_validates_before_success(tmp_path, monkeypatch, unsettled):
    monkeypatch.setenv("OPENAI_API_KEY", "fixture-only")
    seen = []

    def respond(request, **kwargs):
        assert request.full_url == "https://api.openai.com/v1/chat/completions"
        body = json.loads(request.data)
        seen.append(body)
        if len(seen) == 1:
            answer = call("database_search", {"source_id": "arxiv"}, "discover")
        else:
            data = json.loads(body["messages"][-1]["content"])["data"]
            if len(seen) == 2:
                answer = call("reader", {"candidate": {
                    "source_record_id": data["results"][0]["source_record_id"], "part": "abstract",
                }}, "read")
            elif len(seen) == 3:
                answer = call("submit_evidence", {"card": {
                    "main_contribution": "Synthetic comparison", "relevance": .8, "confidence": .9,
                    "quote_selections": [{"span_ref": data["spans"][0]["span_ref"],
                                          "interpretation": "Method", "confidence": .7}],
                }}, "submit")
            else:
                answer = end(data["receipt_id"])
        is_call = "function" in answer
        value = {"tool_calls": [answer]} if is_call else {"content": json.dumps(answer)}
        return BytesIO(json.dumps({"model": body["model"], "choices": [{
            "message": {"role": "assistant", **value}, "finish_reason": "tool_calls" if is_call else "stop",
        }]}).encode())

    monkeypatch.setattr("urllib.request.urlopen", respond)
    target = tmp_path / "smoke"
    if unsettled:
        from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager
        finish = RuntimeArtifactManager.finish_stage

        def pending(self, *args, **kwargs):
            result = finish(self, *args, **kwargs)
            self.require_reconciliation("record_failed")
            return result

        monkeypatch.setattr(RuntimeArtifactManager, "finish_stage", pending)
        assert asyncio.run(run(PROFILE, target, "standard", 4)) == 1
        with pytest.raises(ValueError, match="finalize"):
            verify(target)
        return
    assert asyncio.run(run(PROFILE, target, "standard", 4)) == 0
    assert len(seen) == 4 and (target / "gate.json").exists()
    result = json.loads((target / "result.json").read_text())
    assert len(result["evidence_cards"]) == 1 and result["status"] == "completed"
    assert not list((target / "archive").rglob("*.sqlite3"))
    with pytest.raises(FileExistsError):
        asyncio.run(run(PROFILE, target, "standard", 4))
    with pytest.raises(ValueError, match="positive"):
        asyncio.run(run(PROFILE, tmp_path / "zero", "standard", 0))
    summary = verify(target)
    assert summary["verified_wire_bodies"] == 4 and summary["cost"] is None
    assert summary["accepted_cards"] == 1 and summary["cache_samples"] == 0
    result["steps_used"] += 1
    (target / "result.json").write_text(json.dumps(result))
    with pytest.raises(ValueError, match="committed stage"):
        verify(target)
