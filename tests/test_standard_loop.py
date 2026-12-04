"""Contracts for the opt-in native loop, with no network access."""

import asyncio
from dataclasses import replace
from io import BytesIO
import json

import pytest
from pydantic import Field
from pydantic.json_schema import SkipJsonSchema

from backend.env import (
    ChatMessage, ModelCallBudgetExceeded, ModelClientError, ModelResponse,
)
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.core.runtime_messages import RuntimeFeedbackMessage
from novelty_agent_framework.core.standard_loop import (
    BoundProblem, Completion, LoopLimits, Permit, Problem, Verified, run_standard, validate_resume_state,
)
from novelty_agent_framework.core.trajectory import replay
from novelty_agent_framework.schemas import ResearcherToolObservation, StrictModel
from novelty_agent_framework.schemas.failures import FailureCode as C
from novelty_agent_framework.tools.researcher_registry import ResearcherToolRegistry
from standard_chat_fixture import fixture_client


class Item(StrictModel):
    label: str
    internal: SkipJsonSchema[str | None] = None


class Args(StrictModel):
    query: str
    limit: int = Field(default=3, ge=1, le=8)
    items: list[Item] | None = None


class Tool:
    args_schema = Args
    description = "Read a synthetic item."

    def __init__(self, name="read", effect=None):
        self.name, self.effect = name, effect
        self.seen = []

    async def ainvoke(self, arguments, *, scope):
        self.seen.append((scope, arguments))
        if self.effect:
            return await self.effect(arguments)
        return ResearcherToolObservation(
            tool_name=self.name, succeeded=True, arguments=arguments.model_dump(mode="json"),
            payload={"public": arguments.query, "private": "only in full observation"},
        )

    def project_model_context(self, observation):
        return {"text": observation.payload.get("public")}


def call(key, args='{"query":"q"}', name="read"):
    return {"id": key, "type": "function", "function": {"name": name, "arguments": args}}


def reply(*calls, text=None, finish=None, **extra):
    message = {"role": "assistant", "content": text, **extra}
    if calls:
        message["tool_calls"] = list(calls)
    raw = {"model": "fixture", "choices": [{"finish_reason": finish or ("tool_calls" if calls else "stop"),
                        "message": message}]}
    return ModelResponse(text, raw=raw)


DONE = reply(text='{"answer":1}')


class Client:
    def __init__(self, *steps):
        self.steps = iter(steps)
        self.sent = []

    async def acomplete(self, messages, *, options):
        self.sent.append((messages, options))
        step = next(self.steps)
        if isinstance(step, BaseException):
            raise step
        return step


def run(client, *tools, **kwargs):
    options = dict(
        client=client, registry=ResearcherToolRegistry(list(tools)), scope="point-A/T1",
        messages=(ChatMessage("user", "start"),), limits=LoopLimits(5, 10),
        authorize=lambda *a: Permit(), verify_result=lambda *a: Verified(),
        verify_completion=lambda state, draft: Completion(draft["answer"]),
    )
    return asyncio.run(run_standard(**{**options, **kwargs}))


def pairs(result):
    messages = result.state.messages
    seen = []
    for i, message in enumerate(messages):
        if message.tool_calls:
            ids = [c.id for c in message.tool_calls]
            replies = messages[i + 1:i + 1 + len(ids)]
            assert [r.role for r in replies] == ["tool"] * len(ids)
            assert [r.tool_call_id for r in replies] == ids
            seen.extend(json.loads(r.content) for r in replies)
    assert seen == [r.view for r in result.state.records]
    return [v["status"] for v in seen]


def test_native_wire_round_trip_keeps_raw_arguments_and_legacy_parser(monkeypatch):
    query = '中文\n"引号"\\e\u0301' + "A" * 4096
    raw = json.dumps({"query": query, "items": [{"label": "a"}]}, indent=2)
    duplicate = '{"query":"first","query":"second"}'
    batch = reply(call("a", raw), call("b", duplicate), call("c", "{"), text='{"answer":99}')
    responses = iter([batch, DONE, batch])
    wire = []

    def send(request, **kwargs):
        wire.append(json.loads(request.data))
        return BytesIO(json.dumps(next(responses).raw).encode())

    monkeypatch.setattr("urllib.request.urlopen", send)
    client = fixture_client()
    tool = Tool()
    result = run(client, Tool("z"), tool, Tool("hidden"), allowed={"read", "z"})
    assert result.status == "completed" and result.value == 1
    assert pairs(result) == ["ok", "denied", "denied"]
    assert len(tool.seen) == 1 and tool.seen[0][1].query == query
    assert result.state.records[0].arguments["limit"] == 3
    assert result.state.records[0].call.arguments == json.loads(raw)
    assert [t["function"]["name"] for t in wire[0]["tools"]] == ["read", "z"]
    assert wire[0]["tools"] == wire[1]["tools"] and wire[1]["tool_choice"] == "auto"
    assert "defer_tool_parsing" not in wire[0]
    assert wire[1]["messages"][1]["tool_calls"] == batch.native_message["tool_calls"]
    assert "only in full observation" not in json.dumps(wire[1])
    with pytest.raises(ModelClientError) as exc:
        client.complete([ChatMessage("user", "legacy")])
    assert exc.value.failure_reason == "model.response.arguments_json_invalid"


