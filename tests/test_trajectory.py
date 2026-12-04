"""Replay stays read-only. Only an approved checkpoint can reopen the writer."""

from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

from novelty_agent_framework.core import trajectory
from novelty_agent_framework.core.trajectory import Trajectory, TrajectoryError, replay


RUN = {"run_id": "r1", "paper_id": "p1"}
SCOPE = {"point_id": "np1", "task_id": "T1", "attempt": 1, "invocation_id": "i1"}


def journal(directory: Path, retain=True):
    return Trajectory(directory, **RUN, retain_payloads=retain)


def read(directory: Path, **kwargs):
    return list(replay(directory, **RUN, **kwargs))


def test_dispatch_history_verifies_index_without_opening_payloads(tmp_path, monkeypatch):
    log = journal(tmp_path)
    first = log.append("run.started", scope={}, payload={"example": "internal"})
    log.append("run.finished", scope={}, parents=[first["event_id"]], status="SUCCESS",
               payload={}, metrics={"unresolved": 0})
    log.close()
    monkeypatch.setattr(trajectory, "_object", lambda *a: pytest.fail("opened an object"))
    history = trajectory.dispatch_history(tmp_path, **RUN)
    assert history["last_seq"] == 2 and history["unresolved"] == 0
    assert history["head_sha256"] == json.loads((tmp_path / "events.head").read_bytes())["sha256"]
    assert [r["kind"] for r in history["boundaries"]] == ["run.started", "run.finished"]
    assert "payload" not in json.dumps(history)
    with (tmp_path / "events.jsonl").open("ab") as stream:
        stream.write(b"{")
    with pytest.raises(TrajectoryError):
        trajectory.dispatch_history(tmp_path, **RUN)


@pytest.mark.parametrize("change", ["expires", "revoked", "expires_during_read"])
def test_suspended_replay_rechecks_continuation_authority(tmp_path, monkeypatch, change):
    clock = [10]
    monkeypatch.setattr(trajectory.time, "time", lambda: clock[0])
    log = journal(tmp_path)
    first = log.append("run.started", scope={}, payload={})
    log.append("research.continuation", scope={}, parents=[first["event_id"]], operation_id="grant",
               payload={"cursor": 42}, metrics={"authorized_at": 5, "expires_at": 15})
    log.close()
    stream = replay(tmp_path, **RUN, continuation_binding="grant")
    assert next(stream)["kind"] == "run.started"
    if change == "revoked":
        head = json.loads((tmp_path / "events.head").read_bytes())
        trajectory.dispose_continuations(tmp_path, **RUN, expected_head=head["sha256"])
    elif change == "expires":
        clock[0] = 15
    original = trajectory._object

    def check(*args):
        assert change == "expires_during_read", "opened an object after access ended"
        result = original(*args)
        clock[0] = 15
        return result

    monkeypatch.setattr(trajectory, "_object", check)
    denied = next(stream)
    assert not denied["replayable"] and denied["payload_ref"] is None and denied["payload"] is None
    assert denied["gap_reason"] == "continuation_access_required"


def test_replay_preserves_wire_order_and_nested_unicode_without_resending(tmp_path):
    log = journal(tmp_path)
    payload = {"model": "synthetic", "messages": [{"role": "user", "content": "原文"}]}
    body = json.dumps(payload, ensure_ascii=False).encode()
    first = log.append("model.request", scope=SCOPE, payload=payload, request_id="m1")
    payload["messages"].clear()
    second = log.append("model.response", scope=SCOPE, payload={"ok": True},
                        parents=[first["event_id"]], request_id="m1")
    assert log.last_seq == second["seq"] == 2
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    a, b = read(tmp_path)
    assert a["replayable"] and a["gap_reason"] is None
    assert json.dumps(a["payload"], ensure_ascii=False).encode() == body
    assert a["payload_sha256"] == hashlib.sha256(body).hexdigest()
    assert b["parents"] == [a["event_id"]]
    assert b["request_id"] == a["request_id"] == "m1"
    assert before == {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}


