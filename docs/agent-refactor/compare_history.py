"""Offline mechanism check for section 12. No deployment settings are changed.

From the root run with PYTHONPATH=tests:backend/src:. and dotenv disabled.
One synthetic window unit is one serialized Chat body byte. No provider tokens inferred.
"""

import asyncio
from dataclasses import asdict, replace
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import socket

import pytest

import test_standard_compression as fixture
import test_public_context_handoff as public
from backend.env import ChatMessage, ContextTokenMeasurement, OpenAICompatibleChatClient
from novelty_agent_framework.config.context_options import CompressionOptions
from novelty_agent_framework.core import standard_compression as production
from novelty_agent_framework.core.context_archive import digest
from novelty_agent_framework.core.context_projection_standard import closed_groups, public_hash, summary_input
from novelty_agent_framework.core.standard_loop import CallRecord, ContextBlocked, LoopState
from novelty_agent_framework.schemas.research import ResearcherToolObservation


TASK = (fixture.TASK[0], ChatMessage("user", "Find Kestrel results. Keep limitations and failures."))
CONDITIONS = ("Only offline.", "No streaming evidence.")


def encode(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":")).encode()


def request_bytes(body):
    return json.dumps(body, ensure_ascii=False, allow_nan=False).encode()


def fact(n, numbered):
    label = str(n) if numbered else "ABC"[n-1]
    return f"Kestrel uses variant {label}."


def source(n, numbered):
    body = " ".join(["Ordinary discovery prose."] * (110 if n < 3 else 170)
                    + [fact(n, numbered), *CONDITIONS])
    call, result = fixture._group(n, body=body)
    action, = call.tool_calls
    call = replace(call, tool_calls=(replace(action, raw_arguments="{}"),))
    view = json.loads(result.content)
    view["cost"]["read_chars"] = 0
    view["data"].update(next_ref=f"K{n}", receipts=[f"C{n}"], sha256=hashlib.sha256(body.encode()).hexdigest())
    return call, replace(result, content=encode(view).decode())


def state(scope, n, numbered):
    messages, records = list(TASK), []
    for i in range(1, n + 1):
        pair = source(i, numbered)
        messages.extend(pair)
        call, = pair[0].tool_calls
        view = json.loads(pair[1].content)
        observation = ResearcherToolObservation(tool_name=call.name, succeeded=True, payload=view["data"])
        records.append(CallRecord(call, {}, observation, view, True, request_id=f"request-{i}"))
    return LoopState(scope, tuple(messages), fixture.LIMIT, records=tuple(records),
                     turns_used=n, tool_counts={"database_search": n})


def independent_prompt(messages, groups, slots):
    # Fixture intervention only. Same required sentence indices and budget.
    system, user = summary_input(messages, groups, slots)
    data = json.loads(user.content)
    data.update(task=[], history=[])
    return system, replace(user, content=encode(data).decode())


def response(request, calls):
    body = json.loads(request.data)
    assert not body.get("tools")
    prompt = json.loads(body["messages"][1]["content"])
    keep = {}
    for slot in prompt["sources"]:
        # Planted diagnostic. Keep mandated conditions and literal task matches.
        selected = set(slot["required"])
        if "Kestrel" in " ".join(prompt["task"]):
            selected.update(i for i, s in enumerate(slot["parts"]) if "Kestrel" in s)
        keep[slot["id"]] = sorted(selected)
    text = encode(keep).decode()
    assert len(text.encode()) <= body["max_tokens"]
    assert request.data == request_bytes(body)
    calls.append({"sources": len(keep), "with_task": bool(prompt["task"]), "input_bytes": len(request.data),
                  "output_text_bytes": len(text.encode())})
    return fixture.Response({"model": body["model"], "choices": [
        {"finish_reason": "stop", "message": {"role": "assistant", "content": text}}
    ]})


def verify(messages, original, archive, numbered):
    assert closed_groups(messages) == closed_groups(original)
    assert messages[:2] == original[:2] and messages[-2:] == original[-2:]
    targets, restored, reads = 0, 0, 0
    for n in (1, 2):
        i = 2 * n
        assert messages[i] == original[i]
        before = json.loads(original[i + 1].content)
        after = json.loads(messages[i + 1].content)
        body = after["data"]["abstract"]
        if isinstance(body, str):
            assert after == before
            visible = body
        else:
            first = archive.read(body["archive_ref"], char_start=0, max_chars=32)
            tail = archive.read(body["archive_ref"], char_start=first["next_char_start"], max_chars=9999)
            reads += 2
            assert first["sha256"] == tail["sha256"] and tail["next_char_start"] is None
            assert json.loads(first["text"] + tail["text"]) == before
            visible = " ".join(item["text"] for item in body["excerpts"])
            after["data"]["abstract"] = before["data"]["abstract"]
            assert after == before  # version, next address, receipt, status, limits and warning
            restored += 1
        assert all(c in visible for c in CONDITIONS)
        targets += int(fact(n, numbered) in visible)
    return {"visible_target_facts": targets, "visible_conditions": 4, "restored": restored, "page_reads": reads}