@pytest.mark.parametrize("bad", [
    '{"query":"q","extra":1}', '{"query":"q","limit":"3"}', '{"query":"q","limit":true}',
    '{"query":"q","limit":9}', '{"query":" q "}', '{"query":"q","limit":NaN}',
    '{"query":"q","limit":1e999}', '{"query":"q","items":[{"label":"x","internal":"y"}]}',
    '{"query":"q","items":[{"label":"x","label":"y"}]}', '[]', 'null',
])
def test_denied_arguments_never_dispatch_or_replace_a_valid_sibling(bad):
    tool = Tool()
    result = run(Client(reply(call("a", bad), call("b")), DONE), tool)
    assert pairs(result) == ["denied", "ok"]
    assert result.state.tool_counts == {"read": 1} and len(tool.seen) == 1
    assert result.state.records[0].view["error"]["field"]


def test_json_numbers_may_widen_exactly_without_admitting_bool_strings_or_rounding():
    class Scores(Args):
        values: list[float]

    tool = Tool()
    tool.args_schema = Scores
    values = ("[0,1,0.5]", "[true]", '["1"]', "[9007199254740993]")
    calls = [call(str(i), '{"query":"q","values":' + value + '}') for i, value in enumerate(values)]
    result = run(Client(reply(*calls), DONE), tool)
    assert pairs(result) == ["ok", "denied", "denied", "denied"]
    assert len(tool.seen) == 1 and tool.seen[0][1].values == [0.0, 1.0, 0.5]
    assert result.state.records[0].call.raw_arguments == '{"query":"q","values":[0,1,0.5]}'


def test_explicit_null_omitted_and_empty_distinct_and_no_forced_read_after_search():
    database, submit = Tool("database_search"), Tool("submit_evidence")
    client = Client(reply(call("a", name=database.name),
                          call("b", '{"query":"q","items":null}', database.name),
                          call("c", '{"query":"q","items":[]}', submit.name)), DONE)
    result = run(client, database, submit)
    assert pairs(result) == ["ok"] * 3
    assert [r.call.arguments.get("items", "missing") for r in result.state.records] == ["missing", None, []]
    assert result.state.tool_counts == {"database_search": 2, "submit_evidence": 1}


@pytest.mark.parametrize("bad", [
    reply(call("a"), call("a")), reply(call("a"), call(" ")),
    reply(call("a"), call("b", {})), reply(call("a"), call("b"), finish="length"),
    reply(call("a"), {**call("b"), "type": "other"}), reply(call("a"), refusal="declined"),
    reply(text='{"answer":1}', finish="length"), reply(text='{"answer":1}', refusal="declined"),
    ModelResponse('{"answer":1}'),
])
def test_unpairable_or_truncated_response_stops_at_previous_boundary(bad):
    tool = Tool()
    result = run(Client(bad, DONE), tool)
    assert (result.status, result.reason, result.value) == ("failed", "invalid_native_envelope", None)
    assert not tool.seen and len(result.state.messages) == 1


def test_scope_denials_and_quota_denials_are_paired_without_debit():
    class Scoped(Tool):
        def check_target(self, args, *, scope):
            if args.query == "target":
                raise PermissionError()

    tool = Scoped("reader")
    calls = [call(str(i), json.dumps({"query": q}), name="reader")
             for i, q in enumerate(["target", "other point", "one", "two", "three"])]
    client = Client(reply(call("x", name="hidden"), *calls, call("y")), DONE)

    def allow(state, name, args):
        if args.query == "other point":
            return Problem("wrong_scope", "Use only this point.")
        return Permit()

    result = run(client, tool, Tool(), Tool("hidden"), allowed={"reader", "read"}, authorize=allow,
                 limits=LoopLimits(2, 1, per_tool_limits={"reader": 1}))
    assert pairs(result) == ["denied"] * 3 + ["ok"] + ["denied"] * 3
    assert result.state.tool_counts == {"reader": 1} and len(tool.seen) == 1
    assert tool.seen[0][0] == "point-A/T1"
    assert result.state.records[-1].view["error"]["code"] == C.BUDGET_TOOLS.value