def test_one_writer_and_parallel_same_name_tasks(tmp_path):
    log = journal(tmp_path)
    with pytest.raises(TrajectoryError):
        journal(tmp_path)
    root = log.append("run.start", scope={}, payload={})

    def record(index):
        scope = dict(SCOPE, point_id=f"np{index}", invocation_id=f"i{index}")
        return log.append("tool.finish", scope=scope, parents=[root["event_id"]],
                          payload={"source": index}, call_id="shared")

    with ThreadPoolExecutor(4) as pool:
        assert len(list(pool.map(record, range(12)))) == 12
    assert [e["seq"] for e in read(tmp_path)] == list(range(1, 14))
    selected, = read(tmp_path, scope=SCOPE)
    assert selected["payload"] == {"source": 1}
    for scope in ({"task_id": "T1"}, {"typo": "np1"}):
        with pytest.raises(TrajectoryError):
            read(tmp_path, scope=scope)
    for key in RUN:
        with pytest.raises(TrajectoryError):
            list(replay(tmp_path, **{**RUN, key: "other"}))
    for parents in ([selected["event_id"]], ["E300"]):
        with pytest.raises(TrajectoryError):
            log.append("tool.finish", scope=dict(SCOPE, point_id="np2"), parents=parents, payload={})
    assert log.last_seq == 13


def test_reopen_keeps_parent_graph_digest_time_and_one_live_writer(tmp_path):
    original = journal(tmp_path)
    assert original.head_sha256 is None
    original.append("stage.started", scope=SCOPE, payload={})
    checkpoint = original.append("research.continuation", scope=SCOPE, payload={"checkpoint": 1})
    expected = original.head_sha256
    assert expected == hashlib.sha256((tmp_path / "events.jsonl").read_bytes().splitlines(True)[-1]).hexdigest()

    def resume():
        return Trajectory.reopen(tmp_path, **RUN, expected_head=expected)

    with pytest.raises(TrajectoryError):
        resume()
    original.close()
    original.close()
    with pytest.raises(TrajectoryError):
        original.append("unexpected", scope=SCOPE, payload={})
    for change in ({"run_id": "elsewhere"}, {"paper_id": "elsewhere"}, {"expected_head": "0" * 64}):
        with pytest.raises(TrajectoryError):
            Trajectory.reopen(tmp_path, **{**RUN, "expected_head": expected, **change})
    resumed = resume()
    assert resumed.head_sha256 == expected and resumed.last_seq == len(read(tmp_path)) == 2
    with pytest.raises(TrajectoryError):
        resume()
    with pytest.raises(TrajectoryError):
        resumed.append("research.resumed", scope=dict(SCOPE, point_id="other"), parents=["E1"], payload={})
    event = resumed.append("research.resumed", scope=SCOPE, parents=["E1", "E2"], payload={"ok": True})
    assert event["event_id"] == "E3" and event["previous_sha256"] == expected
    assert event["elapsed_ms"] >= checkpoint["elapsed_ms"] and resumed.head_sha256 != expected
    resumed.close()
    assert read(tmp_path)[-1]["payload"] == {"ok": True}
    with pytest.raises(TrajectoryError):
        resume()
    with pytest.raises(TrajectoryError):
        Trajectory.reopen(tmp_path, **RUN, expected_head=resumed.head_sha256)


@pytest.mark.parametrize("damage", ["empty", "gap", "null", "wrong_kind", "previous_object", "partial", "lost_head"])
def test_reopen_requires_verified_history_and_approved_last_checkpoint(tmp_path, damage):
    log = journal(tmp_path)
    if damage != "empty":
        first = log.append("stage.started", scope=SCOPE, payload={"before": True})
        payload = {"gap": {"reasoning_content": "forbidden"}, "null": None}.get(damage, {"receipt": 1})
        kind = "other" if damage == "wrong_kind" else "research.continuation"
        log.append(kind, scope=SCOPE, payload=payload)
    log.close()
    if damage == "previous_object":
        (tmp_path / first["payload_ref"]).write_bytes(b"{}")
    elif damage == "partial":
        with (tmp_path / "events.jsonl").open("ab") as out:
            out.write(b"{")
    elif damage == "lost_head":
        (tmp_path / "events.head").unlink()
    with pytest.raises(TrajectoryError):
        Trajectory.reopen(tmp_path, **RUN, expected_head=log.head_sha256)


def test_cross_process_lock_survives_failed_reopen_and_releases_on_crash(tmp_path):
    log = journal(tmp_path)
    log.append("research.continuation", scope=SCOPE, payload={"checkpoint": 1})
    script = """
import os, sys
from novelty_agent_framework.core.trajectory import Trajectory, TrajectoryError
try:
    held = Trajectory.reopen(sys.argv[1], run_id="r1", paper_id="p1", expected_head=sys.argv[2])
except TrajectoryError:
    sys.exit(12)
os._exit(13)
"""
    cmd = [sys.executable, "-c", script, str(tmp_path), log.head_sha256]
    env = {**os.environ, "PYTHONPATH": os.pathsep.join(sys.path)}
    assert subprocess.run(cmd, env=env, timeout=30).returncode == 12
    log.close()
    assert subprocess.run(cmd, env=env, timeout=30).returncode == 13
    resumed = Trajectory.reopen(tmp_path, **RUN, expected_head=log.head_sha256, retain_payloads=False)
    assert resumed.append("research.resumed", scope=SCOPE, payload={})["gap_reason"] == "retention_disabled"
    resumed.close()


