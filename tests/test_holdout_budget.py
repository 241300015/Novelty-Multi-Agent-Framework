"""Intercept every transport. All usage, failures and ledger files are synthetic."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextvars import copy_context
from dataclasses import replace
from io import BytesIO
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import threading
import time
from urllib.error import HTTPError
import urllib.request

import pytest

from backend.env import (
    ChatMessage, ImageContentPart, ModelCallBudgetExceeded, ModelCallOptions, ModelClientError, ModelProfile,
    OpenAICompatibleChatClient, reset_model_call_observer, set_model_call_observer,
)
from backend.env.holdout_budget import (
    guard_holdout_budget, initialize, minimum_reservation_usd, require_reserved, summary,
)
from test_context_admission import Response


PROFILE = ModelProfile(alias="fixture", model="gpt-6-luna", api_key="synthetic",
                       base_url="https://api.openai.com/v1", context_window=1_050_000)
TASK = [ChatMessage("user", "private paper text")]
OPTS = ModelCallOptions(max_tokens=100)


def answer(i=1000, o=20, read=300, write=200):
    return {"model": PROFILE.model, "service_tier": "default",
            "usage": {"prompt_tokens": i, "completion_tokens": o, "total_tokens": i + o,
                      "prompt_tokens_details": {"cached_tokens": read, "cache_write_tokens": write}},
            "choices": [{"message": {"role": "assistant", "content": "{}"}, "finish_reason": "stop"}]}


@pytest.fixture
def ledger(tmp_path, monkeypatch):
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **kw: pytest.fail("unexpected dispatch"))
    path = tmp_path / "shared budget.sqlite"
    initial = initialize(path)
    assert initial["microdollar_rounding_usd"] == "0.000000960"
    assert initial["available_usd"] == "18.087149000"
    return path


def call(profile=PROFILE, *, options=OPTS, messages=TASK):
    return OpenAICompatibleChatClient(profile).complete(messages, options=options)


def rows(path):
    with sqlite3.connect(path) as db:
        return db.execute("SELECT run_id,call_id,state,reserved,wire_sha256 FROM calls ORDER BY rowid").fetchall()


def test_opening_policy_is_exclusive_and_never_recreated(ledger):
    with pytest.raises(FileExistsError):
        initialize(ledger)
    absent = ledger.with_name("missing.sqlite")
    with pytest.raises(ModelCallBudgetExceeded):
        with guard_holdout_budget(absent, run_id="x"):
            pytest.fail("missing ledger was created")
    assert not absent.exists()
    with pytest.raises(ModelCallBudgetExceeded, match="wrong registered ledger"):
        with guard_holdout_budget(ledger, run_id="arm", ledger_id="different"):
            pytest.fail("accepted another registration")
    with sqlite3.connect(ledger) as db:
        db.execute("UPDATE policy SET cap=cap+1")
    with pytest.raises(ModelCallBudgetExceeded, match="wrong ledger"):
        summary(ledger)


def test_first_call_requirement_uses_the_transport_reservation(ledger, monkeypatch):
    assert minimum_reservation_usd() == "0.525000250"
    assert minimum_reservation_usd(None) == "0.787500000"
    assert minimum_reservation_usd(4096) == "0.526024000"
    for invalid in (0, True, -1, 1_050_001):
        with pytest.raises(ModelCallBudgetExceeded):
            minimum_reservation_usd(invalid)

    def send(request, **kw):
        assert summary(ledger)["held_usd"] == minimum_reservation_usd(4096)
        return Response(answer())

    monkeypatch.setattr(urllib.request, "urlopen", send)
    with guard_holdout_budget(ledger, run_id="arm"):
        call(options=replace(OPTS, max_tokens=4096))


def test_serial_arms_share_one_total_and_do_not_change_ordinary_calls(ledger, monkeypatch):
    import hashlib

    sent = []

    def send(request, **kw):
        sent.append(json.loads(request.data))
        if len(sent) <= 2:
            before = summary(ledger)
            assert before["pending"] == 1 and before["held_usd"] == "0.525025000"
            assert rows(ledger)[-1][-1] == hashlib.sha256(request.data).hexdigest()
            assert sent[-1]["service_tier"] == "default"
        return Response(answer())

    monkeypatch.setattr(urllib.request, "urlopen", send)
    for arm in ("same-material", "live"):
        with guard_holdout_budget(ledger, run_id=arm):
            call()
    call()
    assert "service_tier" not in sent[-1]
    result = summary(ledger, run_id="live")
    assert result["settled"] == 2 and result["run"]["settled"] == 1
    assert result["charged_usd"] == "0.000226000"
    assert result["measured_30m_usd"] == "0.000176000"
    assert result["held_usd"] == "0.000000000"
    assert result["available_usd"] == "18.086923000"
    assert b"private paper text" not in ledger.read_bytes() and b"synthetic" not in ledger.read_bytes()


@pytest.mark.parametrize("n,expected", [(272_000, "0.027213000"), (272_001, "0.054421200")])
def test_long_input_threshold_prices_the_entire_call(ledger, monkeypatch, n, expected):
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: Response(answer(n)))
    with guard_holdout_budget(ledger, run_id="arm"):
        call()
    assert summary(ledger)["charged_usd"] == expected


def test_each_attempt_is_reserved_including_failures_and_async_work(ledger, monkeypatch):
    replies = iter([HTTPError("", 503, "unavailable", {}, BytesIO()),
                    Response(answer()), Response({"model": PROFILE.model, "service_tier": "default",
                                                 "usage": answer()["usage"]})])

    def send(*args, **kw):
        item = next(replies)
        if isinstance(item, Exception):
            raise item
        return item

    monkeypatch.setattr(urllib.request, "urlopen", send)
    with guard_holdout_budget(ledger, run_id="arm"):
        with pytest.raises(ModelClientError):
            call()
        asyncio.run(OpenAICompatibleChatClient(PROFILE).acomplete(TASK, options=OPTS))
        # A usage-bearing response is chargeable even if its assistant envelope is invalid.
        with pytest.raises(ModelClientError):
            call()
    assert [r[2] for r in rows(ledger)] == ["unknown", "settled", "settled"]
    assert len({r[1] for r in rows(ledger)}) == 3
    assert summary(ledger)["held_usd"] == "0.525025000"


@pytest.mark.parametrize("bad", ["absent", "zero", "negative", "bool", "total", "cache", "overlap"])
def test_missing_or_inconsistent_usage_keeps_the_full_reservation(ledger, monkeypatch, bad):
    raw = answer()
    usage = raw["usage"]
    if bad == "absent":
        del raw["usage"]
    elif bad == "zero":
        raw = answer(0, 0, 0, 0)
    elif bad == "negative":
        usage["completion_tokens"] = -1
    elif bad == "bool":
        usage["prompt_tokens_details"]["cached_tokens"] = False
    elif bad == "total":
        usage["total_tokens"] += 1
    elif bad == "cache":
        del usage["prompt_tokens_details"]["cache_write_tokens"]
    else:
        usage["prompt_tokens_details"]["cached_tokens"] = 999
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: Response(raw))
    with guard_holdout_budget(ledger, run_id="arm"):
        call()
    result = summary(ledger)
    assert result["unknown"] == 1 and result["settled"] == 0 and result["held_usd"] == "0.525025000"


@pytest.mark.parametrize("bad", ["tier", "model", "output", "window", "audio"])
def test_provider_drift_blocks_this_and_later_arms(ledger, monkeypatch, bad):
    raw = answer()
    if bad == "tier":
        raw["service_tier"] = "priority"
    elif bad == "model":
        raw["model"] = "other"
    elif bad == "output":
        raw = answer(o=101)
    elif bad == "window":
        raw = answer(i=1_050_000)
    else:
        raw["usage"]["completion_tokens_details"] = {"audio_tokens": 1}
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: Response(raw))
    with guard_holdout_budget(ledger, run_id="arm"):
        with pytest.raises(ModelCallBudgetExceeded):
            call()
        with pytest.raises(ModelCallBudgetExceeded):
            call()
    with pytest.raises(ModelCallBudgetExceeded):
        with guard_holdout_budget(ledger, run_id="later"):
            pass
    result = summary(ledger)
    assert result["blocked"] and result["held_usd"] == "0.525025000"
    assert len(rows(ledger)) == 1


@pytest.mark.parametrize("partial", [
    {"prompt_tokens": None, "completion_tokens": 5000},
    {"prompt_tokens": 2_000_000},
    {"total_tokens": 1_050_001},
    {"prompt_tokens": 1000, "total_tokens": 1101},
    {"prompt_tokens": 1_049_999, "completion_tokens_details": {"reasoning_tokens": 2}},
    {"prompt_tokens_details": [], "completion_tokens_details": {"reasoning_tokens": 101}},
    {"prompt_tokens_details": {"cache_write_tokens": 500_000, "cached_tokens": 600_000}},
    {"completion_tokens_details": {"audio_tokens": 1}},
])
def test_partial_usage_cannot_mask_an_observed_breach(ledger, monkeypatch, partial):
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: Response({**answer(), "usage": partial}))
    with guard_holdout_budget(ledger, run_id="arm"), pytest.raises(ModelCallBudgetExceeded):
        call()
    result = summary(ledger)
    assert result["blocked"] and result["held_usd"] == minimum_reservation_usd(100)


@pytest.mark.parametrize("details", [
    {"reasoning_tokens": 21}, {"reasoning_tokens": -1}, {"reasoning_tokens": True},
    {"accepted_prediction_tokens": 11, "rejected_prediction_tokens": 10},
])
def test_inconsistent_usage_breakdown_never_releases_money(ledger, monkeypatch, details):
    raw = answer()
    raw["usage"]["completion_tokens_details"] = details
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: Response(raw))
    with guard_holdout_budget(ledger, run_id="arm"):
        call()
    result = summary(ledger)
    assert result["unknown"] == 1 and result["held_usd"] == minimum_reservation_usd(100)


def test_reasoning_tokens_are_already_part_of_output(ledger, monkeypatch):
    raw = answer()
    raw["usage"]["completion_tokens_details"] = {"reasoning_tokens": 15}
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: Response(raw))
    with guard_holdout_budget(ledger, run_id="arm"):
        call()
    assert summary(ledger)["charged_usd"] == "0.000113000"


def test_blocked_reply_retains_only_observed_counts_outside_settlement(ledger, monkeypatch):
    raw = answer()
    raw["usage"].update(private_note="private diagnostic", completion_tokens_details={
        "reasoning_tokens": 1500, "private_label_tokens": 8, "trace": "private diagnostic",
    })
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **k: Response(raw))
    with guard_holdout_budget(ledger, run_id="arm"), pytest.raises(ModelCallBudgetExceeded):
        call()
    with sqlite3.connect(ledger) as db:
        observed, billed, cost, reason = db.execute(
            "SELECT observed_counts,input_tokens,usd_12h_nano,reason FROM calls"
        ).fetchone()
    assert reason == "usage_exceeds_bound" and billed is cost is None
    assert json.loads(observed) == {
        "prompt_tokens": 1000, "completion_tokens": 20, "total_tokens": 1020,
        "prompt_tokens_details": {"cached_tokens": 300, "cache_write_tokens": 200},
        "completion_tokens_details": {"reasoning_tokens": 1500},
    }
    assert b"private diagnostic" not in ledger.read_bytes()


def test_rejects_unsupported_target_tier_modality_and_fallback_before_network(ledger):
    with guard_holdout_budget(ledger, run_id="arm"):
        for profile in (replace(PROFILE, base_url="https://other.invalid/v1"),
                        replace(PROFILE, model="other"), replace(PROFILE, context_window=12),
                        replace(PROFILE, defaults={"service_tier": "priority"},
                                supported_params=frozenset({"service_tier"}))):
            with pytest.raises(ModelCallBudgetExceeded):
                call(profile)
        with pytest.raises(ModelCallBudgetExceeded):
            OpenAICompatibleChatClient(PROFILE, fallback_profiles=(PROFILE,)).complete(TASK, options=OPTS)
        with pytest.raises(ModelCallBudgetExceeded):
            call(messages=[ChatMessage("user", [ImageContentPart(image_url="unused")])])
    assert not rows(ledger)


def test_only_confirmed_unsent_releases_on_observer_failure(ledger):
    def observer(event):
        if event.phase == "TRANSPORT_INVOKED":
            assert summary(ledger)["pending"] == 1
            raise ModelCallBudgetExceeded("stop before dispatch")

    token = set_model_call_observer(observer)
    try:
        with guard_holdout_budget(ledger, run_id="arm"), pytest.raises(ModelCallBudgetExceeded):
            call()
    finally:
        reset_model_call_observer(token)
    result = summary(ledger)
    assert result["not_dispatched"] == 1 and result["available_usd"] == "18.087149000"


def test_unknowns_survive_reopen_and_concurrent_workers_cannot_spend_the_same_balance(ledger, monkeypatch):
    # Twenty-two full-window reservations leave room for just one more with a small output.
    def fail(*args, **kw):
        raise TimeoutError("unknown")

    monkeypatch.setattr(urllib.request, "urlopen", fail)
    with guard_holdout_budget(ledger, run_id="first"):
        for _ in range(22):
            with pytest.raises(ModelClientError):
                call(options=None)
    assert summary(ledger)["available_usd"] == "0.762149000"
    entered = threading.Event()
    finish = threading.Event()

    def wait(*args, **kw):
        entered.set()
        assert finish.wait(8)
        return Response(answer())

    monkeypatch.setattr(urllib.request, "urlopen", wait)
    with guard_holdout_budget(ledger, run_id="second"), ThreadPoolExecutor(2) as pool:
        first = pool.submit(call)
        try:
            assert entered.wait(8)
            with pytest.raises(ModelCallBudgetExceeded, match="insufficient"):
                pool.submit(call).result(timeout=8)
        finally:
            finish.set()
        first.result(timeout=8)
        call()
    assert summary(ledger)["settled"] == 2 and summary(ledger)["unknown"] == 22


def test_no_low_call_count_limit_or_reuse_of_an_expired_async_scope(ledger, monkeypatch):
    monkeypatch.setattr(urllib.request, "urlopen", lambda *a, **kw: Response(answer()))
    with guard_holdout_budget(ledger, run_id="many"):
        ctx = copy_context()
        for _ in range(50):
            call()
    with guard_holdout_budget(ledger, run_id="next"):
        with pytest.raises(ModelCallBudgetExceeded, match="expired"):
            ctx.run(call)
    assert summary(ledger)["settled"] == 50


def test_shipped_profile_counts_and_sends_the_same_standard_tier_body(ledger, monkeypatch):
    import hashlib
    from novelty_agent_framework.config import build_model_registry, load_application_config

    root = Path(__file__).resolve().parents[1]
    cfg = load_application_config(profile_path=root / "config/profiles/openai-gpt6-luna.json", environ={})
    alias = cfg.researcher.model.alias
    monkeypatch.setenv(cfg.models[alias].api_key_env, "synthetic")
    client = build_model_registry(cfg).client_for(alias)
    sent = []

    def send(request, **kw):
        require_reserved(request)
        sent.append(request.data)
        return Response(answer())

    monkeypatch.setattr(urllib.request, "urlopen", send)
    opts = replace(OPTS, standard_admission=True)
    with guard_holdout_budget(ledger, run_id="summary"):
        prepared = client.prepare_request(TASK, options=opts)
        assert prepared.admission["decision"] == "allow" and not rows(ledger)
        with prepared.activate():
            client.complete(TASK, options=opts)
    assert len(sent) == 1 and json.loads(sent[0])["service_tier"] == "default"
    assert prepared.wire_hash == rows(ledger)[0][-1] == hashlib.sha256(sent[0]).hexdigest()


def test_runner_requires_the_exact_reserved_wire_once(ledger, monkeypatch):
    def send(request, **kw):
        other = urllib.request.Request(request.full_url, data=request.data)
        with pytest.raises(ModelCallBudgetExceeded, match="unreserved"):
            require_reserved(other)
        data = request.data
        request.data = data + b" "
        with pytest.raises(ModelCallBudgetExceeded, match="transport changed"):
            require_reserved(request)
        request.data = data
        require_reserved(request)
        with pytest.raises(ModelCallBudgetExceeded, match="already consumed"):
            require_reserved(request)
        return Response(answer())

    monkeypatch.setattr(urllib.request, "urlopen", send)
    with guard_holdout_budget(ledger, run_id="arm", ledger_id=summary(ledger)["ledger_id"]):
        with pytest.raises(ModelCallBudgetExceeded, match="unreserved"):
            require_reserved(urllib.request.Request(PROFILE.base_url, data=b"{}"))
        call()
    assert summary(ledger)["settled"] == 1


def test_old_dispatch_cannot_enter_the_next_run_even_with_its_copied_context(ledger, monkeypatch):
    entered, release = threading.Event(), threading.Event()
    saved = []

    def send(request, **kw):
        saved.extend([copy_context(), request])
        entered.set()
        assert release.wait(10)
        require_reserved(request)
        pytest.fail("stale dispatch")

    monkeypatch.setattr(urllib.request, "urlopen", send)
    with ThreadPoolExecutor(1) as pool:
        try:
            with guard_holdout_budget(ledger, run_id="first"):
                pending = pool.submit(call)
                assert entered.wait(10)
            with guard_holdout_budget(ledger, run_id="second"):
                with pytest.raises(ModelCallBudgetExceeded, match="expired"):
                    saved[0].run(require_reserved, saved[1])
                release.set()
                with pytest.raises(ModelCallBudgetExceeded, match="expired"):
                    pending.result(timeout=10)
        finally:
            release.set()
    assert summary(ledger)["not_dispatched"] == 1


@pytest.mark.parametrize("fault,dispatched", [
    ("wire", False), ("reused", True), ("copied", True), ("ordinary_error", True),
])
def test_only_this_unconsumed_final_refusal_restores_the_transport_debit(ledger, monkeypatch, fault, dispatched):
    events = []
    saved = []

    def send(request, **kw):
        if fault == "copied" and saved:
            raise saved[0]
        if fault == "ordinary_error":
            raise ModelCallBudgetExceeded("ambiguous")
        if fault == "reused":
            require_reserved(request)
        else:
            request.data += b" "
        try:
            require_reserved(request)
        except ModelCallBudgetExceeded as exc:
            saved.append(exc)
            raise
        pytest.fail("rejected send reached network")

    monkeypatch.setattr(urllib.request, "urlopen", send)
    token = set_model_call_observer(events.append)
    try:
        with guard_holdout_budget(ledger, run_id="arm"):
            for _ in range(2 if fault == "copied" else 1):
                with pytest.raises(ModelCallBudgetExceeded):
                    call()
    finally:
        reset_model_call_observer(token)
    assert events[-1].phase == "COMPLETE" and events[-1].details["transport_invoked"] is dispatched
    assert rows(ledger)[-1][2] == ("unknown" if dispatched else "not_dispatched")
    assert summary(ledger)["held_usd"] == (minimum_reservation_usd(100) if dispatched else "0.000000000")


def test_final_refusal_reconciles_the_same_call_in_runtime_and_ledger(ledger, monkeypatch, tmp_path):
    from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
    from novelty_agent_framework.core.trajectory import replay
    from test_context_admission import exact

    def send(request, **kw):
        if not summary(ledger)["not_dispatched"]:
            request.data += b" "
        require_reserved(request)
        return Response(answer())

    monkeypatch.setattr(urllib.request, "urlopen", send)
    config = RuntimeDebugConfig(output_root=tmp_path / "runs", archive_root=tmp_path / "archive",
                                trajectory="approved", max_model_calls=2, max_run_model_tokens=1100)
    client = OpenAICompatibleChatClient(PROFILE, token_counter=exact(1000))
    with guard_holdout_budget(ledger, run_id="arm"), RuntimeArtifactManager("p", config=config) as runtime:
        with pytest.raises(ModelCallBudgetExceeded, match="transport changed"):
            client.complete(TASK, options=OPTS)
        budget = runtime.budget_snapshot()
        # The decision still consumed an attempt. Its proved-unsent token hold is released.
        assert budget["model_calls"]["remaining"] == 1 and budget["model_tokens"]["remaining"] == 1100
        client.complete(TASK, options=OPTS)
    failed, sent = rows(ledger)
    assert (failed[2], sent[2]) == ("not_dispatched", "settled")
    events = replay(runtime.run_dir, run_id=runtime.run_id, paper_id="p")
    assert [e["request_id"] for e in events if e["kind"] == "model.not_dispatched"] == [failed[1]]


@pytest.mark.parametrize("fault", ["runner", "materials", "deadline"])
def test_final_checks_run_before_forwarding_and_release_only_on_refusal(ledger, monkeypatch, fault):
    from backend.env.dispatch_limits import DispatchLimits, guard_materials, run_limits

    class Refused(RuntimeError):
        pass

    revoked = False

    def materials():
        if revoked:
            raise Refused("materials")

    def validate(request):
        nonlocal revoked
        if fault == "runner":
            raise Refused("runner")
        if fault == "materials":
            revoked = True
        if fault == "deadline":
            run_limits.set(DispatchLimits(deadline=time.monotonic() - 1))

    def send(request, **kw):
        require_reserved(request, validate=validate)
        pytest.fail("forwarded despite final refusal")

    monkeypatch.setattr(urllib.request, "urlopen", send)
    token = run_limits.set(DispatchLimits())
    try:
        with guard_holdout_budget(ledger, run_id="arm"), guard_materials(materials):
            with pytest.raises(TimeoutError if fault == "deadline" else Refused, match=fault):
                call()
    finally:
        run_limits.reset(token)
    assert summary(ledger)["not_dispatched"] == 1


def test_cancellation_while_final_database_check_waits_prevents_forwarding(ledger, monkeypatch):
    from backend.env.holdout_budget import _Ticket

    entered, release = threading.Event(), threading.Event()
    original = _Ticket.before_send

    def pause(ticket):
        original(ticket)
        if inside.is_set():
            entered.set()
            assert release.wait(10)

    inside = threading.Event()

    def send(request, **kw):
        inside.set()
        require_reserved(request)
        pytest.fail("forwarded after cancellation")

    async def cancel():
        pending = asyncio.create_task(OpenAICompatibleChatClient(PROFILE).acomplete(TASK, options=OPTS))
        assert await asyncio.to_thread(entered.wait, 10)
        pending.cancel()
        with pytest.raises(asyncio.CancelledError):
            await pending

    monkeypatch.setattr(_Ticket, "before_send", pause)
    monkeypatch.setattr(urllib.request, "urlopen", send)
    with guard_holdout_budget(ledger, run_id="arm"):
        try:
            asyncio.run(cancel())
        finally:
            release.set()
        limit = time.monotonic() + 10
        while summary(ledger)["pending"] and time.monotonic() < limit:
            time.sleep(0.02)
        assert summary(ledger)["not_dispatched"] == 1


def test_crash_after_reserving_survives_another_process(ledger):
    root = Path(__file__).resolve().parents[1]
    script = """