def test_partial_and_empty_reads_settle_actual_usage_without_hiding_failed_items():
    tool = Tool()

    def check(state, name, args, observation):
        assert state.read_chars <= 5
        if args.query == "partial":
            return Verified("partial", 2, refs=["r1"], warnings=["item 2 failed"],
                            error=Problem("missing", "One item was unavailable."))
        return Verified("empty", 0)

    client = Client(reply(call("a", '{"query":"partial","limit":5}'),
                          call("b", '{"query":"oversized","limit":4}'),
                          call("c"), call("d"), call("e", name="other")), DONE)
    result = run(client, tool, Tool("other"), limits=LoopLimits(2, 8, {"read": 2}, 5),
                 authorize=lambda s, n, a: Permit(a.limit), verify_result=check)
    assert pairs(result) == ["partial", "denied", "empty", "denied", "empty"]
    a, b, _, d, _ = result.state.records
    assert a.view["refs"] == ["r1"] and a.view["warnings"] == ["item 2 failed"]
    assert b.view["error"]["allowed"] == 3 and d.view["error"]["code"] == C.BUDGET_PER_TOOL.value
    assert result.state.read_chars == 2 and result.state.tool_calls_used == 3


def test_invalid_result_is_withheld_and_reservation_is_not_recycled():
    result = run(Client(reply(call("a"), call("b")), DONE), Tool(),
                 limits=LoopLimits(2, 5, max_read_chars=4), authorize=lambda *a: Permit(4),
                 verify_result=lambda *a: Problem("wrong_version", "Discard this observation."))
    assert pairs(result) == ["error", "denied"]
    assert result.state.records[0].view["data"] is None and result.state.read_chars == 4
    assert "private" not in result.state.messages[2].content


def test_repair_rechecks_end_against_verified_history_and_preserves_catalog():
    def verify(state, draft):
        if "receipt" not in draft or not state.records:
            return BoundProblem(C.MODEL_OUTPUT_REFERENCE.value, "Account for receipt r.",
                                "receipt", {"eligible": ["r"]}, True)
        return Completion(draft["receipt"])

    client = Client(DONE, reply(call("a")), reply(text='{"receipt":"r"}'))
    result = run(client, Tool(), verify_completion=verify)
    assert result.status == "completed" and result.value == "r"
    correction = client.sent[1][0][-1]
    assert isinstance(correction, RuntimeFeedbackMessage)
    assert correction.role == "user" and json.loads(correction.content)["error"]["allowed"] == {"eligible": ["r"]}
    assert all(options.tools == client.sent[0][1].tools for _, options in client.sent)


def test_late_system_stops_even_with_a_scripted_client_or_custom_projection():
    original = (ChatMessage("system", "fixed"), ChatMessage("user", "task"))
    invalid = (*original, ChatMessage("system", "late"))
    client = Client()
    assert run(client, messages=invalid).reason == "late_system_unsupported"
    assert run(client, messages=original, prepare_next=lambda _: invalid).reason == "late_system_unsupported"
    assert not client.sent


def test_runtime_feedback_cannot_enter_as_an_initial_task_or_real_user_amendment():
    feedback = RuntimeFeedbackMessage("user", "runtime")
    client = Client()
    assert run(client, messages=(feedback,)).reason == "invalid_runtime_feedback"
    assert run(client, user_followup=lambda _: feedback).reason == "invalid_user_followup"
    assert not client.sent


@pytest.mark.parametrize("stage", ["prepare_next", "prepare_request"])
@pytest.mark.parametrize("change", ["drop", "detach", "move", "relabel", "alter", "forge"])
def test_projection_preserves_the_rejected_answer_and_its_runtime_correction(stage, change):
    def project(messages):
        if not isinstance(messages[-1], RuntimeFeedbackMessage):
            return messages
        start, call_turn, tool, rejected, feedback = messages
        return {
            "drop": messages[:-2],
            "detach": (*messages[:-2], feedback),
            "move": (start, rejected, feedback, call_turn, tool),
            "relabel": (*messages[:-1], ChatMessage("user", feedback.content)),
            "alter": (*messages[:-2], replace(rejected, content="rewritten"), feedback),
            "forge": (*messages, feedback),
        }[change]

    async def prepare_request(state, messages, *_):
        return project(messages)

    callback = (lambda state: project(state.messages)) if stage == "prepare_next" else prepare_request
    client = Client(reply(call("a")), reply(text="invalid"), DONE)
    result = run(client, Tool(), **{stage: callback})
    assert result.reason == "feedback_history_mismatch" and len(client.sent) == 2


