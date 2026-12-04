"""Only the failed point synthesis can be repeated under its original limits."""
import asyncio
from dataclasses import replace
import json
from types import SimpleNamespace

import pytest

from novelty_agent_framework.agents import reviewer_checkpoint
from novelty_agent_framework.core.review_validation import feature_catalog
from test_reviewer_evidence_repair import BODY_ID
from test_reviewer_failure_classification import local_tool
from test_standard_reviewer import card, Client, judgment, point, reviewer


def fixture(tmp_path, **config):
    req, reader, path = local_tool(tmp_path)
    client = Client([("reader", {"artifact_id": BODY_ID, "char_start": 15000, "max_chars": 32})])
    agent = reviewer(client, reader, **config)

    def draft(messages):
        eid, = json.loads(messages[-1].content)["refs"]
        return card(*(judgment(eid, work=req.evidence[0].work_id, feature=f["feature_id"])
                      for f in feature_catalog(req.novelty_point)))

    client.steps.append(draft)
    review = asyncio.run(agent.review_card(req))
    assert review.status.value == "reviewed", review.execution_issues
    rows = [{"index": 0, "card_id": req.cards[0].card_id, "novelty_point_id": req.novelty_point.point_id,
             "status": "completed", "review": review.model_dump(mode="json")}]

    def begin(*steps):
        client.steps.extend(steps)
        return asyncio.run(agent.summarize_with_checkpoint(req, rows, output_root=tmp_path, run_id="r"))

    def recover(initial):
        return asyncio.run(agent.recover_summary(req, checkpoint_id=initial.checkpoint_id,
                                                 output_root=tmp_path, run_id="r"))

    return req, agent, client, begin, recover, path


def test_checkpoint_reuses_verified_cards_and_debits_previous_rechecks(tmp_path):
    req, _, client, begin, recover, _ = fixture(tmp_path)
    cid = req.cards[0].card_id
    eid, = json.loads(client.calls[-1][0][-1].content)["refs"]
    target = {"card_id": cid, "work_id": req.evidence[0].work_id, "feature_id": "F1",
              "evidence_ids": [eid], "question": "核对限定"}
    first = begin([("reviewer_recheck", target)], point(), point(), point(cid))
    assert first.durable and first.status == "failed"
    path = next(tmp_path.rglob("checkpoint.json"))
    snapshot = path.read_bytes()
    payload = json.loads(snapshot)
    assert payload["schema_version"] == 2 and payload["configuration"]["summary_manifest"]
    assert payload["recovery"] == "summary_only" and "last_seq" in payload
    before = len(client.calls)
    recovered = recover(first)
    assert recovered.status == "completed" and recovered.durable
    assert recovered.partial_card_results == first.partial_card_results
    assert len(client.calls) == before + 1 and path.read_bytes() == snapshot
    state = recovered.review.summary_harness_state
    assert state["model_calls_used"] == 4 and state["tool_counts"]["reviewer_recheck"] == 1
    assert state["read_chars"] == 32 and state["adopted_card_ids"] == [cid]
    assert recovered.review.review_evidence[0].evidence_id == eid
    assert len(client.calls[-1][0]) == 2


@pytest.mark.parametrize("cause", ["result", "source", "configuration", "mode", "unreconciled"])
def test_checkpoint_rejects_changed_inputs_before_model(tmp_path, cause):
    req, agent, client, begin, recover, path = fixture(tmp_path)
    first = begin(point(), point(), point(req.cards[0].card_id))
    assert first.durable and first.status == "failed"
    result = next(tmp_path.rglob("initial/result.json"))
    if cause == "result":
        result.write_text("{}", encoding="utf-8")
    elif cause == "source":
        path.write_text("changed", encoding="utf-8")
    elif cause == "configuration":
        agent.config = replace(agent.config, summary_max_calls=9)
    elif cause == "mode":
        agent.config = replace(agent.config, execution_mode="legacy", standard=None)
    else:
        result.unlink()
    before = len(client.calls)
    with pytest.raises(ValueError):
        recover(first)
    assert len(client.calls) == before


