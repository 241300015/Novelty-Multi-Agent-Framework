"""Capture five core Agent requests at a mocked Chat Completions HTTP boundary."""
from __future__ import annotations

import argparse
import asyncio
import hashlib
import json
from pathlib import Path
import re
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

from backend.env import ChatMessage, ModelProfile, OpenAICompatibleChatClient, PromptLibrary
from backend.env.prompt_library import parse_front_matter
from novelty_agent_framework.agents.coordinator import NoveltyCoordinatorAgent
from novelty_agent_framework.core.harness_status import PROTOCOL_VERSION, STATUS_PREFIX
from novelty_agent_framework.schemas import PaperInput

ROOT = Path.cwd()
PROMPTS = ROOT / "backend/src/novelty_agent_framework/prompts"
PATHS = ROOT / "backend/src/novelty_agent_framework"
sys.path[:0] = [str(ROOT / "scripts"), str(ROOT / "tests")]

from novelty_p2_replay import _Response, replay
from test_coordinator_json_robustness import _brief, _report_json, _review
from test_extractor_controlled import baseline, setup
from test_novelty_point_reviewer import _request
from test_reviewer_controlled_reading import ChoosingClient, reviewer
from test_reviewer_summary_handoff import sample
from test_reviewer_summary_policy import WireClient

FIXTURE = "tests/fixtures/arxiv_web/search_advanced.html"


def dump(data: object) -> bytes:
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def write(path: Path, data: object) -> str:
    payload = dump(data)
    path.write_bytes(payload)
    return hashlib.sha256(payload).hexdigest()


def capture(reply, run):
    requests = []
    client = OpenAICompatibleChatClient(ModelProfile(
        alias="snapshot", model="snapshot", base_url="http://fixture.invalid/v1",
        api_key="mock", supported_params=frozenset({"json_schema"}),
    ))

    def transport(request, **_):
        payload = json.loads(request.data)
        requests.append(payload)
        response = reply(payload)
        return _Response({"id": "fixture", "choices": [{"message": {"content": response}}]})

    with patch("urllib.request.urlopen", transport):
        run(client)
    assert requests
    return requests


def extract(root):
    def answer(payload):
        content = payload["messages"][-1]["content"]
        context, _ = json.JSONDecoder().raw_decode(content[content.index("{"):])
        return json.dumps(baseline(context), ensure_ascii=False)

    def run(client):
        paper = PaperInput(paper_id="synthetic-extractor", title="合成调度论文",
                           abstract="合成摘要", english_abstract="Synthetic abstract",
                           full_text="背景说明。" * 900 + r"后段方法：按事件更新队列，公式为 \(x_i\)。")
        agent, _, digest, _ = setup(root, baseline, paper=paper)
        agent.model_client = client
        result = agent.extract(digest, previous_brief=None, attempt=1)
        assert len(result) == 1 and result[0].claim == "事件触发调度机制"

    requests = capture(answer, run)
    assert "后段方法：按事件更新队列" in requests[1]["messages"][-1]["content"]
    return requests


def review():
    def from_driver(driver, payload):
        messages = [ChatMessage(role=message["role"], content=message["content"])
                    for message in payload["messages"]]
        return asyncio.run(driver.acomplete(messages)).content

    def card(client):
        agent = reviewer(client)
        agent._prompts = PromptLibrary(PROMPTS)
        assert asyncio.run(agent.review_card(_request())).status == "reviewed"

    def summary(client):
        from novelty_agent_framework.agents.evidence_reviewer import NoveltyEvidenceReviewer
        request, rows, _ = sample()
        agent = NoveltyEvidenceReviewer(client, prompts=PromptLibrary(PROMPTS))
        result = asyncio.run(agent.summarize_reviews(request, rows))
        assert result.summary_harness_state["adopted_card_ids"] == ["C-1"]

    card_driver, summary_driver = ChoosingClient(), WireClient()
    return (capture(lambda payload: from_driver(card_driver, payload), card)
            + capture(lambda payload: from_driver(summary_driver, payload), summary))


