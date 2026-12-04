"""Single-variable diagnostics on synthetic inputs. No live clients, labels or release decisions."""

from __future__ import annotations

import argparse
from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
import socket
import sys
from xml.etree import ElementTree as ET

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "backend/src"), str(ROOT)]

import test_agent_legacy_replay as legacy
import test_chat_history as chat
import test_evidence_card_builder as cards
import test_standard_compression as compression
import test_standard_evidence as evidence
import test_standard_research as research
import test_standard_status as status
from novelty_agent_framework.core.standard_prompts import SkillRequest
from novelty_agent_framework.core.runtime_messages import RuntimeStatusMessage
from novelty_agent_framework.experiments.agent_study import COMPARISONS, digest
from novelty_agent_framework.workflows import standard_research


def _prompt_variant(patch, mode):
    """Only the test harness can prepend a full manual or alter the optional catalog."""
    freeze = standard_research.freeze_standard_prompt

    def variant(role, registry, *args, **kw):
        allowed = [] if mode == "none" else ["database-research"]
        frozen = freeze(role, registry, *args, allowed_skills=allowed, **kw)
        if mode != "full":
            return frozen
        loader = registry.get("load_skill")
        main = loader._read(SkillRequest(name=allowed[0]))
        bodies = [main["body"], *(loader._read(SkillRequest(name=allowed[0], resource=key))["body"]
                                   for key in main["links"])]
        system = "\n\n".join([frozen.system, *bodies])
        manifest = {**frozen.manifest, "system_sha256": sha256(system.encode()).hexdigest(),
                    "fixture_manual": "full"}
        return replace(frozen, system=system, _manifest=json.dumps(manifest, sort_keys=True))

    patch.setattr(standard_research, "freeze_standard_prompt", variant)


def research_case(directory, *, turns, restricted=False, manual=None):
    """A deterministic chooser prefers the target. The restricted menu requires the distractor first."""
    target, distractor = legacy.CASE["materials"]
    original = legacy.Search.search

    def search(self, query, *, limit):
        target_hit, = original(self, query, limit=1)
        distractor_hit, = original(self, 'all:"event mechanism"', limit=1)
        return [distractor_hit, target_hit][:limit]

    candidates, actions, reads = {}, [], []
    span = receipt = None

    def decide(turn, wire):
        nonlocal span, receipt
        if turn > 1:
            view = json.loads(wire["messages"][-1]["content"])
            assert view["status"] == "ok", view
            data = view["data"]
            if actions[-1] == "search":
                candidates.update({r["title"]: r["source_record_id"] for r in data["results"]})
                assert set(candidates) == {target["title"], distractor["title"]}
            elif actions[-1] == "target":
                span = data["spans"][0]["span_ref"]
            elif actions[-1] == "submit":
                receipt = data["receipt_id"]
            elif actions[-1] == "load":
                loaded = data["payload"]
                assert loaded["body"] and loaded["name"] == "database-research"

        def tool(action, name, args):
            actions.append(action)
            return [research.call(name, args, action)]

        system = wire["messages"][0]["content"]
        if (manual is not None and "load" not in actions and "<available_skills>" in system
                and "# 学术文献比较" not in system):
            return tool("load", "load_skill", {"name": "database-research"})
        if not candidates:
            return tool("search", "database_search", {"source_id": "arxiv"})
        if span is None:
            label = "distractor" if restricted and not reads else "target"
            material = distractor if label == "distractor" else target
            reads.append(label)
            return tool(label, "reader", {"candidate": {
                "source_record_id": candidates[material["title"]], "part": "abstract",
            }})
        if not receipt:
            card = legacy.read(legacy.FIXTURE / "replay.json")["calls"][9]["reply"]["card"]
            card["quote_selections"] = [{"span_ref": span, "interpretation": "Same mechanism", "confidence": .9}]
            return tool("submit", "submit_evidence", {"card": card})
        actions.append("close")
        return research.end(receipt)

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(legacy.Search, "search", search)
        _prompt_variant(patch, manual or "on_demand")
        role = research.researcher(directory, patch, harness={"max_turns": turns})
        result, sent = research.run(patch, role, decide)
    assert len(result.search_executions) == 3
    assert all(msg["tools"] == sent[0]["tools"] for msg in sent)
    assert len(result.read_results) == len(reads)
    assert all(e.quote == target["abstract"] for e in result.evidence)
    return {
        "turn_limit": turns, "path": actions, "model_dispatches": len(sent),
        "tools_sha256": digest(sent[0]["tools"]),
        "first_system_chars": len(sent[0]["messages"][0]["content"]),
        "system_sha256": digest(sent[0]["messages"][0]["content"]),
        "status": result.status, "failure_codes": [x.code.value for x in result.execution_failures],
        "read_chars": sum(len(r.text) for r in result.read_results), "distractor_reads": reads.count("distractor"),
        "cards": len(result.evidence_cards), "verified_close": bool(result.card_generation_audit[-1].get("close_verified")),
        "cost": None,
    }


