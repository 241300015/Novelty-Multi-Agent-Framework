from pathlib import Path
import runpy

audit = runpy.run_path(str(Path(__file__).resolve().parents[1] / "docs/agent-refactor/audit_message_order.py"))["audit"]

start = [{"role": "system"}, {"role": "user"}]
pair = {"role": "assistant", "tool_calls": [{"id": "a"}, {"id": "b"}]}
tools = [{"role": "tool", "tool_call_id": k} for k in "ab"]


def turn(i, messages, response=None, scope="one", withdrawn=False):
    def event(kind, seq, data=None):
        return dict(kind="model." + kind, request_id=str(i), invocation_id=scope, seq=i * 4 + seq, payload=data)

    yield event("request", 0, {"messages": messages})
    yield event("transport_invoked", 1)
    if withdrawn:
        yield event("not_dispatched", 2)
    else:
        yield event("response_parsed", 2, {"message": response or {"role": "assistant"}})


def test_counts_native_responses_once_and_excludes_withdrawals():
    later = start + [pair] + tools + [{"role": "user"}]
    result = audit([*turn(0, start, pair), *turn(1, later), *turn(2, later),
                    *turn(3, start + [start[0]], withdrawn=True)])
    assert result["wire"]["ordered"] == result["wire"]["user_after_tools"] == 2
    assert result["wire"]["late_system_requests"] == 0
    assert result["observed_pairing_error_fraction"] == [0, 1]


def test_a_misplaced_system_breaks_the_pair_and_orphan_prevents_complete_rate():
    result = audit([*turn(0, start, pair), *turn(1, start + [pair, tools[0], start[0], tools[1]])])
    assert result["wire"]["late_system_requests"] == result["wire"]["orphan"] == 1
    assert result["by_response"]["broken"] == 1
    assert result["observed_pairing_error_fraction"] is None
    result = audit([*turn(0, start, pair), *turn(1, start + [pair, tools[0]])])
    assert result["observed_pairing_error_fraction"] == [1, 1]


def test_never_assume_success_for_final_unseen_group_or_colliding_ids():
    result = audit([*turn(0, start, pair), *turn(1, start + [pair] + tools, scope="other")])
    assert result["by_response"]["unseen"] == 1 and result["observed_pairing_error_fraction"] is None
    result = audit([*turn(0, start, pair), *turn(1, start + [pair] + tools, pair)])
    assert result["by_response"]["ambiguous"] == 2 and result["observed_pairing_error_fraction"] is None