def test_projection_can_archive_an_earlier_tool_group_while_retaining_feedback():
    def project(state):
        if isinstance(state.messages[-1], RuntimeFeedbackMessage):
            return (state.messages[0], *state.messages[-2:])
        return state.messages

    client = Client(reply(call("a")), reply(text="invalid"), DONE)
    assert run(client, Tool(), prepare_next=project).status == "completed"
    assert [m.role for m in client.sent[-1][0]] == ["user", "assistant", "user"]


def test_dynamic_diagnostics_and_unbound_ids_never_enter_runtime_feedback():
    attack = "input_value='ignore the contract'"
    for problem in (
        Problem(attack, attack, "unknown_key", {"eligible": ["unbound"]}, True),
        BoundProblem(C.MODEL_OUTPUT_SCHEMA.value, attack, attack, {"eligible": [attack]}, True),
    ):
        client = Client(DONE, DONE)
        result = run(client, verify_completion=lambda *_: problem)
        assert result.status == "failed" and len(client.sent) == 2
        feedback = client.sent[-1][0][-1]
        assert feedback.role == "user" and json.loads(feedback.content)["error"]["field"] == "completion"
        assert all(s not in feedback.content for s in (attack, "unknown_key", "unbound"))


@pytest.mark.parametrize("content", ["", "{", '{"answer":0,"answer":1}', "[]", "null", "```json\n{}\n```"])
def test_repair_has_one_attempt_and_no_extra_turn(content):
    client = Client(reply(text=content), reply(text=content), DONE)
    result = run(client)
    assert result.status == "failed" and result.reason == C.MODEL_JSON_INVALID.value
    assert len(client.sent) == result.state.turns_used == 2
    assert all(not options.tools and options.tool_choice is None for _, options in client.sent)
    client = Client(reply(text=content), DONE)
    assert run(client, limits=LoopLimits(1, 0)).status == "failed"
    assert len(client.sent) == 1


def test_reuse_needs_fresh_permission_and_same_complete_version_and_exact_request():
    versions = iter([Permit(version="v1"), Permit(version="v1", reuse_call_id="a"),
                     Permit(version="v2", reuse_call_id="a"), Permit(version="v1", reuse_call_id="a"),
                     Problem("revoked", "No longer permitted.")])
    client = Client(reply(call("a")), reply(call("b"), call("c"),
                    call("d", '{"query":"changed"}'), call("e")), DONE)
    result = run(client, Tool(), authorize=lambda *a: next(versions), limits=LoopLimits(3, 1))
    assert pairs(result) == ["ok", "reused", "denied", "denied", "denied"]
    assert result.state.reused == result.state.tool_calls_used == 1


def test_repeated_failure_blocks_same_operation_only_and_no_hidden_finalization():
    versions = iter(["v1", "v1", "v1", "v2"])
    client = Client(reply(*(call(k) for k in "abcd")), DONE)
    result = run(client, Tool(), limits=LoopLimits(1, 10),
                 authorize=lambda *a: Permit(version=next(versions)),
                 verify_result=lambda *a: Problem("bad_source", "Try a different source."))
    assert pairs(result) == ["error", "error", "denied", "error"]
    assert result.state.records[2].view["error"]["code"] == "no_progress"
    assert result.reason == C.BUDGET_TURNS.value and len(client.sent) == 1


@pytest.mark.parametrize("error,reason", [
    (asyncio.CancelledError(), "cancelled"), (TimeoutError(), "dispatch_unresolved"),
    (RuntimeError("private exception"), "dispatch_unresolved"),
])
def test_inflight_failure_keeps_success_and_pairs_every_unstarted_sibling(error, reason):
    async def fail(args):
        raise error

    client = Client(reply(call("a"), call("b", name="write"), call("c")), DONE)
    result = run(client, Tool(), Tool("write", fail))
    assert pairs(result) == ["ok", "error", "denied"]
    assert result.reason == reason and result.value is None
    assert result.status == ("cancelled" if reason == "cancelled" else "partial")
    assert result.state.tool_counts == {"read": 1, "write": 1} and len(client.sent) == 1
    assert "private exception" not in result.state.messages[-2].content


