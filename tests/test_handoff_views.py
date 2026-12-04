"""Offline history, commit and display replay checks for public handoffs."""

from dataclasses import replace
import json
from types import SimpleNamespace
from xml.etree import ElementTree as ET

import pytest

from backend.env import ChatMessage, ModelToolCall
from novelty_agent_framework.core.context_archive import digest
from novelty_agent_framework.core.context_handoff import render, retains_status
from novelty_agent_framework.core.context_projection_standard import Group, apply_edits, closed_groups, public_hash
from novelty_agent_framework.core.context_views import Views, restore_view
from novelty_agent_framework.core.runtime_messages import status_message
from novelty_agent_framework.core.trajectory import Trajectory, TrajectoryError


def _group(*ids):
    calls = tuple(ModelToolCall(i, "lookup", {}, raw_arguments="{}") for i in ids)
    return (ChatMessage("assistant", None, tool_calls=calls, native_ref="local"),
            *(ChatMessage("tool", '{"data":"original"}', tool_call_id=i) for i in ids))


SOURCE = (ChatMessage("system", "Policy"), ChatMessage("user", "Task"),
          *_group("a", "b"), *_group("c"), *_group("d"))
FIRST, SECOND = Group(2, 5), Group(5, 7)


def _handoff(end):
    return {"end": end, "source_sha256": digest([public_hash(m) for m in SOURCE[:end]]), "used": {"turns": 2}}


def _views(events):
    def record(kind, payload, **fields):
        events.append((kind, payload, fields))

    return Views(record)


def _commit(views, size, handoff=None, *, edits=None, groups=(), display=None, decision="allow"):
    source = SOURCE[:size]
    if display is None:
        display = render(apply_edits(views.expanded(source), edits or {}), handoff)
    prepared = SimpleNamespace(messages=display, wire_hash="wire", admission={
        "input_budget": 100, "input_tokens": 60, "decision": decision,
    })
    views.commit(source=source, prepared=prepared, edits=edits or {}, groups=groups, handoff=handoff,
                 counts={"size": size}, decisions={})
    return display


def _persist(path, events, *, retain=True):
    journal = Trajectory(path, run_id="r", paper_id="p", retain_payloads=retain)
    try:
        for kind, payload, fields in events:
            journal.append(kind, scope={"invocation_id": "i"}, payload=payload, **fields)
    finally:
        journal.close()


def _restore(path, source=SOURCE):
    return restore_view(path, run_id="r", paper_id="p", invocation_id="i", messages=source)


def test_status_must_follow_the_complete_batch_once_and_cannot_be_split():
    pair = SOURCE[:FIRST.end]
    status = status_message({"origin": "runtime", "seq": 1})
    for invalid in (
        (*pair[:-1], status, pair[-1]), (*pair, status, status), (status, *pair),
        (*pair, replace(status, content="{}")), (*pair, ChatMessage("user", "amend"), status),
    ):
        with pytest.raises(ValueError):
            closed_groups(invalid)
    source = (*pair, status)
    with pytest.raises(ValueError):
        render(source, {"end": len(pair)})
    display = render(source, {"end": len(source)})
    assert retains_status(status, display)
    assert not retains_status(status_message({"origin": "runtime", "seq": 2}), display)
    lookalike = ChatMessage("user", status.content)
    assert not retains_status(lookalike, display)
    with pytest.raises(ValueError):
        render((*pair, lookalike), {"end": len(source)})


def test_old_inline_status_keeps_its_call_layout_for_display_replay():
    pair = SOURCE[:FIRST.end]
    status = {"origin": "runtime", "seq": 7, "progress": {"step": "read"}}
    last = replace(pair[-1], content=json.dumps({"data": "original", "agent_status": status}))
    display = render((*pair[:-1], last), {"end": len(pair)})
    section = ET.fromstring(display[-1].content.removeprefix("Task\n\n"))
    bundle = json.loads(section.text)
    group, = bundle["history"]
    assert "status_change" not in group
    assert group["calls"][-1]["status_change"] == {"seq": 7, "as_of": None, "progress": status["progress"]}
    assert bundle["last_rendered_status"] == status
    assert not retains_status(last, display)