def quotation_cases(directory):
    # Bind only intervals actually issued by the standard Reader ledger. Both
    # arms use the same Builder, semantic draft, original bytes and read scope.
    store = cards.prepare_store(directory)
    manifest = store.load_manifest("paper-1")
    text = "Unique   – offline.\n\n" + evidence.TEXT
    artifact, other = manifest.artifacts
    store.write_document("paper-1", work_id=artifact.work_id, artifact_id=artifact.artifact_id,
                         extension="txt", content=text)
    updated = artifact.model_copy(update={"sha256": sha256(text.encode()).hexdigest()})
    store.persist_manifest("paper-1", manifest.model_copy(update={"artifacts": [updated, other]}))
    builder = cards.EvidenceCardBuilder(store)
    request = cards.scope().model_copy(update={
        "target_identity": evidence.TargetPaperIdentity(title="Distinct synthetic target"),
    })
    original = evidence.read(builder)
    rows = []
    for name, target, copy in (
        ("unique", 0, "Unique   – offline."),
        ("repeated_first", text.index(evidence.QUOTE), evidence.QUOTE),
        ("repeated_last", text.rindex(evidence.QUOTE), evidence.QUOTE),
        ("copy_typography_changed", 0, "Unique - offline."),
        ("copy_word_changed", 0, "Unique   – online."),
        ("no_selection", None, None),
    ):
        row = {"case": name, "intended_start": target}
        ledger = evidence.EvidenceLedger(builder, request)
        spans = ledger.issue_spans(original, source_record_id="src_a")
        intended_end = None
        if target is not None:
            issued, = [s for s in spans if s["start"] == target]
            intended_end = issued["end"]
            submission = evidence.submit(issued["span_ref"])
            receipt = ledger.submit(submission)
            settled = ledger.close(evidence.close(receipt["receipt_id"]))
            assert settled.evidence[0].provenance["span_ref"] == issued["span_ref"]
            # Translate only the address into copied text. Keep all semantic
            # fields identical, including the interpretation and confidence.
            card = dict(submission["card"])
            quote, = card.pop("quote_selections")
            draft = cards.finish(cards.EvidenceCardDraft(**card, quotes=[{
                "quote": copy, "interpretation": quote["interpretation"], "confidence": quote["confidence"],
            }]))
        else:
            close = evidence.close()
            settled = ledger.close(close)
            draft = cards.ResearchFinishDraft(cards=[], no_evidence_reason=close["no_evidence_reason"])
        copied = builder.build(draft, scope=request, read_results=[original])
        for mode, items in (("span", settled.evidence), ("copy", copied.evidence)):
            located = items[0] if items else None
            start = located.locator.char_start if located else None
            end = located.locator.char_end if located else None
            row[mode] = {"start": start, "end": end,
                         "matched_intent": start == target and end == intended_end if target is not None else None,
                         "verbatim": located.quote == text[start:end] if located else None,
                         "rejections": [r.code for r in copied.rejections] if mode == "copy" else []}
        rows.append(row)
    return {"material_sha256": updated.sha256, "rows": rows}


def _omit(snapshot, mode):
    # Change only the projected copy, after all owner checks and debits.
    remaining = snapshot["remaining"]
    if mode == "without_time":
        del snapshot["as_of"], snapshot["elapsed_ms"], remaining["seconds"]
        remaining.pop("run_seconds", None)
        for item in snapshot["plan"]["items"]:
            del item["created_at"], item["updated_at"]
    elif mode == "without_counts":
        del snapshot["calls"], snapshot["reservations"]
        snapshot["remaining"] = {k: v for k, v in remaining.items() if k in {"seconds", "run_seconds"}}
    elif mode == "without_todo":
        snapshot["plan"] = {"objective_ref": snapshot["plan"]["objective_ref"]}
    elif mode == "without_errors" and snapshot["error"]:
        snapshot["error"] = {"code": snapshot["error"]["code"]}
    elif mode == "without_environment":
        del snapshot["tools"], snapshot["progress"]["environment"]


