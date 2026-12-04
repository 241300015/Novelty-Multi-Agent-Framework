"""Offline reproduction of B's last legacy admission and a simulated standard draft.

Run from the worktree root, PYTHONPATH=backend/src:. and PYTHON_DOTENV_DISABLED=1.
Requires the private local archive. Never publish the simulated text.
"""

import io
import json
import os
import sys
import tempfile
import urllib.request
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree

from novelty_agent_framework.config import load_application_config
from novelty_agent_framework.config.factory import build_standard_full_workflow
from novelty_agent_framework.core.report_adoption import report_evidence_cards, report_review_context
from novelty_agent_framework.core.trajectory import dispatch_history, model_metering, payload_fingerprint
from novelty_agent_framework.schemas.domain import EvidenceCard, NoveltyPoint, NoveltyPointReview, PaperInput


ROOT = Path("outputs/refactor")
BASE = ROOT / "live-b-fb4"
GROUP = "live-b-fb4/legacy/0002"
# Pin the observation in b-live.md. Future prompt or deployment drift must
# not silently certify a different run with three smaller requests.
EXPECTED_POINTS = [
    ("NP-1", 8, 37, 437720),
    ("NP-2", 6, 18, 232717),
    ("NP-3", 8, 47, 549443),
]


def read(path):
    return json.loads(path.read_bytes())


def offline(event, args):
    if event in {"socket.connect", "socket.getaddrinfo", "socket.sendto"}:
        raise RuntimeError("This check must stay offline")


def coordinator(output, compression=None):
    overrides = {}
    if compression is not None:
        overrides["coordinator"] = {
            "execution_mode": "standard", "standard": {"compression": {"enabled": compression}},
        }
    cfg = load_application_config(
        environ={"OPENAI_API_KEY": "offline-placeholder"},
        profile_path=BASE / "deployment-legacy-2.json", overrides=overrides,
    )
    agent = build_standard_full_workflow(cfg, output_root=output).services.coordinator
    agent.model_client = agent._client()
    return agent


def refused_request(work):
    recorded, = [row for row in read(Path(__file__).with_name("b-live.json"))["runs"] if row["group"] == GROUP]
    run = work / "runtime" / recorded["run_id"]
    ids = dict(run_id=run.name, paper_id=work.name)
    events = list(map(json.loads, (run / "events.jsonl").read_bytes().splitlines()))
    assert dispatch_history(run, **ids)["head_sha256"] == recorded["event_head"]
    request, = [e for e in events if e["kind"] == "model.request" and e.get("stage_name") == "synthesize_report"]
    rid = request["request_id"]
    admission, = [e for e in events if e["kind"] == "model.context_admission" and e.get("request_id") == rid]
    failed, = [row for row in model_metering(run, **ids) if row["request_id"] == rid]
    assert failed["failed_before_transport"]
    return request["payload_sha256"], admission["payload_sha256"]


def counts(body, measurement):
    return {
        "bytes": len(json.dumps(body, ensure_ascii=False).encode()),
        "upper": measurement["input_upper_bound"], "budget": measurement["input_budget"],
        "decision": measurement["decision"],
    }


def legacy(agent, paper, inputs, fingerprints):
    client = agent.model_client
    result = []

    class Captured(Exception):
        pass

    def capture(messages, *, options):
        body = client._snapshot_payload(messages, options)
        # This run had a global token budget, which also requires a measured bound.
        measurement = client._measure(body, None, (0, None, None))
        assert (payload_fingerprint(body), payload_fingerprint(measurement)) == fingerprints
        assert measurement["decision"] == "reject" and measurement["code"] == "CONTEXT_LIMIT_EXCEEDED"
        result.append(counts(body, measurement))
        raise Captured

    with patch.object(client, "complete", capture):
        try:
            agent.synthesize_draft(paper, **inputs)
        except Captured:
            pass
    row, = result
    return row