def test_restores_pre_handoff_v1_format_independently_of_current_writer(tmp_path):
    source = SOURCE[:5]
    original = [public_hash(m) for m in source]
    display = apply_edits(source, {3: "{}"})
    metadata = {
        "version": 1, "parent": None, "wire_hash": "wire",
        "source_hash": digest(original), "view_hash": digest([public_hash(m) for m in display]),
        "covered_ranges": [[2, 5]], "covered_groups": [2], "first_change": 0,
        "measurement": "exact", "input_tokens": 50, "input_budget": 70, "counts": {"turns": 1}, "decisions": {},
    }
    candidate = {**metadata, "original": original, "edits": {"3": "{}"}}
    revision = digest(candidate)
    success = {"operation_id": revision, "status": "SUCCESS"}
    _persist(tmp_path, [
        ("compress.staged", candidate, {"operation_id": revision}),
        ("compress.verified", metadata, success),
        ("compress.committed", metadata, success),
    ])
    assert _restore(tmp_path) == (tuple(replace(m, native_ref=None) for m in display), {"turns": 1})


def test_original_positions_survive_handoff_and_later_edits_and_replay(tmp_path):
    events = []
    views = _views(events)
    _commit(views, 5, edits={3: '{"data":"old"}'})
    legacy = events[-3][1]
    assert legacy["version"] == 1 and "handoff" not in legacy and "handoff_end" not in legacy
    handoff = _handoff(5)
    _commit(views, 7, handoff, edits={6: '{"data":"preview"}'})
    handoff["used"]["turns"] = 90
    views.handoff["used"]["turns"] = 91
    assert views.handoff == _handoff(5)
    assert views.covered == {2}
    assert views.expanded(SOURCE)[3].content == '{"data":"old"}'
    assert views.project(SOURCE)[2:] == views.expanded(SOURCE)[5:]

    display = _commit(views, 7, views.handoff, edits={6: '{"data":"short"}'}, groups=[SECOND])
    assert events[-4][1]["projections"] == {"6": '{"data":"preview"}'}
    assert events[-3][1]["covered_ranges"] == [[5, 7]]
    assert events[-3][1]["covered_groups"] == [2, 5]
    assert all(p["version"] == 2 and p["handoff_end"] == 5 for _, p, _ in events[-3:])
    assert views.project(SOURCE[:7]) == display
    _persist(tmp_path, events)
    # Later messages are outside the last commit. Native references stay local.
    assert _restore(tmp_path) == (tuple(replace(m, native_ref=None) for m in display), {"size": 7})
    changed = (*SOURCE[:3], replace(SOURCE[3], content="{}"), *SOURCE[4:])
    with pytest.raises(TrajectoryError):
        _restore(tmp_path, changed)
    with pytest.raises(ValueError, match="history_changed"):
        views.expanded(changed)
    with pytest.raises(ValueError, match="history_changed"):
        views.project(SOURCE[:5])


def test_failed_durable_switch_keeps_old_display_until_complete_retry(tmp_path):
    events = []
    views = _views(events)
    old = _commit(views, 5, _handoff(5))
    previous = views.head
    record = views.record

    def interrupted(kind, payload, **fields):
        if kind == "compress.committed":
            raise OSError("interrupted")
        record(kind, payload, **fields)

    views.record = interrupted
    with pytest.raises(OSError):
        _commit(views, 7, _handoff(7))
    assert views.head == previous and views.handoff == _handoff(5) and views.covered == {2}
    assert views.project(SOURCE[:5]) == old
    _persist(tmp_path / "interrupted", events)
    assert _restore(tmp_path / "interrupted") == (old, {"size": 5})

    views.record = record
    new = _commit(views, 7, _handoff(7))
    assert views.covered == {2, 5}
    assert views.project(SOURCE) == (*new, *SOURCE[7:])
    _persist(tmp_path / "retry", events)
    assert _restore(tmp_path / "retry") == (new, {"size": 7})
    _persist(tmp_path / "gaps", events, retain=False)
    with pytest.raises(TrajectoryError):
        _restore(tmp_path / "gaps")