@pytest.mark.parametrize("cause", ["deadline", "calls"])
def test_recovery_cannot_reset_expired_deadline_or_model_budget(tmp_path, monkeypatch, cause):
    req, _, client, begin, recover, _ = fixture(tmp_path, summary_max_calls=2 if cause == "calls" else 6)
    first = begin(point(), point(), point(req.cards[0].card_id))
    assert first.durable and first.status == "failed"
    if cause == "deadline":
        from novelty_agent_framework.agents import reviewer_standard
        clock = SimpleNamespace(time=lambda: 9e9, monotonic=reviewer_checkpoint.time.monotonic)
        monkeypatch.setattr(reviewer_standard, "time", clock)
    before = len(client.calls)
    result = recover(first)
    assert result.review.incomplete_reason == "budget_exhausted"
    assert len(client.calls) == before


def test_valid_summary_and_missing_sources_are_never_resampled(tmp_path):
    req, _, client, begin, recover, path = fixture(tmp_path)
    first = begin(point(req.cards[0].card_id))
    assert first.status == "completed"
    before = len(client.calls)
    with pytest.raises(ValueError, match="already completed"):
        recover(first)
    path.write_text("changed", encoding="utf-8")
    failed = begin()
    assert failed.status == "checkpoint_unavailable" and failed.partial_card_results == first.partial_card_results
    assert failed.review.execution_issues and len(client.calls) == before


def test_cancelled_summary_is_not_an_implicit_replay_boundary(tmp_path):
    _, _, client, begin, recover, _ = fixture(tmp_path)
    with pytest.raises(asyncio.CancelledError):
        begin(asyncio.CancelledError())
    path = next(tmp_path.rglob("checkpoint.json"))
    assert json.loads((path.parent / "initial/state.json").read_text())["status"] == "cancelled"
    before = len(client.calls)
    with pytest.raises(ValueError):
        recover(SimpleNamespace(checkpoint_id=path.parent.name))
    assert len(client.calls) == before


def test_recovery_requires_evidence_of_the_same_global_budget(tmp_path):
    from novelty_agent_framework.core import RuntimeArtifactManager, RuntimeDebugConfig
    req, _, client, begin, recover, _ = fixture(tmp_path)
    config = RuntimeDebugConfig(enabled=False, output_root=tmp_path, trajectory="metadata")
    runtime = RuntimeArtifactManager(req.subject_paper_id, run_id="r", config=config)
    with runtime:
        first = begin(point(), point(), point(req.cards[0].card_id))
    snapshot = json.loads(next(tmp_path.rglob("checkpoint.json")).read_bytes())
    assert snapshot["last_seq"] is not None and snapshot["budget_owner"]["run_id"] == "r"
    before = len(client.calls)
    with pytest.raises(ValueError, match="run-wide"):
        recover(first)
    other = replace(config, output_root=tmp_path / "other")
    with RuntimeArtifactManager(req.subject_paper_id, run_id="r", config=other):
        with pytest.raises(ValueError, match="run-wide"):
            recover(first)
    assert len(client.calls) == before
    with runtime:
        assert recover(first).status == "completed"
    assert len(client.calls) == before + 1


def test_standalone_recovery_with_fresh_instances_keeps_verified_usage(tmp_path):
    req, original, _, begin, _, _ = fixture(tmp_path)
    first = begin(TimeoutError())
    assert first.status == "failed" and first.execution_issues[0].code == "model.timeout"
    client = Client(point(req.cards[0].card_id))
    fresh = reviewer(client, original.tools.get("reader"))
    result = asyncio.run(fresh.recover_summary(req, checkpoint_id=first.checkpoint_id,
                                              output_root=tmp_path, run_id="r"))
    assert result.status == "completed" and len(client.calls) == 1
    assert result.review.summary_harness_state["model_calls_used"] == 2
