"""Wire equality, scoped cold history and missing cache usage."""

from novelty_agent_framework.core.request_prefix import PrefixTracker, cached_input, compare, fingerprint, summarize


def view(messages, tools=("a", "b")):
    return fingerprint(["provider", "profile"], {"messages": messages, "tools": list(tools)})


def test_order_images_changes_and_appends_have_distinct_first_changes():
    system = {"role": "system", "content": "fixed"}
    image = {"role": "user", "content": [{"type": "image_url", "image_url": {"url": "data:a"}}]}
    a = view([system, image])
    assert compare(a, a)["reason"] == "identical"
    assert compare(a, view([system, image], ("b", "a")))["first_change"] == "tools"
    assert compare(a, view([system, {**image, "content": [{"type": "text", "text": "x"}]}])) == {
        "reason": "history_changed", "common_messages": 1, "first_change": "messages[1]",
    }
    assert compare(a, view([system, image, {"role": "assistant", "content": "answer"}])) == {
        "reason": "append", "common_messages": 2, "first_change": "messages[2]",
    }
    assert fingerprint("p", {"messages": [{"reasoning_content": "private"}]}) is None


def test_same_task_name_isolated_and_restored_prefix_checks_actual_body():
    tracker = PrefixTracker()
    req = {"messages": [{"role": "user", "content": "x"}]}
    profile = ["provider", "a"]
    sha = fingerprint(profile, req)["view"]
    scope = {"invocation_id": "1", "task_id": "T-1"}
    tracker.start("r1", profile, req)
    detail = tracker.dispatch(scope, "r1", sha)
    tracker = PrefixTracker()
    tracker.restore({**scope, "request_id": "r1", "payload": {"client_prefix": detail}})
    tracker.start("r2", profile, req)
    assert tracker.dispatch({**scope, "invocation_id": "2"}, "r2", sha)["common_messages"] is None
    tracker.start("r3", profile, req)
    assert tracker.dispatch(scope, "r3", sha)["previous_view"] == sha
    tracker.start("r4", profile, req)
    assert tracker.dispatch(scope, "r4", "transformed")["current"] is None


def test_retracted_send_restores_previous_wire_prefix_live_and_after_reopen():
    from novelty_agent_framework.core.runtime_trace import RunTrace

    scope = {"stage_id": "stage"}
    tracker = PrefixTracker()
    events = [{"kind": "run.started", "event_id": "0", "metrics": {}}]

    def record(kind, **fields):
        events.append(dict(scope, kind=kind, event_id=str(len(events)), metrics={},
                           parents=[events[-1]["event_id"]], **fields))

    record("stage.started")
    for key in ("sent", "refused", "also_refused"):
        payload = {"messages": [key]}
        tracker.start(key, "p", payload)
        detail = tracker.dispatch(scope, key, fingerprint("p", payload)["view"])
        record("model.transport_invoked", request_id=key, payload={"client_prefix": detail})
    tracker.close("sent")
    for key in ("refused", "also_refused"):
        tracker.close(key, dispatched=False)
        record("model.not_dispatched", request_id=key)
    record("research.continuation")
    assert summarize(events)["dispatches"] == 1
    reopened = RunTrace.at_checkpoint(None, events).prefixes
    for current in (tracker, reopened):
        assert current.dispatch(scope, "next", None)["previous_request"] == "sent"


def test_unknown_is_not_a_cache_miss_and_duplicate_usage_is_counted_once():
    assert cached_input({}) is None
    assert cached_input({"prompt_tokens_details": {"cached_tokens": 0}}) == 0
    assert cached_input({"prompt_tokens_details": {"cache_write_tokens": 7}}, "cache_write_tokens") == 7
    assert cached_input({"input_tokens_details": {"cached_tokens": True}}) is None

    def event(kind, key, **metrics):
        return {"kind": "model." + kind, "request_id": key, "metrics": metrics}
    stats = summarize([
        *(event("transport_invoked", k) for k in ("a", "b", "c", "d")),
        event("response_parsed", "a", input_tokens=5, cached_input_tokens=3),
        event("response", "a", duration_ms=9, input_tokens=5, cached_input_tokens=3),
        event("response", "b", input_tokens=10, cached_input_tokens=0),
        event("response", "c", input_tokens=99),
        event("not_dispatched", "d"),
    ])
    assert stats["dispatches"] == 3 and stats["cache_unknown"] == 1
    assert stats["cache_positive_fraction_of_known"] == .5
    assert stats["cached_fraction_of_known_input"] == .2
    assert stats["requests"][0]["duration_ms"] == 9 and stats["requests"][0]["first_token_ms"] is None