def _status_view(message, mode):
    if message.role != "user":
        return message, None
    text = message.content or ""
    if not isinstance(message, RuntimeStatusMessage):
        root = ET.fromstring(text)
        node = root.find("agent_status")
        if node is None:
            return message, None
        assert node.attrib["origin"] == "runtime"
        data = json.loads(node.text)
        _omit(data, mode)
        if mode == "without_time":
            del node.attrib["as_of"]
        node.text = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        text = ET.tostring(root, encoding="unicode")
    else:
        payload = json.loads(text)
        data = payload["agent_status"]
        assert payload == {
            "source": "agent_status", "origin": "runtime", "user_amendment": False,
            "grants_authority": False, "agent_status": data,
        }
        assert payload["user_amendment"] is payload["grants_authority"] is False
        _omit(data, mode)
        text = json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return replace(message, content=text), data["seq"]


def status_case(directory, mode):
    """Three views from the same read denial and subsequent successful dispatch."""
    directory.mkdir(parents=True)
    board = status.TodoList(invocation_id="i", path=directory / "plan.db", clock=lambda: status.NOW)
    board.apply(status.RewriteTodo(expected_rev=0, items=[status.ITEM]), call_id="plan")
    counter = iter(range(4))
    bar = status.status(
        mode if mode in {"off", "replace"} else "append", todos=board, allow_replace=mode == "replace",
        clock=lambda: status.NOW, monotonic=lambda: next(counter),
        facts=lambda _: {"environment": "offline abstracts only"},
    )
    denied = status.receipt("denied", "denied", query="A",
                            issue={"code": "SCOPE", "message": "Source not in this task"})
    success = status.receipt("read", "ok", query="B", chars=4)
    history, rows, previous, groups = status.START, [], (), ()
    for step in range(3):
        charges = int(step == 2)
        state = status.LoopState("P/T", history, status.LIMITS, records=(denied, success)[:step],
                                 turns_used=step, tool_counts={"read": charges}, read_chars=4 * charges)
        history = bar.prepare(state, seconds_left=10 - step, tools=("read",))
        assert tuple(m for m in history if m.role in {"assistant", "tool"}) == groups
        projected, sequences = zip(*(_status_view(m, mode) for m in history))
        prefix = next((i for i, (a, b) in enumerate(zip(previous, projected)) if a != b),
                      min(len(previous), len(projected)))
        rows.append({"content_chars": sum(len(m.content or "") for m in projected),
                     "roles": [m.role for m in projected], "unchanged_prefix_messages": prefix,
                     "visible_status": [s for s in sequences if s is not None]})
        previous = projected
        if step < 2:
            receipt = (denied, success)[step]
            group = (status.ChatMessage("assistant", None, tool_calls=(receipt.call,)),
                     status.ChatMessage("tool", json.dumps(receipt.view, sort_keys=True, separators=(",", ":")),
                                        tool_call_id=receipt.call.id))
            groups += group
            history += group
    return {"views": rows, "owner_dispatches": state.tool_counts["read"], "owner_chars": state.read_chars}


def threshold_case(high, before, *, invalid=False, summary_cap=1):
    """Exercise the real compressor with a controlled count and synthetic summary response."""
    with pytest.MonkeyPatch.context() as patch:
        calls = compression._summaries(patch, invalid=invalid)
        project, _, archive, _ = compression._fixture(
            count=compression._counter(before), high_water=high, max_summary_calls=summary_cap,
        )
        first = (*compression.TASK, *compression._group(1))
        project(first)
        original = (*first, *compression._group(2))
        prepared = project(original)
    messages = prepared.messages
    assert compression.closed_groups(messages) == compression.closed_groups(original)
    assert messages[-2:] == original[-2:]
    restored = None
    retained = len(compression.BODY)
    if messages != original:
        data = json.loads(messages[3].content)["data"]
        assert data["receipts"] == ["C7"] and data["next_ref"] == "K7"
        summary = data["abstract"]
        assert [x["text"] for x in summary["excerpts"]] == ["Only offline.", "No streaming evidence."]
        retained = sum(len(x["text"]) for x in summary["excerpts"])
        ref = summary["archive_ref"]
        head = archive.read(ref, char_start=0, max_chars=32)
        tail = archive.read(ref, char_start=head["next_char_start"], max_chars=9999)
        restored = json.loads(head["text"] + tail["text"])["data"]["abstract"] == compression.BODY
        assert restored and tail["next_char_start"] is None and tail["sha256"] == head["sha256"]
    return {"high_water": high, "input_budget": prepared.admission["input_budget"],
            "fixture_count": before, "invalid_summary": invalid, "summary_requests": len(calls),
            "changed": messages != original, "restored": restored,
            "original_material_chars": len(compression.BODY), "retained_material_chars": retained,
            "cost": None}


