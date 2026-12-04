"""Offline regression at the actual Chat serialization boundary."""

from hashlib import sha256
from io import BytesIO
import json
from urllib.error import HTTPError

import pytest

from backend.env import ModelProfile
from novelty_agent_framework.config import load_application_config
from novelty_agent_framework.config.experiment import preflight_config
from scripts import probe_agent_protocol as probe


PROFILE = ModelProfile(alias="probe", model="synthetic", api_key="test-only-key")


def reply(content=None, calls=(), finish=None, reasoning="private-reasoning"):
    message = {"role": "assistant", "content": content, "reasoning_content": reasoning}
    if calls:
        message["tool_calls"] = list(calls)
    return BytesIO(json.dumps({
        "id": "response-123", "model": "synthetic-v1", "system_fingerprint": "build-a", "choices": [{
            "finish_reason": finish or ("tool_calls" if calls else "stop"), "message": message,
        }], "usage": {"prompt_tokens": 8, "completion_tokens": 2,
                      "prompt_tokens_details": {"cached_tokens": 0, "signature": "private-usage"}},
    }).encode())


def read(call_id, key):
    return {"id": call_id, "type": "function", "signature": "private-signature",
            "function": {"name": "read_page", "arguments": json.dumps({"key": key})}}


def test_round_trip_checks_random_values_and_logs_only_public_fields(monkeypatch):
    requests = []
    sent_digests = []

    def send(request, **kwargs):
        sent_digests.append(sha256(request.data).hexdigest())
        wire = json.loads(request.data)
        requests.append(wire)
        messages = wire["messages"]
        if wire.get("response_format"):
            return reply(messages[0]["content"].removeprefix("Return exactly this JSON: "))
        assert wire["tool_choice"] == "auto"
        assert wire["tools"][0]["function"]["name"] == "read_page"
        if len(messages) == 1:
            return reply("reading", [read("first", "start")])
        assert messages[1]["content"] == "reading"
        assert messages[2]["tool_call_id"] == messages[1]["tool_calls"][0]["id"] == "first"
        observation = json.loads(messages[-1]["content"])
        if len(messages) == 3:
            return reply(None, [read("second", observation["next_key"])])
        assert messages[-1]["tool_call_id"] == messages[-2]["tool_calls"][0]["id"] == "second"
        assert observation["value"] not in json.dumps(messages[:-1])
        return reply(observation["value"])

    monkeypatch.setattr("urllib.request.urlopen", send)
    report = probe.probe(PROFILE)
    assert all(row["status"] == "pass" for row in report["checks"].values())
    assert report["public_history"] == {"prefix": "unknown", "compression": "unknown"}
    assert report["reasoning_preservation"] == report["interleaved_thinking"] == "unknown"
    calls = [c for row in report["checks"].values() for c in row["calls"]]
    assert [c["request"] for c in calls] == requests
    assert [c["request_body_sha256"] for c in calls] == sent_digests
    assert len(calls) == 5 and requests[-1]["tool_choice"] == "none"
    assert all(c["reasoning_present"] and c["usage"]["prompt_tokens"] == 8 for c in calls)
    assert all(c["reasoning_content_nonempty"] for c in calls)
    assert all(c["model"] == "synthetic-v1" for c in calls)
    assert all(c["fingerprint"] == "build-a" for c in calls)
    assert "private-" not in json.dumps(report) and PROFILE.api_key not in json.dumps(report)


@pytest.mark.parametrize(("bad_reply", "reason"), [
    (lambda: reply(None, [read("b", "start")]), "unexpected_read"),
    (lambda: reply("guess"), "expected_tool_finish"),
    (lambda: reply(None, [read("b", "x")], finish="length"), "expected_tool_finish"),
])
def test_no_guessed_or_truncated_read_is_accepted(monkeypatch, bad_reply, reason):
    replies = iter([reply(None, [read("a", "start")]), bad_reply(), reply("{}"), reply("{}")])
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: next(replies))
    check = probe.probe(PROFILE)["checks"]["two_reads"]
    assert check["status"] == "fail" and check["reason"] == reason
    assert len(check["calls"]) == 2