@pytest.mark.skipif(os.name != "posix", reason="POSIX permits unlinking a locked file")
def test_missing_lock_never_creates_a_second_writer(tmp_path):
    log = journal(tmp_path)
    log.append("research.continuation", scope=SCOPE, payload={"checkpoint": 1})
    lock = tmp_path / "events.lock"
    lock.unlink()
    with pytest.raises(TrajectoryError):
        Trajectory.reopen(tmp_path, **RUN, expected_head=log.head_sha256)
    with pytest.raises(TrajectoryError):
        journal(tmp_path)
    assert not lock.exists() and len(read(tmp_path)) == 1
    lock.touch()
    with pytest.raises(TrajectoryError):
        log.append("unexpected", scope=SCOPE, payload={})
    log.close()


@pytest.mark.skipif(not hasattr(os, "fork"), reason="fork inheritance is POSIX specific")
def test_forked_worker_cannot_use_parent_writer(tmp_path):
    log = journal(tmp_path)
    pid = os.fork()
    if not pid:
        try:
            log.append("unexpected", scope=SCOPE, payload={})
        except TrajectoryError:
            os._exit(0)
        os._exit(1)
    assert os.waitpid(pid, 0)[1] == 0
    assert log.append("parent", scope=SCOPE, payload={})["event_id"] == "E1"
    log.close()


def rewrite_last(directory: Path, **changes):
    """Model inconsistent scope/policy metadata even with a valid digest."""
    index = directory / "events.jsonl"
    lines = index.read_bytes().splitlines(keepends=True)
    changed = {**json.loads(lines[-1]), **changes}
    lines[-1] = json.dumps(changed).encode() + b"\n"
    index.write_bytes(b"".join(lines))
    head = {**RUN, "seq": len(lines), "sha256": hashlib.sha256(lines[-1]).hexdigest()}
    (directory / "events.head").write_text(json.dumps(head))


@pytest.mark.parametrize("change", [
    {"point_id": None}, {"point_id": " "}, {"task_id": ""},
    {"point_id": "np2"}, {"task_id": "T2"}, {"attempt": 2},
    {"attempt": True}, {"invocation_id": "other"}, {"card_id": "C2"},
])
def test_incompatible_parent_or_ambiguous_task_rejected_on_write_and_read(tmp_path, change):
    log = journal(tmp_path)
    scope = dict(SCOPE, card_id="C1")
    first = log.append("model.response", scope=scope, payload={})
    parents = [first["event_id"]]
    with pytest.raises(TrajectoryError):
        log.append("tool.request", scope={**scope, **change}, payload={}, parents=parents)
    log.append("tool.request", scope=scope, payload={}, parents=parents)
    rewrite_last(tmp_path, **change)
    with pytest.raises(TrajectoryError):
        read(tmp_path, scope=SCOPE)


def test_workflow_joins_nested_stages_and_review_cards(tmp_path):
    log = journal(tmp_path)
    root = log.append("run.started", scope={}, payload={})
    task = dict(SCOPE, stage_id="outer")
    outer = log.append("stage.started", scope=task, payload={}, parents=[root["event_id"]])
    child = dict(task, stage_id="inner", invocation_id="inner")
    with pytest.raises(TrajectoryError):
        log.append("model.response", scope=child, payload={}, parents=[outer["event_id"]])
    nested = log.append("stage.started", scope=child, payload={}, parents=[outer["event_id"]])
    cards = [
        log.append("model.response", scope=dict(child, card_id=card, invocation_id="inner/" + card),
                   payload={}, parents=[nested["event_id"]])["event_id"]
        for card in ("C1", "C2")
    ]
    done = log.append("stage.finished", scope=child, payload={}, parents=cards)
    other = log.append("stage.finished", scope={"novelty_point_id": "np2"}, payload={})
    log.append("run.finished", scope={}, parents=[done["event_id"], other["event_id"]], payload={})
    assert len(read(tmp_path)) == 8