@pytest.mark.parametrize(("handoff", "reason"), [
    (None, "rollback"), ({"end": 5}, "rollback"), ({"end": 4}, "boundary"),
    ({"end": True}, "boundary"), ({"end": 12}, "boundary"),
    ({"end": 7, "used": {}}, "rollback"), ({"end": 9, "source_sha256": "changed"}, "source_changed"),
])
def test_cannot_drop_shorten_split_or_rebind_handoff(handoff, reason):
    events = []
    views = _views(events)
    _commit(views, 7, _handoff(7))
    head = views.head
    with pytest.raises(ValueError, match=reason):
        _commit(views, 9, handoff, display=views.project(SOURCE))
    assert views.head == head and views.covered == {2, 5}


def test_freezes_handed_off_prefix_and_refuses_partial_ranges_or_unadmitted_view():
    events = []
    views = _views(events)
    _commit(views, 5, _handoff(5))
    with pytest.raises(ValueError, match="frozen"):
        _commit(views, 7, _handoff(7), edits={3: "{}"})
    with pytest.raises(ValueError, match="frozen"):
        _commit(views, 7, _handoff(7), groups=[FIRST])
    with pytest.raises(ValueError, match="coverage"):
        _commit(views, 7, views.handoff, groups=[Group(2, 4)])
    with pytest.raises(ValueError, match="candidate"):
        _commit(views, 7, views.handoff, display=views.project(SOURCE[:5]))
    with pytest.raises(ValueError, match="candidate"):
        _commit(views, 7, views.handoff, decision="reject")
    assert [k for k, _, _ in events].count("compress.committed") == 1


def test_refuses_a_renderer_that_drops_a_complete_new_group(monkeypatch):
    views = _views([])
    shortened = render(SOURCE[:5], _handoff(5))
    monkeypatch.setattr("novelty_agent_framework.core.context_views.render", lambda *_: shortened)
    with pytest.raises(ValueError, match="invalid_handoff_display"):
        _commit(views, 7, _handoff(5), display=shortened)
    assert views.head is None


@pytest.mark.parametrize("repeat", ["stage", "verification"])
def test_requires_one_matching_verification_for_the_latest_stage(tmp_path, repeat):
    events = []
    _commit(_views(events), 5, _handoff(5))
    if repeat == "stage":
        events.insert(-1, events[0])
    else:
        kind, payload, fields = events[1]
        events.insert(1, (kind, {**payload, "handoff_end": 3}, fields))
    _persist(tmp_path, events)
    with pytest.raises(TrajectoryError):
        _restore(tmp_path)


@pytest.mark.parametrize("phase", ["compress.verified", "compress.committed"])
def test_rejects_different_metadata_even_in_a_valid_journal(tmp_path, phase):
    events = []
    _commit(_views(events), 5, _handoff(5))
    _persist(tmp_path, [(k, {**p, "input_tokens": 0} if k == phase else p, f) for k, p, f in events])
    with pytest.raises(TrajectoryError):
        _restore(tmp_path)


def test_replay_recomputes_coverage_even_when_all_three_records_agree(tmp_path):
    events = []
    views = _views(events)
    _commit(views, 5, _handoff(5))
    _commit(views, 7, _handoff(7))
    # Simulate an internally consistent writer that silently forgot the first group.
    revision = digest({**events[-3][1], "covered_groups": [5]})
    events[-3:] = [(k, {**p, "covered_groups": [5]}, {**f, "operation_id": revision})
                   for k, p, f in events[-3:]]
    _persist(tmp_path, events)
    with pytest.raises(TrajectoryError):
        _restore(tmp_path)