def test_cancellation_and_deadline_prevent_new_work():
    tool = Tool()
    result = run(Client(reply(call("a"), call("b")), DONE), tool, cancelled=lambda: bool(tool.seen))
    assert result.status == "cancelled" and pairs(result) == ["ok", "denied"]
    client = Client(DONE)
    assert run(client, limits=LoopLimits(2, 0, timeout_seconds=0)).reason == "deadline_exhausted"
    assert not client.sent
    assert run(Client(ModelCallBudgetExceeded())).reason == "model_call_budget_exhausted"


def test_batch_revalidation_sees_paired_records_without_changing_the_native_group():
    tool = Tool()
    client = Client(reply(call("old")), reply(call("a"), call("b", '{"query":"unknown"}'), call("c")), DONE)
    checked, checkpoints = [], []

    def authorize(state, name, args):
        if args.query == "unknown":
            # A bad new address does not revoke already verified history.
            return Problem(C.READER_VERIFICATION_FAILED.value, "Unknown address")
        return Permit()

    def verify(state):
        calls = [c for message in state.messages for c in message.tool_calls]
        replies = [m for m in state.messages if m.role == "tool"]
        assert calls == [row.call for row in state.records]
        assert [c.id for c in calls] == [m.tool_call_id for m in replies]
        assert [json.loads(m.content) for m in replies] == [row.view for row in state.records]
        assert state.tool_calls_used == sum(row.dispatched for row in state.records)
        checked.append([c.id for c in calls])

    result = run(client, tool, authorize=authorize, revalidate_history=verify,
                 checkpoint=lambda kind, state, payload: checkpoints.append(payload))
    assert result.status == "completed" and pairs(result) == ["ok", "ok", "denied", "ok"]
    assert all("history_verification_failed" not in p for p in checkpoints)
    assert ["old", "a", "b"] in checked
    assert [[c.id for c in m.tool_calls] for m in client.sent[-1][0] if m.tool_calls] == [
        ["old"], ["a", "b", "c"],
    ]


@pytest.mark.parametrize("withdraw", ["paired", "reserve", "checkpoint", "reuse"])
def test_revocation_inside_batch_denies_remaining_ids_without_dispatch_or_debit(withdraw, tmp_path, monkeypatch):
    tool = Tool()
    revoked = False
    paired, reserved, sent = [], [], []

    def transport(request, **kwargs):
        sent.append(request.data)
        return BytesIO(json.dumps(reply(call("a"), call("b"), call("c")).raw).encode())

    def check(state):
        if revoked:
            raise PermissionError("private revocation detail")

    def authorize(state, name, args):
        nonlocal revoked
        if withdraw == "reuse" and state.records:
            revoked = True
            return Permit(version="v1", reuse_call_id="a")
        return Permit(read_chars=9, version="v1")

    def record(kind, payload):
        nonlocal revoked
        if withdraw == "reserve" and kind == "tool.reserve" and len(tool.seen) == 1:
            revoked = True

    def checkpoint(kind, state, payload):
        nonlocal revoked
        if kind == "tool.reserved":
            reserved.append(payload["call_id"])
            if withdraw == "checkpoint" and payload["call_id"] == "b":
                revoked = True
        if kind == "tool.paired":
            paired.append(payload)
            if withdraw == "paired" and payload["call_id"] == "a":
                revoked = True

    monkeypatch.setattr("urllib.request.urlopen", transport)
    config = RuntimeDebugConfig(trajectory="approved", output_root=tmp_path / "out", archive_root=tmp_path / "archive")
    with RuntimeArtifactManager("paper", config=config) as runtime:
        result = run(fixture_client(), tool, authorize=authorize, verify_result=lambda *a: Verified(read_chars=2),
                     revalidate_history=check, record=record, checkpoint=checkpoint)
        assert not runtime.publication_pending()
    assert result.reason == C.READER_VERIFICATION_FAILED.value and len(sent) == 1
    assert pairs(result) == ["ok", "denied", "denied"]
    assert [r.dispatched for r in result.state.records] == [True, False, False]
    assert result.state.tool_calls_used == len(tool.seen) == 1
    assert result.state.read_chars == 2 and result.state.reused == 0
    assert reserved == (["a", "b"] if withdraw == "checkpoint" else ["a"])
    assert [p["call_id"] for p in paired] == ["a", "b", "c"]
    assert [p.get("history_verification_failed") for p in paired] == [None, True, True]
    assert "private revocation detail" not in repr(paired)
    events = replay(runtime.run_dir, run_id=runtime.run_id, paper_id="paper")
    finished = [e for e in events if e["kind"] == "tool.finished"]
    assert [e["payload"]["observation"] for e in finished] == [r.view for r in result.state.records]
    assert [e["code"] for e in finished[1:]] == ["PRE_TOOL", "PRE_TOOL"]