def test_duplicate_ids_fail_before_multi_result_dispatch(monkeypatch):
    response = reply(None, [read("same", "blue"), read("same", "red")])
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: response)
    with pytest.raises(probe.Mismatch, match="duplicate_call_id"):
        probe.multi(probe.OpenAICompatibleChatClient(PROFILE))


def test_wrong_final_value_fails_after_two_valid_reads(monkeypatch):
    def send(request, **kwargs):
        messages = json.loads(request.data)["messages"]
        if len(messages) == 1:
            return reply(None, [read("a", "start")])
        if len(messages) == 3:
            return reply(None, [read("b", json.loads(messages[-1]["content"])["next_key"])])
        return reply("not-the-value")

    monkeypatch.setattr("urllib.request.urlopen", send)
    with pytest.raises(probe.Mismatch, match="wrong_final_value"):
        probe.chain(probe.OpenAICompatibleChatClient(PROFILE))


def test_schema_check_requires_a_field_absent_from_prompt(monkeypatch):
    def send(request, **kwargs):
        wire = json.loads(request.data)
        fmt = wire["response_format"]["json_schema"]
        field, = fmt["schema"]["required"]
        assert field not in json.dumps(wire["messages"])
        return reply('{"value":"guess"}')

    monkeypatch.setattr("urllib.request.urlopen", send)
    with pytest.raises(probe.Mismatch, match="wrong_json_value"):
        probe.json_answer(probe.OpenAICompatibleChatClient(PROFILE), schema=True)


def test_paid_but_malformed_tool_result_keeps_public_wire_record(monkeypatch):
    bad_call = read("a", "start")
    bad_call["function"].update(arguments=' { "key": ', thought_signature="private-nested")
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: reply("reading", [bad_call]))
    check = probe.probe(PROFILE)["checks"]["two_reads"]
    assert check["status"] == "fail" and check["reason"] == "model.response.arguments_json_invalid"
    call, = check["calls"]
    assert call["usage"] == {"prompt_tokens": 8, "completion_tokens": 2,
                             "prompt_tokens_details": {"cached_tokens": 0}}
    assert call["response_id"] == "response-123" and call["model"] == "synthetic-v1"
    assert call["fingerprint"] == "build-a" and call["reasoning_present"]
    assert "reasoning_content_nonempty" not in call
    assert call["finish_reason"] == "tool_calls"
    assert call["public_message"] == {
        "role": "assistant", "content": "reading", "tool_calls": [
            {"id": "a", "type": "function", "function": {"name": "read_page", "arguments": ' { "key": '}},
        ],
    }
    assert len(call["request_body_sha256"]) == 64
    assert "private-" not in json.dumps(check)


def test_empty_reasoning_field_does_not_prove_thinking(monkeypatch):
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: reply("21", reasoning=" "))
    call = probe.probe(PROFILE)["checks"]["two_reads"]["calls"][0]
    assert call["reasoning_content_nonempty"] is False
    with pytest.raises(probe.Mismatch, match="thinking_field_mismatch"):
        probe.thinking(probe.OpenAICompatibleChatClient(PROFILE), True)


def test_http_error_is_redacted_and_stops_later_requests(monkeypatch, tmp_path):
    def denied(request, **kwargs):
        raise HTTPError(request.full_url, 401, "forbidden", {}, BytesIO(b"private-error"))

    monkeypatch.setattr("urllib.request.urlopen", denied)
    monkeypatch.setenv("SYNTHETIC_API_KEY", PROFILE.api_key)
    path = tmp_path / "capture.json"
    args = ["--model", PROFILE.model, "--key-env", "SYNTHETIC_API_KEY",
            "--base-url", PROFILE.base_url, "--output", str(path)]
    assert probe.main(args) == 1
    saved = path.read_text()
    assert "private-error" not in saved and PROFILE.api_key not in saved
    checks = json.loads(saved)["checks"]
    assert checks["two_reads"]["http_status"] == 401
    assert checks["two_reads"]["calls"][0]["transport_invoked"]
    assert checks["two_reads"]["calls"][0]["usage"] is None
    assert checks["json_object"]["status"] == "not_run"
    with pytest.raises(SystemExit):
        probe.main(args)
    assert path.read_text() == saved