def history_checks():
    """The public Chat fixture can exercise a continuation, but has no authorized thinking arm."""
    with pytest.MonkeyPatch.context() as patch:
        result, wire, _, count = chat.exercise(patch, [
            chat.response(chat.VISIBLE),
            chat.response({"role": "assistant", "content": '{"ok":true}'}),
        ])
        assert result.status == "completed" and wire[1]["messages"][1] == chat.VISIBLE
        public = {"model_dispatches": len(wire), "reads": count, "status": result.status}
    blocked = {}
    for name, options in (
        ("thinking", {"options": chat.ModelCallOptions(extra_body={"thinking": "enabled"})}),
        ("signed_history", {"chat": {"history_rule": "signed"}}),
    ):
        with pytest.MonkeyPatch.context() as patch:
            result, wire, _, count = chat.exercise(patch, [], **options)
            assert result.reason == "handoff_required" and not wire and not count
            blocked[name] = {"model_dispatches": len(wire), "reason": result.reason}
    return {"public": public, "refusal_checks_only": blocked}


def _sources():
    package = ROOT / "backend/src/novelty_agent_framework"
    paths = [Path(__file__), legacy.FIXTURE / "input.json", legacy.FIXTURE / "replay.json",
             *(Path(m.__file__) for m in (legacy, chat, cards, compression, evidence, research, status)),
             *(package / f"core/{name}.py" for name in (
                 "standard_prompts", "standard_evidence", "standard_loop", "standard_status", "runtime_messages",
                 "standard_compression", "context_projection_standard")),
             package / "workflows/standard_research.py", package / "tools/evidence_card_builder.py",
             ROOT / "backend/env/chat_history.py",
             *sorted((package / "skills/standard/database_research").rglob("*.md"))]
    return {p.resolve().relative_to(ROOT).as_posix(): sha256(p.read_bytes()).hexdigest() for p in paths}


def run_all(directory: Path):
    if not __debug__:
        raise ValueError("fixture verification requires assertions")
    directory.mkdir(parents=True, exist_ok=False)
    sources = _sources()

    def offline(*args, **kwargs):
        raise AssertionError("the synthetic fixture has no network access")

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(socket, "getaddrinfo", offline)
        patch.setattr(socket.socket, "connect", offline)
        patch.setattr(socket.socket, "connect_ex", offline)
        results = {
            "kind": "synthetic", "scope": "component diagnostics only", "sources": sources,
            "actions": {
                str(turns): {
                    arm: research_case(directory / f"actions-{turns}-{arm}", turns=turns,
                                       restricted=arm == "restricted_actions")
                    for arm in COMPARISONS["actions"]
                } for turns in (4, 5)
            },
            "quotation_offline": quotation_cases(directory / "quote"),
            "skill": {mode: research_case(directory / f"skill-{mode}", turns=5, manual=mode)
                      for mode in COMPARISONS["skill"]},
            "status_projection": {mode: status_case(directory / f"status-{mode}", mode)
                                  for mode in COMPARISONS["status"]},
            "threshold": [threshold_case(high, before) for high in (.70, .80, .90)
                          for before in (55, 56, 63, 64, 71, 72)],
            "summary_call_cap": {str(cap): threshold_case(.80, 64, summary_cap=cap) for cap in (0, 1)},
            "invalid_summary": threshold_case(.80, 64, invalid=True),
            "history_protocol": history_checks(),
            "not_measured": ["thinking_quality", "native_private_continuation", "task_batch_vs_handoff",
                             "api_edit", "live_cache", "live_cost", "human_quality"],
        }
    if _sources() != sources:
        raise ValueError("fixture or implementation changed during evaluation")
    (directory / "observations.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2) + "\n", encoding="utf-8",
    )
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("new_directory", type=Path)
    args = parser.parse_args()
    run_all(args.new_directory)