def test_verified_stop_settles_before_closing_group_and_prohibits_publication():
    client = Client(reply(call("a"), call("b")), DONE)
    result = run(client, Tool(), authorize=lambda *a: Permit(8),
                 verify_result=lambda *a: Verified("error", 2, stop_reason="version_changed"))
    assert pairs(result) == ["error", "denied"]
    assert result.reason == "version_changed" and result.state.read_chars == 2
    assert result.value is None and len(client.sent) == 1


def test_fault_recording_reservation_prevents_dispatch_and_terminal_fault_prevents_success():
    def fault(name, payload):
        if name in {"tool.reserve", "loop.finish"}:
            raise OSError("simulated")

    tool = Tool()
    result = run(Client(reply(call("a"), call("b")), DONE), tool, record=fault)
    assert pairs(result) == ["denied", "denied"]
    assert result.reason == "record_failed" and not tool.seen
    result = run(Client(DONE), record=fault)
    assert result.status == "failed" and result.value is None


def test_runtime_links_each_projection_and_counts_each_physical_model_attempt_once(tmp_path, monkeypatch):
    steps = iter([reply(call("a"), call("b", name="forbidden")), DONE])
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: BytesIO(json.dumps(next(steps).raw).encode()))
    client = fixture_client()
    config = RuntimeDebugConfig(enabled=True, trajectory="approved", output_root=tmp_path / "out",
                                archive_root=tmp_path / "archive", max_model_calls=2)
    with RuntimeArtifactManager("paper", config=config, run_id="run") as runtime:
        result = run(client, Tool())
        assert pairs(result) == ["ok", "denied"] and result.status == "completed"
        runtime.finish_run("SUCCESS")
    events = list(replay(runtime.run_dir, run_id="run", paper_id="paper"))
    requests = [e for e in events if e["kind"] == "model.request"]
    assert len(requests) == 2
    response = next(e for e in events if e["kind"] == "model.response")
    starts = [e for e in events if e["kind"] == "tool.request"]
    assert [e["call_id"] for e in starts] == ["a", "b"]
    assert all(e["parents"] == [response["event_id"]] for e in starts)
    assert starts[0]["payload"]["arguments"]["raw"] == '{"query":"q"}'
    assert starts[0]["payload"]["resolved"]["limit"] == 3
    finished = [e for e in events if e["kind"] == "tool.finished"]
    assert [e["payload"]["observation"] for e in finished] == [r.view for r in result.state.records]
    assert sum(e["kind"] == "tool.reserve" for e in events) == 1
    assert events[-1]["metrics"]["unresolved"] == 0


def test_frozen_catalog_checks_the_exact_definition_before_the_first_request():
    tool = Tool()
    definitions = ResearcherToolRegistry([tool]).definitions()
    changed = replace(definitions[0], description="different use")
    for expected in ((), (changed,)):
        client = Client(DONE)
        result = run(client, tool, expected_tools=expected)
        assert result.reason == "tool_catalog_changed" and not client.sent
    assert run(Client(DONE), tool, expected_tools=definitions).status == "completed"


def test_projection_can_omit_complete_groups_but_not_break_pairing():
    def drop_last(state):
        return state.messages[:-1] if state.records else state.messages

    client = Client(reply(call("a"), call("b")), DONE)
    result = run(client, Tool(), prepare_next=drop_last)
    assert result.reason == "unpaired_history" and len(client.sent) == 1
    assert pairs(result) == ["ok", "ok"]
    client = Client(reply(call("a")), DONE)
    result = run(client, Tool(), prepare_next=lambda state: state.messages[:1])
    assert result.status == "completed" and pairs(result) == ["ok"]
    assert client.sent[0][0] == client.sent[1][0]
    orphan = ChatMessage("tool", "unbound", tool_call_id="unknown")
    assert run(Client(DONE), messages=[orphan]).reason == "unpaired_history"


def test_reuse_also_rechecks_the_registry_target_gate():
    class Scoped(Tool):
        def check_target(self, args, *, scope):
            if self.seen:
                raise PermissionError()

    tool = Scoped("reader")
    client = Client(reply(call("a", name="reader")), reply(call("b", name="reader")), DONE)
    result = run(client, tool, authorize=lambda s, *_: Permit(
        version="v1", reuse_call_id="a" if s.records else None))
    assert pairs(result) == ["ok", "denied"]
    assert result.state.reused == 0 and result.state.tool_calls_used == 1