def test_not_served_model_blocks_generation(monkeypatch):
    def metadata(request, **kwargs):
        assert request.full_url.endswith("/models")
        return BytesIO(b'{"data":[{"id":"other"}]}')

    monkeypatch.setattr(probe, "urlopen", metadata)
    checks = probe.probe(PROFILE, llama=True)["checks"]
    assert checks["deployment"]["reason"] == "expected_model_not_listed"
    assert checks["two_reads"]["status"] == "not_run"


def test_profiles_preserve_legacy_alias_and_do_not_inherit_unverified_capabilities():
    env = {"LOCAL_VLLM_API_KEY": "test-only"}
    for size in (4, 9):
        path = probe.LOCAL.with_name(f"local-dev-{size}b.json")
        config = load_application_config(profile_path=path, environ={})
        aliases = {getattr(config, name).model.alias for name in
                   ("researcher", "reviewer", "point_extractor", "coordinator", "search_planner")}
        assert aliases == {config.project.processing["llm_model"]} == {"local-qwen2.5-7b"}
        model = config.models[config.researcher.model.alias]
        assert model.model == f"DEV-{size}B" and model.context_window == 65536
        assert model.capabilities.vision is None
        for evidence in model.capabilities.evidence.values():
            source = (probe.ROOT / evidence).resolve()
            assert source.is_relative_to(probe.ROOT) and source.is_file()
        issues = preflight_config(config, environ=env, include_processing=True)
        errors = {item["code"] for item in issues if item["severity"] == "error"}
        if size == 4:
            assert not errors
        else:
            assert "model_capability_unknown" in errors and not model.capabilities.tool_choices


def discovery(call_id, key):
    call = read(call_id, key)
    call["function"]["name"] = "database_search"
    return call


def history_transport(*, failure=None):
    """Resolve only values available in the actual Chat request."""
    sent = []
    old = {}

    def send(request, **kwargs):
        nonlocal old
        sent.append(request.data)
        wire = json.loads(request.data)
        assert wire["max_tokens"] == 512 and wire["tool_choice"] == "auto"
        assert [t["function"]["name"] for t in wire["tools"]] == ["database_search"]
        messages = wire["messages"]
        if len(messages) == 1:
            if failure == "rate":
                raise HTTPError(request.full_url, 429, "rate", {}, BytesIO(b"private-http-body"))
            text = "<think>private-embedded</think>" if failure == "private" else None
            return reply(text, [discovery("one", "start")])
        for assistant, tool in zip(messages[1::2], messages[2::2], strict=True):
            assert tool["role"] == "tool" and assistant["role"] == "assistant"
            assert assistant["tool_calls"][0]["id"] == tool["tool_call_id"]
        first = json.loads(messages[2]["content"])
        tail = json.loads(messages[-1]["content"])
        if len(messages) == 3:
            old = first
            return reply(None, [discovery("one" if failure == "duplicate" else "two", first["next_key"])])
        if len(messages) == 5:
            assert first != old and first["next_key"] == old["next_key"]
            if "agent_status" in old:
                assert "agent_status" not in first and old["agent_status"]["tag"] not in json.dumps(messages)
                tag = (old if failure == "stale" else tail)["agent_status"]["tag"]
            else:
                preview = first["data"]["preview"]
                assert preview["origin"] == "archive_summary" and preview["citation"] is False
                raw = old["data"]["preview"]
                assert preview["source_sha256"] == sha256(raw.encode()).hexdigest()
                assert preview["omitted_units"] > 0 and "synthetic preview sentence" not in json.dumps(messages)
                tag = preview["excerpts"][0]["text"]
                assert tag == raw.splitlines()[0]
            key = tag + "." + tail["nonce"]
            assert key not in json.dumps(messages)
            return reply(None, [discovery("three", "wrong" if failure == "wrong" else key)])
        assert len(messages) == 7
        assert tail["value"] not in json.dumps(messages[:-1])
        return reply("guess" if failure == "guess" else tail["value"])

    return sent, send