def synthesize():
    def run(client):
        agent = NoveltyCoordinatorAgent(model_client=client, prompts=PromptLibrary(PROMPTS))
        paper = PaperInput(paper_id="synthetic-coordinator", title="双语样例 Synthetic title",
                           abstract="合成原文。", full_text="正文")
        report = agent.synthesize(paper, brief=_brief(), evidence=[], novelty_reviews=[_review()],
                                  rejected_evidence=[], insufficient_final_evidence_points=[])
        assert report.conclusions[0].summary == "存在部分技术差异"

    return capture(lambda _: _report_json(), run)


def verify_wire(role, requests):
    count = 1 if role in {"planner", "researcher"} else 0
    observed = []
    for request in requests:
        messages = request["messages"]
        assert messages[0]["role"] == "system"
        assert messages[1]["role"] == "user"
        assert sum(str(m["content"]).count(STATUS_PREFIX) for m in messages) == count
        for msg in messages:
            assert not re.search(r"\{[A-Za-z_]\w*_json\}", str(msg["content"]))
        if count:
            tail = messages[-1]
            assert tail["role"] == "user"
            _, body = tail["content"].split(STATUS_PREFIX, 1)
            status, _ = json.JSONDecoder().raw_decode(body)
            fields = {"progress", "search"} | ({"evidence"} if role == "researcher" else set())
            assert set(status) & {"progress", "search", "evidence", "semantics"} == fields
            assert tail["content"].count(f"Harness status usage v{PROTOCOL_VERSION}") == 1
            observed.append(status["state_version"])
        if "tools" in request:
            for tool in request["tools"]:
                assert tool["function"]["name"] and tool["function"]["description"]
                assert tool["function"]["parameters"]["type"] == "object"
    return {"requests": len(requests), "status_messages_per_request": count, "state_versions": observed}


def count_authored_tags(path: Path) -> int:
    """Check template structure without interpreting arbitrary data as XML."""
    front, body = parse_front_matter(path.read_text(encoding="utf-8"))
    count = 0
    for region in (front.get("system", ""), body):
        opened = []
        for line in region.splitlines():
            boundary = re.fullmatch(r"<(/?)([a-z_]+)>", line.strip())
            if not boundary:
                continue
            closing, name = boundary.groups()
            if closing:
                assert opened and opened.pop() == name, (path, name)
                count += 1
            else:
                opened.append(name)
        assert not opened, (path, opened)
        assert STATUS_PREFIX not in region, path
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--source-commit", required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(prefix="novelty-p3-request-fixture-") as directory:
        root = Path(directory)
        fixed = asyncio.run(replay(root / "retrieval", (ROOT / FIXTURE).read_text(encoding="utf-8"),
                                   legacy_projection=False, new_projection=True))
        groups = {
            "point-extractor": extract(root / "extract"),
            "planner": fixed["planner_model_requests"],
            "researcher": fixed["researcher_model_requests"],
            "reviewer": review(),
            "coordinator": synthesize(),
        }
        assert any(m["role"] == "tool" for req in groups["researcher"] for m in req["messages"])
        assert len(fixed["validator_accepted"]) == 1
        assert "双语样例 Synthetic title" in groups["coordinator"][0]["messages"][1]["content"]

    rows = {}
    for role, requests in groups.items():
        rows[role] = verify_wire(role, requests)
        rows[role]["sha256"] = write(args.output / (role + ".json"), requests)

    sources, tags = {}, {}
    for directory, glob in [("prompts", "**/*.md"), ("skills", "**/SKILL.md")]:
        for path in sorted((PATHS / directory).glob(glob)):
            if path.name != "README.md":
                filename = path.relative_to(ROOT).as_posix()
                sources[filename] = hashlib.sha256(path.read_bytes()).hexdigest()
                tags[filename] = count_authored_tags(path)
    write(args.output / "manifest.json", {
        "source_commit": args.source_commit, "capture": "mock HTTP on fixed repository fixtures",
        "harness_status_protocol": PROTOCOL_VERSION, "roles": rows, "source_sha256": sources,
        "balanced_author_tag_pairs": tags,
        "replay_fixture_sha256": hashlib.sha256((ROOT / FIXTURE).read_bytes()).hexdigest(),
        "fixture_scope": "synthetic input and checked-in test material; no live paper, credentials, or headers",
    })


if __name__ == "__main__":
    main()
