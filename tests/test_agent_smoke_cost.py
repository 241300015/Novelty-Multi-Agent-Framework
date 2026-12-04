"""List prices apply to a measured subset. Preserve missing usage and identities."""

import json

import pytest

from scripts.estimate_agent_smoke_cost import MODEL, estimate, measure, report


def usage():
    return {"prompt_tokens": 100, "completion_tokens": 10,
            "prompt_tokens_details": {"cache_write_tokens": 10, "cached_tokens": 60}}


def test_cache_writes_are_exclusive_and_unknown_usage_stays_unknown():
    counts = measure(usage()) + measure({}) + measure({"prompt_tokens": 5})
    result = report(counts)
    assert (result["calls"], result["measured"], result["missing"]) == (3, 1, 2)
    assert result["measured_usd_if_30m"] == "0.00000985"
    assert result["measured_usd_if_12h"] == "0.0000111"
    assert report(measure(None))["measured_usd_if_30m"] is None
    for size in (69, 272001, True):
        with pytest.raises(ValueError):
            measure(dict(usage(), prompt_tokens=size))
    with pytest.raises(ValueError, match="total token"):
        measure(dict(usage(), total_tokens=100))


def test_probe_duplicate_and_usage_substitution_are_rejected(tmp_path):
    probe = tmp_path / "probe.json"
    record = {"call_id": "one", "model": MODEL, "usage": usage()}
    probe.write_text(json.dumps({"model": MODEL, "checks": {"a": {"calls": [record]}}}))
    assert estimate([probe])["account_bill"] is None
    with pytest.raises(ValueError, match="repeated"):
        estimate([probe, probe])

    run = tmp_path / "paper/runtime/run"
    calls = run / "llm_calls"
    from novelty_agent_framework.core.trajectory import Trajectory

    log = Trajectory(run, paper_id="paper", run_id="run")
    start = log.append("model.transport_invoked", scope={}, payload={}, request_id="a")
    log.append("model.response", scope={}, payload={}, request_id="a", parents=[start["event_id"]],
               metrics={"input_tokens": 100, "output_tokens": 10, "cached_input_tokens": 60,
                        "cache_write_input_tokens": 10})
    log.close()
    calls.mkdir()
    file = calls / "1.json"
    call = {"model": MODEL, "request_payload": {"model": MODEL}, "chat_transport_invoked": True,
            "client_call_id": "b", "provider_usage": usage()}
    file.write_text(json.dumps(call))
    with pytest.raises(ValueError, match="identity"):
        estimate([tmp_path])
    file.write_text(json.dumps(dict(call, client_call_id="a")))
    assert estimate([probe, tmp_path])["selected"]["measured"] == 2
    for altered in (dict(usage(), completion_tokens=0),
                    dict(usage(), prompt_tokens_details={"cached_tokens": 60, "cache_write_tokens": 0})):
        file.write_text(json.dumps(dict(call, client_call_id="a", provider_usage=altered)))
        with pytest.raises(ValueError, match="committed response"):
            estimate([tmp_path])


def test_numbered_metadata_counts_failed_and_unsettled_sends_without_payloads(tmp_path, monkeypatch):
    from novelty_agent_framework.core import trajectory

    run = tmp_path / "paper/runtime/r"
    log = trajectory.Trajectory(run, run_id="r", paper_id="paper", retain_payloads=False)
    parent = log.append("run.started", scope={}, payload={})
    for kind, key, metrics in [
        ("transport_invoked", "a", {}),
        ("response", "a", {"input_tokens": 100, "output_tokens": 10,
                           "cached_input_tokens": 60, "cache_write_input_tokens": 10}),
        ("transport_invoked", "b", {}),
        ("not_dispatched", "c", {}),
    ]:
        parent = log.append("model." + kind, scope={}, payload={}, actor=MODEL, request_id=key,
                            parents=[parent["event_id"]], metrics=metrics)
    log.append("run.finished", parents=[parent["event_id"]], scope={}, payload={}, status="FAILED")
    log.close()
    monkeypatch.setattr(trajectory, "_object", lambda *a: pytest.fail("read a conversation"))
    manifest = tmp_path / "run.json"
    manifest.write_text(json.dumps(dict(runtime_run_id="r", paper_id="paper", status="FAILED")))
    result = estimate([tmp_path], metadata=True)
    assert result["account_bill"] is None
    assert result["selected"] == report(measure(usage()) + measure(None))
    with pytest.raises(ValueError, match="repeated"):
        estimate([tmp_path, tmp_path], metadata=True)
    manifest.write_text(json.dumps(dict(runtime_run_id="wrong", paper_id="paper", status="FAILED")))
    with pytest.raises(ValueError, match="finalized"):
        estimate([tmp_path], metadata=True)


@pytest.mark.parametrize("change", ["none", "billable", "success", "wrong_parent", "wrong_actor",
                                    "wrong_operation", "missing_admission", "late_dispatch", "no_metrics",
                                    "no_options", "bad_try", "transport_code", "http_status", "extra_usage"])
def test_local_admission_failure_requires_a_complete_unbilled_chain(tmp_path, change):
    from novelty_agent_framework.core.trajectory import Trajectory

    root = tmp_path / "paper/runtime/r"
    log = Trajectory(root, run_id="r", paper_id="paper", retain_payloads=False)
    start = log.append("run.started", scope={}, payload={})
    sent = log.append("model.transport_invoked", actor=MODEL, request_id="sent", scope={}, payload={},
                      parents=[start["event_id"]])
    parent = sent
    if change != "no_options":
        parent = log.append("model.options", scope={}, payload={}, request_id="local", parents=[sent["event_id"]])
    for phase in ("request", "context_admission", "response"):
        if phase == "context_admission" and change == "missing_admission":
            continue
        final = phase == "response"
        metrics = dict(input_tokens=None, output_tokens=None, cost=None) if final and change != "no_metrics" else {}
        if final and change == "billable":
            metrics["input_tokens"] = 12
        if final and change == "http_status":
            metrics["http_status"] = 400
        if final and change == "extra_usage":
            metrics["total_tokens"] = 100
        parent = log.append(
            "model." + phase, scope={}, payload={}, request_id="local",
            actor="other" if change == "wrong_actor" and not final else MODEL,
            operation_id="different" if change == "wrong_operation" and final else "op",
            parents=[(sent if change == "wrong_parent" and final else parent)["event_id"]],
            metrics=metrics, attempt_number=None if change == "bad_try" else 1,
            code="model.transport" if change == "transport_code" and final else None,
            status=("SUCCESS" if change == "success" else "FAILED") if final else "RUNNING",
        )
    if change == "late_dispatch":
        parent = log.append("model.transport_invoked", scope={}, payload={}, request_id="local",
                            actor=MODEL, parents=[parent["event_id"]])
    log.append("run.finished", scope={}, payload={}, status="FAILED", parents=[parent["event_id"]])
    log.close()
    (tmp_path / "run.json").write_text(json.dumps(dict(runtime_run_id="r", paper_id="paper", status="FAILED")))
    if change != "none":
        with pytest.raises(ValueError, match="unexpected metered response"):
            estimate([tmp_path], metadata=True)
        return
    result = estimate([tmp_path], metadata=True)["selected"]
    assert result["calls"] == result["missing"] == result["failed_before_transport"] == 1
    assert result["measured"] == 0 and result["measured_usd_if_30m"] is None
    with pytest.raises(ValueError, match="repeated"):
        estimate([tmp_path, tmp_path], metadata=True)