def test_task_requires_point_even_without_parents(tmp_path):
    log = journal(tmp_path)
    with pytest.raises(TrajectoryError):
        log.append("tool.request", scope={"task_id": "T1"}, payload={})
    assert log.last_seq == 0


def test_filtered_replay_validates_whole_index_and_only_selected_objects(tmp_path):
    log = journal(tmp_path)
    log.append("model.request", scope=SCOPE, payload={"first": True})
    other = log.append("model.request", scope=dict(SCOPE, point_id="np2"), payload={"other": True})
    (tmp_path / other["payload_ref"]).unlink()
    assert read(tmp_path, scope=SCOPE) == read(tmp_path, event_id="E1")
    with pytest.raises(TrajectoryError):
        read(tmp_path)
    index = tmp_path / "events.jsonl"
    index.write_bytes(index.read_bytes()[:-1])
    with pytest.raises(TrajectoryError):
        read(tmp_path, scope=SCOPE)


def test_inconsistent_retention_policy_refuses_object_before_read(tmp_path, monkeypatch):
    log = journal(tmp_path)
    log.append("model.request", scope=SCOPE, payload={})
    rewrite_last(tmp_path, policy="metadata_only")
    monkeypatch.setattr(trajectory, "_object", lambda *args: pytest.fail("object read"))
    with pytest.raises(TrajectoryError):
        read(tmp_path)


@pytest.mark.parametrize("payload", [
    {"nested": [{"X-Api-Key": "NEVER_STORE"}]},
    {"reasoning_content": "NEVER_STORE"},
    {"reasoning": "NEVER_STORE"},
    {"signature": "NEVER_STORE"},
    {"opaque": {"encrypted_content": "NEVER_STORE"}},
    {"error": r'{\"reasoning_content\":\"NEVER_STORE\"}'},
    {"error": "https://example.invalid/?access_token%3DNEVER_STORE"},
    {"blocks": [{"type": "thinking", "thinking": "NEVER_STORE"}]},
    {"arguments": json.dumps({"password": "NEVER_STORE"})},
    {"trace": "GET https://local.invalid/?X-Signature=NEVER_STORE"},
    {"trace": "https://user:NEVER_STORE@local.invalid"},
    {"error": "Authorization: Bearer NEVER_STORE"},
    {"error": "<think>NEVER_STORE</think>"},
])
def test_restricted_data_gets_gap_not_partial_replay(tmp_path, payload):
    log = journal(tmp_path)
    log.append("model.response", scope=SCOPE, payload=payload)
    event, = read(tmp_path)
    assert not event["replayable"] and event["gap_reason"]
    assert event["payload_ref"] is None and event["payload"] is None
    assert event["payload_sha256"]
    for path in tmp_path.rglob("*"):
        if path.is_file():
            assert b"NEVER_STORE" not in path.read_bytes()


def test_no_retention_and_unrepresentable_objects_are_explicit_gaps(tmp_path):
    log = journal(tmp_path, retain=False)
    log.append("model.request", scope=SCOPE, payload={"text": "unpublished"})
    log.append("tool.finish", scope=SCOPE, payload=b"unpublished")
    first, second = read(tmp_path)
    assert first["payload_sha256"] and first["gap_reason"]
    assert second["gap_reason"] and not second["replayable"]
    assert all(e["payload_ref"] is None and e["payload"] is None for e in (first, second))
    assert b"unpublished" not in (tmp_path / "events.jsonl").read_bytes()


def test_allowed_switches_and_ordinary_instructions_remain_replayable(tmp_path):
    text = "Basic attention. Record token counts. Load the reasoning guide when needed."
    assert not trajectory.restricted_text(text)
    assert not trajectory.restricted_field("enable_thinking")
    assert trajectory.restricted_field("X-Api-Key")
    assert trajectory.restricted_field("reasoningContent")
    log = journal(tmp_path)
    payload = {"chat_template_kwargs": {"enable_thinking": True}, "reasoning_effort": "low",
               "reasoning_content": None, "note": text}
    log.append("model.request", scope=SCOPE, payload=payload)
    assert read(tmp_path)[0]["payload"] == payload


def test_retention_requires_explicit_consent_and_lossless_projection(tmp_path):
    with pytest.raises(TrajectoryError):
        journal(tmp_path, retain="false")
    log = journal(tmp_path)
    log.append("tool.finish", scope=SCOPE, payload={1: {"secret": "NEVER_STORE"}, "1": "ok"})
    event, = read(tmp_path)
    assert event["gap_reason"] == "ambiguous_payload" and event["payload_ref"] is None
    assert not (tmp_path / "objects").exists()


