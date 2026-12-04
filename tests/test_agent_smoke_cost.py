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


def test_probe_duplicate_and_usage_substitution_are_rejected(tmp_path):
    probe = tmp_path / "probe.json"
    record = {"call_id": "one", "model": MODEL, "usage": usage()}
    probe.write_text(json.dumps({"model": MODEL, "checks": {"a": {"calls": [record]}}}))
    assert estimate([probe])["account_bill"] is None
    with pytest.raises(ValueError, match="repeated"):
        estimate([probe, probe])

    run = tmp_path / "paper/runtime/run"
    calls = run / "llm_calls"
    calls.mkdir(parents=True)
    (run / "events.jsonl").write_text(json.dumps({"kind": "model.transport_invoked", "request_id": "a"}))
    file = calls / "1.json"
    call = {"model": MODEL, "request_payload": {"model": MODEL}, "chat_transport_invoked": True,
            "client_call_id": "b", "provider_usage": usage()}
    file.write_text(json.dumps(call))
    with pytest.raises(ValueError, match="identity"):
        estimate([tmp_path])
    file.write_text(json.dumps(dict(call, client_call_id="a")))
    assert estimate([probe, tmp_path])["selected"]["measured"] == 2