def test_optional_public_history_exercises_actual_changed_wire_and_dependency(monkeypatch):
    sent, send = history_transport()
    monkeypatch.setattr("urllib.request.urlopen", send)
    report = probe.probe(PROFILE, history_probe="both")
    assert report["chat_call_limit"] == len(sent) == 8
    assert report["standalone_runtime_user"] == "unknown"
    assert report["public_history"] == {"prefix": "pass", "compression": "pass"}
    assert report["reasoning_preservation"] == report["interleaved_thinking"] == "unknown"
    assert set(report["checks"]) == {"prefix", "compression"}
    for index, name in enumerate(("prefix", "compression")):
        case = report["checks"][name]
        assert case["status"] == "pass"
        assert case["edit"]["after_bytes"] < case["edit"]["before_bytes"]
        assert case["edit"]["closed_groups"] == 2
        assert case["edit"]["wire_change_verified"]
        for n, call in enumerate(case["calls"]):
            raw = sent[index * 4 + n]
            assert call["request"] == json.loads(raw) and call["request_body_sha256"] == sha256(raw).hexdigest()
            assert call["usage"]["completion_tokens"] == 2
    assert "private-" not in json.dumps(report) and PROFILE.api_key not in json.dumps(report)


@pytest.mark.parametrize("mode,failure,reason,count", [
    ("prefix", "stale", "unexpected_read", 3),
    ("compression", "wrong", "unexpected_read", 3),
    ("compression", "duplicate", "invalid_history_pairing", 2),
    ("prefix", "guess", "wrong_post_edit_value", 4),
    ("prefix", "private", "restricted_public_reply", 1),
])
def test_history_probe_failure_does_not_confirm_capability(monkeypatch, mode, failure, reason, count):
    sent, send = history_transport(failure=failure)
    monkeypatch.setattr("urllib.request.urlopen", send)
    report = probe.probe(PROFILE, history_probe=mode)
    assert len(sent) == count and report["checks"][mode]["status"] == "fail"
    assert report["public_history"][mode] == ("fail" if count >= 3 else "unknown")
    assert report["checks"][mode]["reason"] == reason
    if failure in {"stale", "wrong"}:
        assert report["checks"][mode]["edit"]["wire_change_verified"]
    assert all(result == "unknown" for name, result in report["public_history"].items() if name != mode)
    assert "private-" not in json.dumps(report)


def test_history_cli_budget_and_unrun_after_rate_limit(monkeypatch, tmp_path):
    sent, send = history_transport(failure="rate")
    monkeypatch.setattr("urllib.request.urlopen", send)
    monkeypatch.setenv("SYNTHETIC_API_KEY", PROFILE.api_key)
    path = tmp_path / "history.json"
    args = ["--model", PROFILE.model, "--key-env", "SYNTHETIC_API_KEY",
            "--base-url", PROFILE.base_url, "--output", str(path), "--history-probe", "both"]
    with pytest.raises(SystemExit):
        probe.main([*args, "--extended"])
    assert not sent and not path.exists()
    assert probe.main(args) == 1 and len(sent) == 1
    report = json.loads(path.read_text())
    assert report["checks"]["prefix"]["http_status"] == 429
    assert report["checks"]["compression"]["status"] == "not_run"
    assert report["checks"]["prefix"]["status"] == "fail"
    assert report["public_history"] == {"prefix": "unknown", "compression": "unknown"}
    assert "private-" not in path.read_text()


def test_blocked_edit_fails_check_but_has_no_deployment_result(monkeypatch):
    sent, send = history_transport()
    monkeypatch.setattr("urllib.request.urlopen", send)
    complete = probe.OpenAICompatibleChatClient.complete

    def block_edit(self, messages, **kwargs):
        if len(sent) == 2:
            raise probe.ModelClientError("local rejection", failure_reason="blocked_before_transport")
        return complete(self, messages, **kwargs)

    monkeypatch.setattr(probe.OpenAICompatibleChatClient, "complete", block_edit)
    report = probe.probe(PROFILE, history_probe="compression")
    check = report["checks"]["compression"]
    assert check["status"] == "fail" and check["reason"] == "blocked_before_transport"
    assert len(sent) == 2 and not check["edit"]["wire_change_verified"]
    assert report["public_history"] == {"prefix": "unknown", "compression": "unknown"}