def exercise(mode, budget, numbered, patch):
    scope = {"point": "P7", "attempt": 2}
    events, calls = [], []
    registry = fixture.Catalog(scope)
    options = replace(fixture.OPTIONS, tools=registry.definitions(), standard_admission=True)
    cfg = CompressionOptions(enabled=True, high_water=.80, target=.50, keep_recent=1, margin_tokens=0,
                             summary_tokens=256, max_summary_calls=0 if mode == "ingress_only" else 2)
    compressor = production.Compressor(cfg, registry=registry, scope=scope,
                                       record=lambda kind, data, **kw: events.append((kind, data, kw)))
    if mode in {"independent", "one_with_task"}:
        patch.setattr(compressor, "_batch", lambda messages, groups, admission: groups[:1])
    if mode == "independent":
        patch.setattr(production, "summary_input", independent_prompt)
    patch.setattr("urllib.request.urlopen", lambda request, **kw: response(request, calls))
    profile = fixture.with_chat(replace(fixture.profile(), context_window=budget + options.max_tokens))
    client = OpenAICompatibleChatClient(
        profile, token_counter=lambda b: ContextTokenMeasurement(len(request_bytes(b)), "fixture_bytes"),
    )

    def project(s):
        prepared = asyncio.run(compressor(s, s.messages, options, client))
        body = request_bytes(client._snapshot_payload(prepared.messages, options))
        assert prepared.has_tools
        assert hashlib.sha256(body).hexdigest() == prepared.wire_hash
        assert len(body) == prepared.admission["input_tokens"]
        # Only exercise the local projection and admission callback. No decision response.
        prepared.on_admitted(prepared.admission)
        return prepared

    try:
        for n in (1, 2):
            previous = state(scope, n, numbered)
            assert project(previous).messages == previous.messages and not calls
        parent = compressor.views.head
        current = state(scope, 3, numbered)
        before = client.prepare_request(current.messages, options=options)
        result = {"mode": mode, "numbered": numbered, "budget": budget, "source": before.wire_hash,
                  "initial_bytes": before.admission["input_tokens"], "summary_calls": calls}
        try:
            proposed = project(current)
        except ContextBlocked as exc:
            handoff, = [(data, kw) for kind, data, kw in events if kind == "compress.handoff"]
            info, fields = handoff
            assert fields["status"] == "partial" and info["requires_revalidation"] and not info["resume_automatically"]
            assert info["parent"] == parent == compressor.views.head
            assert info["counts"]["tool_counts"] == {"database_search": 3}
            assert [o["request_id"] for o in info["observations"]] == [r.request_id for r in current.records]
            assert [p["role"] for p in info["task_and_feedback"]] == ["system", "user"]
            assert [p["sha256"] for p in info["task_and_feedback"]] == [public_hash(m) for m in TASK]
            assert [o["projection_sha256"] for o in info["observations"]] == [digest(r.view) for r in current.records]
            assert info["reason"] == str(exc) and info["binding"] == compressor.binding
            assert info["limits"] == asdict(fixture.LIMIT) and info["counts"]["turns_used"] == 3
            for entry, record in zip(info["observations"], current.records, strict=True):
                assert entry["call_id_sha256"] == digest(record.call.id) and entry["tool"] == record.call.name
                assert entry["status"] == record.view["status"] and entry["dispatched"] and not entry["unreconciled"]
            assert current.messages == state(scope, 3, numbered).messages
            result.update(outcome="handoff_stop", reason=str(exc), final_bytes=None,
                          indexed_observations=len(info["observations"]))
        else:
            assert proposed.admission["decision"] == "allow" and proposed.admission["input_budget"] == budget
            result.update(outcome="admitted", final_bytes=proposed.admission["input_tokens"],
                          **verify(proposed.messages, current.messages, compressor.archive, numbered))
        return result
    finally:
        compressor.close()