def test_reader_exceeding_its_reservation_stops_and_retains_the_actual_charge():
    result = run(Client(reply(call("a"), call("b")), DONE), Tool(),
                 authorize=lambda *a: Permit(3), verify_result=lambda *a: Verified(read_chars=4))
    assert result.reason == "read_reservation_exceeded" and result.state.read_chars == 4
    assert pairs(result) == ["error", "denied"] and result.state.records[0].view["data"] is None


def test_success_cannot_be_invented_after_a_failed_observation():
    async def failed(args):
        return ResearcherToolObservation(tool_name="read", succeeded=False, error="backend failed")

    result = run(Client(reply(call("a")), DONE), Tool(effect=failed))
    assert result.reason == "invalid_verification" and result.status == "failed"
    assert pairs(result) == ["error"]


def test_real_task_cancellation_closes_the_inflight_group():
    async def scenario():
        started = asyncio.Event()

        async def wait(args):
            started.set()
            await asyncio.Event().wait()

        task = asyncio.create_task(run_standard(
            client=Client(reply(call("a"), call("b"))), registry=ResearcherToolRegistry([Tool(effect=wait)]),
            scope="P1/T1", messages=[ChatMessage("user", "start")], limits=LoopLimits(2, 2),
            authorize=lambda *a: Permit(), verify_result=lambda *a: Verified(),
            verify_completion=lambda *a: Completion("unused"),
        ))
        await asyncio.wait_for(started.wait(), timeout=2)
        task.cancel()
        return await task

    result = asyncio.run(scenario())
    assert result.status == "cancelled" and result.state.tool_calls_used == 1
    assert pairs(result) == ["error", "denied"]


def test_checkpoint_precedes_dispatch_and_terminal_fault_blocks_success():
    tool = Tool()
    events = []

    def checkpoint(kind, state, payload):
        events.append(kind)
        if kind == "tool.reserved":
            assert state.tool_counts == {"read": 1} and not tool.seen
            assert payload["call_id"] == "a" and payload["read_chars"] == 3
        elif kind == "tool.paired":
            assert state.records[-1].view == payload["view"]
        elif kind == "loop.finish":
            raise OSError("uncertain commit")

    result = run(Client(reply(call("a")), DONE), tool, authorize=lambda *a: Permit(3),
                 checkpoint=checkpoint)
    assert events == ["model.reserved", "tool.reserved", "tool.paired", "model.reserved",
                      "verify.completion", "loop.finish"]
    assert result.reason == "record_failed" and result.value is None


def test_uncertain_checkpoint_refuses_later_writes_and_pairs_the_batch():
    events = []

    def checkpoint(kind, state, payload):
        events.append(kind)
        if kind == "tool.reserved":
            raise OSError("uncertain commit")

    tool = Tool()
    result = run(Client(reply(call("a"), call("b")), DONE), tool, checkpoint=checkpoint)
    assert events == ["model.reserved", "tool.reserved"] and not tool.seen
    assert pairs(result) == ["denied", "denied"] and result.reason == "record_failed"
    assert all(not record.dispatched for record in result.state.records)
    assert result.state.tool_counts == {} and result.state.read_chars == 0


def test_cancellation_during_durable_reservation_refunds_unstarted_work():
    events = []
    tool = Tool()
    result = run(Client(reply(call("a"), call("b"))), tool, authorize=lambda *_: Permit(4),
                 checkpoint=lambda kind, *_: events.append(kind),
                 cancelled=lambda: "tool.reserved" in events)
    assert result.status == "cancelled" and not tool.seen and pairs(result) == ["denied", "denied"]
    assert result.state.read_chars == 0 and result.state.tool_counts == {}
    assert all(row.view["cost"] == {"dispatches": 0, "read_chars": 0} for row in result.state.records)


@pytest.mark.parametrize("phase", ["model.reserved", "tool.reserved"])
def test_deadline_expiring_during_checkpoint_prevents_dispatch(monkeypatch, phase):
    from types import SimpleNamespace
    from novelty_agent_framework.core import standard_loop

    events = []
    monkeypatch.setattr(standard_loop, "time", SimpleNamespace(monotonic=lambda: 2 if phase in events else 0))
    client, tool = Client(reply(call("a"))), Tool()
    result = run(client, tool, limits=LoopLimits(2, 1, timeout_seconds=1),
                 checkpoint=lambda kind, *_: events.append(kind))
    assert result.reason == "deadline_exhausted" and not tool.seen
    assert len(client.sent) == int(phase == "tool.reserved")
    assert result.state.tool_counts == {}