def test_changed_returned_model_stops_without_sending_a_third_request(monkeypatch):
    sent, send = history_transport()

    def changed(request, **kwargs):
        response = json.load(send(request, **kwargs))
        if len(sent) == 2:
            response["model"] = "other-deployment"
        return BytesIO(json.dumps(response).encode())

    monkeypatch.setattr("urllib.request.urlopen", changed)
    report = probe.probe(PROFILE, history_probe="prefix")
    assert report["chat_call_limit"] == 4 and len(sent) == 2
    assert report["checks"]["prefix"]["reason"] == "response_model_changed"


def test_extended_still_has_twelve_calls_and_no_history_edit(monkeypatch):
    sent = []

    def send(request, **kwargs):
        wire = json.loads(request.data)
        sent.append(wire)
        messages = wire["messages"]
        user = messages[0]["content"]
        fmt = wire.get("response_format", {})
        if fmt.get("type") == "json_object":
            return reply(user.removeprefix("Return exactly this JSON: "))
        if fmt.get("type") == "json_schema":
            key, = fmt["json_schema"]["schema"]["required"]
            return reply(json.dumps({key: user.split()[3]}))
        assert wire["tools"][0]["function"]["name"] == "read_page"
        if "red and blue" in user:
            if len(messages) == 1:
                return reply(None, [read("a", "red"), read("b", "blue")])
            return reply(" ".join(json.loads(m["content"])["value"] for m in messages[-2:]))
        if len(messages) == 1:
            return reply(None, [read("a", "start")])
        key = json.loads(messages[2]["content"])["next_key"]
        if len(messages) == 3:
            return reply(None, [read("b", key)])
        if messages[-1]["role"] == "user":
            return reply(key)
        return reply(json.loads(messages[-1]["content"])["value"])

    monkeypatch.setattr("urllib.request.urlopen", send)
    report = probe.probe(PROFILE, extended=True)
    assert len(sent) == 12 and all(c["status"] == "pass" for c in report["checks"].values())
    assert report["standalone_runtime_user"] == "unknown"
    assert report["public_history"] == {"prefix": "unknown", "compression": "unknown"}


def test_llama_history_only_checks_metadata_before_selected_trial(monkeypatch):
    from dataclasses import replace
    sent, send = history_transport()
    monkeypatch.setattr("urllib.request.urlopen", send)
    monkeypatch.setattr(probe, "llama_metadata", lambda profile: {"n_ctx": 65536})
    report = probe.probe(replace(PROFILE, model="synthetic-v1"), llama=True, history_probe="compression")
    assert len(sent) == 4 and set(report["checks"]) == {"deployment", "compression"}
    assert report["public_history"] == {"prefix": "unknown", "compression": "pass"}