def public_boundary(mode, patch):
    """Use the real loop, including Chat serialization and debits, with an in-memory transport."""
    status_bar = public.StatusBar
    patch.setattr(public, "StatusBar", lambda *a, **kw: status_bar(
        *a, **kw, clock=lambda: datetime(2026, 12, 4, tzinfo=timezone.utc), monotonic=lambda: 0.0,
    ))
    steps = [public.read_turn(i) for i in range(1, 7)]
    if mode == "provider":
        steps.append("refused")
    steps.append(public.DONE)
    budget = 50000 if mode == "provider" else 9500
    result, sent, measured = public.exercise(
        patch, steps, budget=budget, timeout_seconds=None, verified=mode != "unverified",
    )
    assert result.state.tool_counts == {"read": 6}
    assert result.state.turns_used == len(sent)
    if mode == "provider":
        before = sent[-2]
    else:
        before, = [body for body, size in measured if size > budget]
        assert before not in sent
    messages = before["messages"]
    assert [m["role"] for m in messages] == ["system", "user"] + ["assistant", "tool", "user"] * 6
    tools = [m for m in messages if m["role"] == "tool"]
    for seq, message in enumerate(messages[4::3], 1):
        envelope = json.loads(message["content"])
        assert envelope["source"] == "agent_status" and envelope["origin"] == "runtime"
        assert envelope["user_amendment"] is False and envelope["grants_authority"] is False
        assert envelope["agent_status"]["calls"]["executed"] == seq
    assert all("agent_status" not in json.loads(tool["content"]) for tool in tools)
    after = None
    if mode == "unverified":
        assert result.status == "partial" and result.reason == "model.context_limit" and len(sent) == 6
    else:
        assert result.status == "completed" and len(sent) == len(steps)
        bundle = public.packet(sent[-1])
        assert bundle["last_rendered_status"]["calls"]["executed"] == 6
        checkpoint = bundle["checkpoint"]
        limits, used = checkpoint["limits"], checkpoint["used"]
        assert limits["max_turns"] - used["turns_used"] == 1
        assert limits["max_tool_calls"] - sum(used["tool_counts"].values()) == 6
        refused = hashlib.sha256(request_bytes(before)).hexdigest() if mode == "provider" else None
        assert checkpoint["refused_chat_sha256"] == refused
        calls = [c for group in bundle["history"] for c in group["calls"]]
        assert [c["id"] for c in calls] == [f"r{i}" for i in range(1, 7)]
        for call, tool in zip(calls, tools, strict=True):
            assert call["id"] == tool["tool_call_id"]
            assert call["result"] == json.loads(tool["content"])
        after = len(request_bytes(sent[-1]))
        assert after < len(request_bytes(before)) and after <= budget
    return {"case": mode, "budget": budget, "outcome": result.status, "reason": result.reason,
            "original_bytes": len(request_bytes(before)), "rebuilt_bytes": after,
            "mock_chat_dispatches": len(sent), "tool_dispatches": result.state.tool_calls_used}


def fingerprints():
    root = Path(__file__).resolve().parents[2]
    core = root / "backend/src/novelty_agent_framework/core"
    paths = [Path(__file__).resolve(), root / "tests/test_standard_compression.py",
             root / "tests/test_public_context_handoff.py", root / "tests/test_standard_loop.py",
             root / "tests/test_context_admission.py", root / "tests/standard_chat_fixture.py",
             root / "backend/env/model_client.py", *(core / name for name in (
                 "standard_compression.py", "context_projection_standard.py", "context_archive.py", "context_views.py",
                 "context_handoff.py", "standard_loop.py", "standard_status.py", "runtime_messages.py",
             ))]
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def run():
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")

    def forbidden(*args, **kwargs):
        raise RuntimeError("Offline fixture")

    files, rows = fingerprints(), []
    for numbered in (True, False):
        for budget in (15000, 12000):
            comparison = []
            for mode in ("ingress_only", "independent", "one_with_task", "task_batch"):
                with pytest.MonkeyPatch.context() as patch:
                    patch.setattr(socket, "getaddrinfo", forbidden)
                    patch.setattr(socket.socket, "connect", forbidden)
                    comparison.append(exercise(mode, budget, numbered, patch))
            assert len({r["source"] for r in comparison}) == 1
            plain, individual, one, batch = comparison
            assert plain["outcome"] == ("admitted" if budget == 15000 else "handoff_stop")
            assert not plain["summary_calls"]
            if plain["outcome"] == "admitted":
                assert plain["visible_target_facts"] == 2 and plain["initial_bytes"] == plain["final_bytes"]
            else:
                assert plain["reason"] == "model.context_limit" and plain["initial_bytes"] > budget
            assert [[c["sources"] for c in r["summary_calls"]] for r in comparison[1:]] == [[1, 1], [1, 1], [2]]
            assert all(c["with_task"] == (r is not individual) for r in comparison for c in r["summary_calls"])
            assert all(r["restored"] == 2 and r["page_reads"] == 4 for r in comparison[1:])
            assert individual["visible_target_facts"] == (2 if numbered else 0)
            assert one["visible_target_facts"] == batch["visible_target_facts"] == 2
            rows.extend(comparison)
    boundary = []
    for mode in ("unverified", "local", "provider"):
        with pytest.MonkeyPatch.context() as patch:
            patch.setattr(socket, "getaddrinfo", forbidden)
            patch.setattr(socket.socket, "connect", forbidden)
            boundary.append(public_boundary(mode, patch))
    assert fingerprints() == files
    return {
        "kind": "synthetic",
        "scope": "Rows simulate projection and admission only. Public boundary cases use the loop with mock Chat.",
        "unit": "serialized Chat body bytes for inputs, UTF-8 text bytes for summary outputs",
        "provider_tokens": None, "provider_cost": None, "files": files, "rows": rows, "public_boundary": boundary,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