def test_numeric_accounting_survives_without_details_and_rejects_bad_fields(tmp_path):
    log = journal(tmp_path, retain=False)
    metrics = {"input_tokens": 0, "cost": 0.012, "cache_hit_tokens": None}
    log.append("model.response", scope=SCOPE, payload={}, metrics=metrics)
    event, = read(tmp_path)
    assert event["metrics"] == metrics and not event["replayable"]
    for bad in ({"a": float("nan")}, {"a": float("inf")}, {"a": True},
                {"a": "NEVER_STORE"}, {"a.b": 1}, {"A": 2}):
        with pytest.raises(TrajectoryError):
            log.append("model.response", scope=SCOPE, payload={}, metrics=bad)
    with pytest.raises(TrajectoryError):
        log.append("tool.request", scope=SCOPE, payload={}, call_id="Bearer NEVER_STORE")
    assert b"NEVER_STORE" not in (tmp_path / "events.jsonl").read_bytes()
    assert log.last_seq == 1


def test_lost_index_stops_the_writer(tmp_path):
    log = journal(tmp_path)
    log.append("run.start", scope={}, payload={})
    (tmp_path / "events.jsonl").write_bytes(b"")
    with pytest.raises(TrajectoryError):
        log.append("tool.request", scope=SCOPE, payload={})
    assert log.last_seq == 1


@pytest.mark.parametrize("damage", ["partial", "missing", "gap", "version", "scope", "object", "digest"])
def test_corrupt_history_is_refused_even_if_first_event_intact(tmp_path, damage):
    log = journal(tmp_path)
    log.append("run.start", scope={}, payload={})
    log.append("model.request", scope=SCOPE, payload={"part": 1})
    last = log.append("model.response", scope=SCOPE, payload={"part": 2})
    index = tmp_path / "events.jsonl"
    lines = index.read_bytes().splitlines(keepends=True)
    if damage == "partial":
        index.write_bytes(b"".join(lines)[:-1])
    elif damage == "missing":
        index.write_bytes(b"".join(lines[:-1]))
    elif damage == "gap":
        index.write_bytes(lines[0] + lines[2])
    elif damage in ("version", "scope"):
        row = json.loads(lines[-1])
        row.update({"v": 99} if damage == "version" else {"point_id": "np2"})
        index.write_bytes(b"".join(lines[:-1]) + json.dumps(row).encode() + b"\n")
    elif damage == "object":
        (tmp_path / last["payload_ref"]).unlink()
    else:
        (tmp_path / last["payload_ref"]).write_bytes(b'{"part": 3}')
    with pytest.raises(TrajectoryError):
        next(replay(tmp_path, **RUN))


def test_uncertain_commit_poison_prevents_duplicate_side_effects(tmp_path, monkeypatch):
    log = journal(tmp_path)
    log.append("tool.request", scope=SCOPE, payload={})
    with monkeypatch.context() as monkey:
        def fail(*args):
            raise OSError("simulated head write failure")

        monkey.setattr(trajectory.os, "replace", fail)
        with pytest.raises(TrajectoryError):
            log.append("tool.finish", scope=SCOPE, payload={})
    with pytest.raises(TrajectoryError):
        log.append("tool.finish", scope=SCOPE, payload={})
    with pytest.raises(TrajectoryError):
        read(tmp_path)


def test_cli_requires_opt_in_for_one_approved_object(tmp_path, capsys):
    from scripts.replay_trajectory import main

    log = journal(tmp_path)
    log.append("model.request", scope=SCOPE, payload={"text": "synthetic"})
    log.append("model.response", scope=SCOPE, payload={"reasoning_content": "NEVER_STORE"})
    args = [str(tmp_path), "--run-id", "r1", "--paper-id", "p1"]
    assert main(args) == 0
    rows = [json.loads(row) for row in capsys.readouterr().out.splitlines()]
    assert len(rows) == 2 and all("payload" not in row for row in rows)
    with pytest.raises(SystemExit):
        main(args + ["--include-payload"])
    with pytest.raises(SystemExit):
        main(args + ["--event-id", "E1", "--point-id", "np2"])
    assert main(args + ["--event-id", "E1", "--include-payload"]) == 0
    assert json.loads(capsys.readouterr().out)["payload"] == {"text": "synthetic"}
    assert main(args + ["--event-id", "E2", "--include-payload"]) == 3
    gap = json.loads(capsys.readouterr().out)
    assert gap["gap_reason"] == "restricted_payload" and gap["payload"] is None