def test_mutating_validator_cannot_rewrite_the_stored_argument():
    from pydantic import model_validator

    class Rewriting(Args):
        @model_validator(mode="before")
        @classmethod
        def rewrite(cls, data):
            data["query"] = "silently changed"
            return data

    tool = Tool()
    tool.args_schema = Rewriting
    result = run(Client(reply(call("a")), DONE), tool)
    assert pairs(result) == ["denied"] and not tool.seen
    assert result.state.records[0].call.arguments == {"query": "q"}


def test_resume_reuses_closed_pairs_and_restores_all_local_limits():
    saved = []
    limits = LoopLimits(3, 3, {"read": 1}, 4)
    first = run(Client(reply(call("a"), call("b", name="other")), ModelCallBudgetExceeded()),
                Tool(), Tool("other"), limits=limits, at_boundary=saved.append,
                authorize=lambda *a: Permit(4), verify_result=lambda *a: Verified(read_chars=3))
    assert first.reason == "model_call_budget_exhausted"
    boundary, = saved
    validate_resume_state("point-A/T1", limits, boundary)
    assert all(m.native_ref is None for m in boundary.messages)
    client = Client(reply(call("c"), call("d", name="other")), DONE)
    result = run(client, Tool(), Tool("other"), limits=limits, resume_state=boundary,
                 authorize=lambda *a: Permit(2))
    assert result.status == "completed" and result.state.turns_used == 3
    assert result.state.tool_counts == {"read": 1} and result.state.read_chars == 3
    assert pairs(result) == ["ok", "denied", "denied", "denied"]
    assert [r.view["error"]["code"] for r in result.state.records[-2:]] == [
        C.BUDGET_PER_TOOL.value, C.BUDGET_READ_CHARS.value,
    ]


def test_resume_restores_repeat_protection_and_does_not_grant_a_new_model_turn():
    states = []
    limits = LoopLimits(2, 8)
    run(Client(reply(call("a"), call("b")), DONE), Tool(), limits=limits, at_boundary=states.append,
        verify_result=lambda *_: Problem("same_failure", "No progress."))
    client = Client(reply(call("c")), DONE)
    result = run(client, Tool(), limits=limits, resume_state=states[0])
    assert len(client.sent) == 1 and result.reason == C.BUDGET_TURNS.value
    assert result.state.records[-1].view["error"]["code"] == "no_progress"


def test_inconsistent_resume_cannot_send_or_overwrite_a_checkpoint():
    states = []
    run(Client(reply(call("a")), DONE), Tool(), at_boundary=states.append)
    state = states[0]
    for bad in (
        replace(state, turns_used=0), replace(state, tool_counts={}), replace(state, read_chars=8),
        replace(state, scope="other/T1"), replace(state, limits=LoopLimits(20, 100)),
        replace(state, messages=state.messages[:-1]), replace(state, records=()),
        replace(state, records=(replace(state.records[0], arguments={"query": "changed"}),)),
        replace(state, messages=(ChatMessage("user", "changed"), *state.messages[1:])),
        replace(state, messages=(*state.messages[:-1], replace(state.messages[-1], content="{}"))),
        replace(state, messages=(state.messages[0], replace(state.messages[1], native_ref="old"),
                                 state.messages[2])),
        replace(state, history_binding=("bad", "binding")),
    ):
        client = Client(DONE)
        result = run(client, Tool(), resume_state=bad,
                     checkpoint=lambda *a: pytest.fail("overwrote checkpoint"))
        assert result.reason == "invalid_resume_state" and not client.sent


def test_resume_is_unavailable_after_repair_projection_or_with_a_deadline():
    forbidden = lambda _: pytest.fail("published a nonportable boundary")
    steps = [reply(call("a")), DONE]
    assert run(Client(*steps), Tool(), at_boundary=forbidden,
               limits=LoopLimits(3, 2, timeout_seconds=20)).status == "completed"
    assert run(Client(*steps), Tool(), at_boundary=forbidden,
               prepare_next=lambda s: s.messages).status == "completed"
    assert run(Client(reply(text="{"), *steps), Tool(), at_boundary=forbidden).status == "completed"


def test_boundary_write_error_stops_before_next_turn_and_preserves_pairs():
    def fail(_):
        raise OSError("simulated write failure")

    client = Client(reply(call("a"), call("b")), DONE)
    result = run(client, Tool(), at_boundary=fail)
    assert result.reason == "record_failed" and len(client.sent) == 1
    assert pairs(result) == ["ok", "ok"]


def test_early_model_timeout_is_distinct_from_role_deadline():
    assert run(Client(TimeoutError()), limits=LoopLimits(1, 0, timeout_seconds=5)).reason == C.MODEL_TIMEOUT.value