import os, sys, urllib.request
from test_holdout_budget import call, guard_holdout_budget
urllib.request.urlopen = lambda *a, **kw: os._exit(37)
with guard_holdout_budget(sys.argv[1], run_id='crashed'):
    call()
"""
    env = {"PYTHONPATH": os.pathsep.join(map(str, (root, root / "tests", root / "backend/src"))),
           "PYTHON_DOTENV_DISABLED": "1"}
    result = subprocess.run([sys.executable, "-B", "-c", script, str(ledger)], cwd=root, env=env, timeout=30)
    assert result.returncode == 37
    with guard_holdout_budget(ledger, run_id="reopened"):
        status = summary(ledger)
        assert status["pending"] == 1 and status["held_usd"] == "0.525025000"


def test_closing_a_scope_rejects_a_plain_worker_before_transport(ledger):
    entered, release = threading.Event(), threading.Event()

    def observer(event):
        if event.phase == "TRANSPORT_INVOKED":
            entered.set()
            assert release.wait(10)

    def worker():
        token = set_model_call_observer(observer)
        try:
            call()
        finally:
            reset_model_call_observer(token)

    with ThreadPoolExecutor(1) as pool:
        try:
            with guard_holdout_budget(ledger, run_id="cancel"):
                waiting = pool.submit(worker)
                assert entered.wait(10)
        finally:
            release.set()
        with pytest.raises(ModelCallBudgetExceeded, match="expired"):
            waiting.result(timeout=10)
    assert summary(ledger)["not_dispatched"] == 1


def test_cancelled_request_stays_held_until_its_own_late_usage(ledger, monkeypatch):
    entered, release = threading.Event(), threading.Event()

    def send(*args, **kw):
        entered.set()
        assert release.wait(10)
        return Response(answer())

    async def cancel():
        pending = asyncio.create_task(OpenAICompatibleChatClient(PROFILE).acomplete(TASK, options=OPTS))
        assert await asyncio.to_thread(entered.wait, 10)
        pending.cancel()
        with pytest.raises(asyncio.CancelledError):
            await pending

    monkeypatch.setattr(urllib.request, "urlopen", send)
    try:
        with guard_holdout_budget(ledger, run_id="cancel"):
            asyncio.run(cancel())
        assert summary(ledger)["pending"] == 1
    finally:
        release.set()
    limit = time.monotonic() + 10
    while summary(ledger)["pending"] and time.monotonic() < limit:
        time.sleep(0.02)
    assert summary(ledger)["settled"] == 1