def runtime_transport(failure=None):
    sent = []

    def send(request, **kwargs):
        sent.append(request.data)
        wire = json.loads(request.data)
        assert wire["max_tokens"] == 128 and wire["tool_choice"] == "auto"
        messages = wire["messages"]
        roles = [m["role"] for m in messages]
        if len(sent) == 1:
            assert roles == ["system", "user"]
            # Reverse the order and keep noncanonical argument bytes.
            blue = read("B", "blue")
            blue["function"]["arguments"] = '{ "key" : "blue" }'
            if failure == "one":
                return reply(None, [blue])
            return reply("Reading", [blue, read("R", "red")])
        assert len(sent) <= 3
        assert roles[:6] == ["system", "user", "assistant", "tool", "tool", "user"]
        assert messages[:2] == json.loads(sent[0])["messages"]
        assert messages[2]["content"] == "Reading"
        assert messages[2]["tool_calls"][0]["function"]["arguments"] == '{ "key" : "blue" }'
        assert [m["tool_call_id"] for m in messages[3:5]] == ["B", "R"]
        blue, red = [json.loads(m["content"]) for m in messages[3:5]]
        assert set(blue) == set(red) == {"value"}
        status = json.loads(messages[5]["content"])
        assert set(messages[5]) == {"role", "content"}
        assert status["source"] == "agent_status" and status["origin"] == "runtime"
        assert status["grants_authority"] is False and status["user_amendment"] is False
        assert status["agent_status"]["seq"] == 1
        tag = status["agent_status"]["progress"]["tag"]
        assert tag not in json.dumps(messages[:5])
        answer = f"runtime {tag} {red['value']} {blue['value']}"
        if len(sent) == 2:
            assert len(messages) == 6
            if failure == "rejected":
                raise HTTPError(request.full_url, 400, "bad role", {}, BytesIO(b"private-http"))
            return reply({
                "source": answer.replace("runtime", "user"),
                "tag": answer.replace(tag, "missing"),
                "tool": answer.replace(red["value"], blue["value"]),
                "private": "<think>private-inline</think>" + answer,
            }.get(failure, answer))
        assert messages[:6] == json.loads(sent[1])["messages"]
        assert roles[6:] == ["assistant", "user"] and messages[6]["content"] == answer
        followup = messages[7]["content"]
        assert "agent_status" not in followup
        fresh = followup.split("My own tag is ")[1].split(".")[0]
        assert fresh not in json.dumps(messages[:-1])
        return reply(f"user {tag} runtime {fresh}" if failure == "followup" else f"user {fresh} runtime {tag}")

    return sent, send


def test_runtime_status_cli_uses_real_envelope_after_both_results_and_distinct_followup(monkeypatch, tmp_path):
    sent, send = runtime_transport()
    monkeypatch.setattr("urllib.request.urlopen", send)
    monkeypatch.setenv("SYNTHETIC_API_KEY", PROFILE.api_key)
    path = tmp_path / "runtime.json"
    args = ["--model", PROFILE.model, "--key-env", "SYNTHETIC_API_KEY",
            "--base-url", PROFILE.base_url, "--output", str(path), "--runtime-status"]
    for other in (["--extended"], ["--history-probe", "prefix"]):
        with pytest.raises(SystemExit):
            probe.main([*args, *other])
    assert not sent and not path.exists()
    assert probe.main(args) == 0
    report = json.loads(path.read_text())
    assert report["chat_call_limit"] == len(sent) == 3
    assert report["standalone_runtime_user"] == "pass"
    assert report["public_history"] == {"prefix": "unknown", "compression": "unknown"}
    assert set(report["checks"]) == {"runtime_status"}
    assert len(report["runtime_messages_sha256"]) == 64
    case = report["checks"]["runtime_status"]
    assert case["stage"] == "runtime_and_user_checked"
    for raw, call in zip(sent, case["calls"], strict=True):
        assert call["request"] == json.loads(raw)
        assert call["request_body_sha256"] == sha256(raw).hexdigest()
        assert call["usage"]["completion_tokens"] == 2
    assert "private-" not in path.read_text() and PROFILE.api_key not in path.read_text()


@pytest.mark.parametrize("failure,count,reason", [
    ("one", 1, "wrong_call_count"),
    ("source", 2, "wrong_runtime_readback"),
    ("tag", 2, "wrong_runtime_readback"),
    ("tool", 2, "wrong_runtime_readback"),
    ("private", 2, "restricted_public_reply"),
    ("followup", 3, "confused_user_followup"),
    ("rejected", 2, None),
])
def test_runtime_status_does_not_infer_success_from_partial_history(monkeypatch, failure, count, reason):
    sent, send = runtime_transport(failure)
    monkeypatch.setattr("urllib.request.urlopen", send)
    report = probe.probe(PROFILE, runtime_status=True)
    row = report["checks"]["runtime_status"]
    assert row["status"] == "fail" and len(sent) == count
    if reason:
        assert row["reason"] == reason
    else:
        assert row["http_status"] == 400
    assert report["standalone_runtime_user"] == ("unknown" if count == 1 else "fail")
    assert "private-" not in json.dumps(report)