def standard(agent, paper, inputs):
    client = agent.model_client
    measure = client._measure
    measurements, calls, replies = [], [], []
    expected = [p.point_id for p in inputs["brief"].novelty_points]

    def observe(body, *args, **kwargs):
        value = measure(body, *args, **kwargs)
        measurements.append(counts(body, value))
        return value

    def simulate(request, **kwargs):
        body = json.loads(request.data)
        system, user = body["messages"]
        assert system["role"] == "system" and user["role"] == "user"
        root = ElementTree.fromstring(user["content"])
        pid, = json.loads(root.find("scope_xml/*").text)

        def material(name):
            node, = root.findall(f".//*[@source_id='{name}']")
            return json.loads(node.text)

        cards = material("adopted_cards")
        review, = material("adopted_reviews")
        assert cards == [c.model_dump(mode="json") for c in inputs["evidence"] if c.novelty_point_id == pid]
        original, = [r for r in inputs["novelty_reviews"] if r.novelty_point_id == pid]
        assert review == report_review_context(original)
        calls.append({"point": pid, "cards": len(cards), "review_evidence": len(review["review_evidence"])})
        draft = {"conclusions": [{
            "novelty_point_id": pid, "summary": "Offline test only. No substantive assessment.",
            "supporting_card_ids": [c["card_id"] for c in cards],
        }], "limitations": [f"Offline test only for {pid}."]}
        replies.append(draft)
        message = {"role": "assistant", "content": json.dumps(draft)}
        response = {"id": "offline", "model": body["model"], "choices": [{"message": message, "finish_reason": "stop"}]}
        return io.BytesIO(json.dumps(response).encode())

    with patch.object(client, "_measure", observe), patch.object(urllib.request, "urlopen", simulate):
        draft = agent.synthesize_draft(paper, **inputs)
    assert [c.novelty_point_id for c in draft.conclusions] == [c["point"] for c in calls] == expected
    assert [c.model_dump(exclude_unset=True) for c in draft.conclusions] == [r["conclusions"][0] for r in replies]
    assert not draft.limitations
    assert draft.point_limitations == {pid: r["limitations"] for pid, r in zip(expected, replies, strict=True)}
    whole, *parts = measurements
    assert whole["decision"] == "reject"
    assert len(parts) == 2 * len(calls) and parts[:len(calls)] == parts[len(calls):]
    assert all(part["decision"] == "allow" for part in parts)
    assert whole["upper"] == 1172664 and all(m["budget"] == 1044880 for m in measurements)
    assert [(c["point"], c["cards"], c["review_evidence"], parts[i]["upper"])
            for i, c in enumerate(calls)] == EXPECTED_POINTS
    return {"whole": whole, "simulated": [dict(c, **m) for c, m in zip(calls, parts[:len(calls)], strict=True)]}


def main():
    if not __debug__ or os.getenv("PYTHON_DOTENV_DISABLED") != "1":
        raise SystemExit("Enable assertions and set PYTHON_DOTENV_DISABLED=1")
    sys.addaudithook(offline)
    os.environ["OPENAI_API_KEY"] = "offline-placeholder"
    work = ROOT / GROUP / "dev-music-b-abstract"
    fingerprints = refused_request(work)
    paper = PaperInput.model_validate(read(work / "paper-input/others/paper.json"))
    points = [NoveltyPoint.model_validate(p) for p in read(work / "novelty-points.json")["novelty_points"]]
    reviews = [NoveltyPointReview.model_validate(r) for r in read(work / "novelty-reviews.json")["reviews"]]
    raw = read(work / "evidence-cards.json")
    assert not raw["rejected_evidence"]
    cards = report_evidence_cards([EvidenceCard.model_validate(c) for c in raw["accepted_evidence_cards"]], reviews)
    assert len(cards) == 22 and sum(len(r.review_evidence) for r in reviews) == 102
    with tempfile.TemporaryDirectory(dir=ROOT.resolve()) as tmp:
        output = Path(tmp)
        old = coordinator(output)
        inputs = dict(brief=old.plan(paper, points=points, attempt=1), evidence=cards, novelty_reviews=reviews,
                      rejected_evidence=[], insufficient_final_evidence_points=[])
        original = legacy(old, paper, inputs, fingerprints)
        assert original == {"bytes": 1164572, "upper": 1172764, "budget": 1044880, "decision": "reject"}
        split = standard(coordinator(output, False), paper, inputs)
        enabled = standard(coordinator(output, True), paper, inputs)
        assert enabled == split
    print(json.dumps({"legacy_fingerprints_match": original, "standard_both_modes": split}, indent=2))


if __name__ == "__main__":
    main()
