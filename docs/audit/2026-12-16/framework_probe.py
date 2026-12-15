"""Native tool execution and nested retries, without network, model or repo writes."""
import asyncio
import json
import os
from dataclasses import dataclass
from importlib.metadata import version
from typing import TypedDict

for key in ("LANGSMITH_TRACING", "LANGCHAIN_TRACING", "LANGCHAIN_TRACING_V2"):
    os.environ[key] = "false"

import httpx
from langchain_core.messages import AIMessage
from langchain_core.tools import tool
from langgraph.graph import END, START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, ToolRuntime
from langgraph.types import RetryPolicy

from backend.env import ModelResponse, ModelToolCall
from novelty_agent_framework.core.tool_call_harness import ToolCallHarness
from novelty_agent_framework.schemas import ResearcherToolObservation, StrictModel
from novelty_agent_framework.tools.database_search.providers.common import (
    HttpRequestPolicy, ProviderRequestError, ResilientHttpClient, raise_for_provider_status,
)
from novelty_agent_framework.tools.researcher_registry import ResearcherToolRegistry


@dataclass(frozen=True)
class Scope:
    run_id: str = "trusted-run"


class Args(StrictModel):
    value: str


class Recorder:
    name = "echo"
    description = "Echo a short argument."
    args_schema = Args

    def __init__(self):
        self.log = []
        self.active = self.high = 0

    async def ainvoke(self, arguments, *, scope):
        self.log.append((scope.run_id, arguments.value))
        self.active += 1
        self.high = max(self.high, self.active)
        await asyncio.sleep(0.01)
        self.active -= 1
        return ResearcherToolObservation(
            tool_name=self.name, arguments=arguments.model_dump(), succeeded=True,
            payload={"answer": arguments.value, "internal": "raw-only"},
        )

    def project_model_context(self, observation):
        return {"answer": observation.payload["answer"]}


class Script:
    def __init__(self, calls):
        self.responses = iter([
            ModelResponse(content=None, tool_calls=tuple(
                ModelToolCall(id=c["id"], name="echo", arguments=c["args"]) for c in calls
            )),
            ModelResponse(content="done"),
        ])

    async def acomplete(self, messages, *, options):
        return next(self.responses)


async def run(case, calls):
    recorder = Recorder()
    registry = ResearcherToolRegistry([recorder])
    dropped = []
    if case == "harness":
        result = await ToolCallHarness(Script(calls), registry).run(
            system_prompt="demo", initial_user_message="test", scope=Scope(),
        )
        replies = [e.message for e in result.trace if e.kind == "tool_result"]
        for event in result.trace:
            if event.kind == "error" and "SERIAL_FIRST_CALL" in event.detail:
                dropped.extend(json.loads(event.detail)["dropped_tool_call_ids"])
    else:
        @tool(response_format="content_and_artifact")
        async def echo(value: str, runtime: ToolRuntime[Scope]):
            """Echo a short argument."""
            obs = await registry.execute("echo", {"value": value}, scope=runtime.context)
            return json.dumps(registry.project_model_context("echo", obs)), obs

        assert set(echo.tool_call_schema.model_json_schema()["properties"]) == {"value"}
        builder = StateGraph(MessagesState, context_schema=Scope)
        builder.add_node("tools", ToolNode([echo]))
        builder.add_edge(START, "tools")
        builder.add_edge("tools", END)
        selected = calls
        if case == "node-first":
            selected = calls[:1]
            dropped = [c["id"] for c in calls[1:]]
        response = await builder.compile().ainvoke(
            {"messages": [AIMessage(content="", tool_calls=selected)]},
            config={"max_concurrency": 1}, context=Scope(),
        )
        replies = response["messages"][1:]
        assert all(r.artifact.payload["internal"] == "raw-only" for r in replies)

    shown = [(m.tool_call_id, json.loads(m.content)) for m in replies]
    snapshot = (recorder.log, recorder.high, shown, dropped)
    print(case, len(calls), json.dumps(snapshot))
    return snapshot


class State(TypedDict):
    ok: bool


def retry_probe(transport_retries, graph_attempts):
    """Build a hypothetical node. Nova does not attach this outer retry today."""
    attempts = []
    physical = []

    def unavailable(request):
        physical.append(request.method)
        return httpx.Response(503)

    with httpx.Client(transport=httpx.MockTransport(unavailable), trust_env=False) as http:
        client = ResilientHttpClient(http, policy=HttpRequestPolicy(
            max_retries=transport_retries, retry_backoff_seconds=0,
        ))

        def request(state):
            attempts.append(1)
            response = client.get("https://stub.invalid")
            raise_for_provider_status(response, provider="stub")
            return {"ok": True}

        graph = StateGraph(State)
        policy = None if graph_attempts == 1 else RetryPolicy(
            max_attempts=graph_attempts, initial_interval=0, jitter=False,
            retry_on=ProviderRequestError,
        )
        graph.add_node("request", request, retry_policy=policy)
        graph.add_edge(START, "request")
        graph.add_edge("request", END)
        try:
            graph.compile().invoke({"ok": False})
        except ProviderRequestError as exc:
            assert exc.status_code == 503
        else:
            raise AssertionError("expected final 503")
        print("503", transport_retries, graph_attempts, len(attempts), len(physical))
        assert len(attempts) == graph_attempts
        assert len(physical) == graph_attempts * (transport_retries + 1)


async def main():
    print({p: version(p) for p in ["langgraph", "langgraph-prebuilt", "langchain-core"]})
    for count in (1, 2):
        calls = [{"name": "echo", "args": {"value": str(i)}, "id": f"id-{i}"}
                 for i in range(count)]
        baseline = await run("harness", calls)
        vanilla = await run("node", calls)
        guarded = await run("node-first", calls)
        assert guarded == baseline
        assert baseline[:3] == ([("trusted-run", "0")], 1, [("id-0", {"answer": "0"})])
        if count == 1:
            assert vanilla == baseline
        else:
            assert baseline[3] == ["id-1"]
            assert sorted(vanilla[0]) == [("trusted-run", "0"), ("trusted-run", "1")]
            assert vanilla[1] == 2 and vanilla[3] == []


if __name__ == "__main__":
    asyncio.run(main())
    for retries, attempts in [(2, 1), (2, 2), (0, 2)]:
        retry_probe(retries, attempts)
