"""Replay the recorded Luna ViT NP-2 budget boundary without calling a model."""
import argparse
import asyncio
import json
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from run_researcher_ab import MATERIALS, ROOT, build_trial, files, initialize_store, read
from backend.env import ModelResponse
from novelty_agent_framework.schemas import TaskResearchRequest


ORIGINAL = ROOT / "outputs/planner_benchmark/researcher-ab/20261124-frozen-route-context/private/luna-routes/dev-01/NP-2"


def wire_menu(messages):
    last = messages[-1].content if hasattr(messages[-1], "content") else messages[-1]["content"]
    if not last.startswith("Current Harness choices"):
        raise ValueError("Expected the current menu from the production text-choice harness")
    return json.loads(last.splitlines()[1])


class ScriptedChoices:
    def __init__(self, history):
        self.history = history
        self.turn = 0
        self.boundary_menu = None

    async def acomplete(self, messages, *, options=None):
        menu = wire_menu(messages)
        exposed = {key: self.policy.actions[key] for key in menu}
        if self.turn < len(self.history) - 1:
            expected = self.history[self.turn]
            choice, = [key for key, action in exposed.items()
                       if action.name == expected["tool"] and action.arguments == expected["arguments"]]
        else:
            if self.turn == len(self.history) - 1:
                self.boundary_menu = menu
            if any(action.name == "database_search" for action in exposed.values()):
                raise AssertionError("Discovery and three acquisitions used all four database calls")
            # After the real prefix, read the first offered material, skip further
            # acquisitions, and submit an empty draft when all reading is done.
            if not exposed:
                self.turn += 1
                return ModelResponse(content=json.dumps({"cards": [], "no_evidence_reason": "Scripted budget replay."}))
            choice = next((key for key, action in exposed.items() if action.name == "reader"), None)
            if choice is None:
                choice, = [key for key, action in exposed.items() if action.name == "_skip"]
        self.turn += 1
        return ModelResponse(content=json.dumps({"option_id": choice}))


async def replay(original, materials):
    historical = read(original / "result.json")
    history = read(original / "choices.json")
    assert len(history) == 9 and history[-1]["arguments"]["full_text_source_record_ids"]
    request = TaskResearchRequest.model_validate(read(original / "request.json"))
    original_menu = wire_menu(read(original / "calls/09.request.json")["messages"])
    assert history[-1]["option_id"] in original_menu and historical["status"] == "partial"
    assert "harness.budget.per_tool_exhausted" in [f["code"] for f in historical["execution_failures"]]
    with TemporaryDirectory() as temp:
        root = Path(temp)
        material_hashes = files(materials / "dev-01/references")
        initialize_store(root / "dev-01/NP-2", "dev-01", materials, material_hashes)
        agent, _, _ = build_trial(request, "luna", "routes", root)
        budget = read(original / "metrics.json")["configuration"]
        for key in ("max_tool_calls", "max_steps", "max_total_read_chars", "max_chars_per_read", "per_tool_limits"):
            assert getattr(agent.config, key) == budget[key], f"Budget changed for {key}"
        client = ScriptedChoices(history)
        client.policy = agent.harness.action_policy_factory(agent.tools, request)
        agent.harness.action_policy_factory = lambda _registry, _scope: client.policy
        agent.model_client = agent.harness.model_client = client
        result = await agent.ainvoke(request)
        old_actions = read(original / "actions.json")
        actions = read(root / "dev-01/NP-2/actions.json")
        assert len(old_actions) == 8 and actions[:len(old_actions)] == old_actions, result.warnings
        assert result.status.value == "completed" and not result.execution_failures

        corpus = read(materials / "dev-01/references/list.json")
        sizes = {a["artifact_id"]: a["provenance"]["readable_chars"] for a in corpus["artifacts"]
                 if a["role"] == "extracted_text"}
        body_ranges = {}
        for item in result.read_results:
            if item.role.value == "extracted_text":
                body_ranges.setdefault(item.artifact_id, []).append((item.char_start, item.char_end))
        assert len(body_ranges) == 3 and all(start == (spans[i-1][1] if i else 0) for spans in body_ranges.values()
                                             for i, (start, _) in enumerate(spans))
        assert all(spans[-1][1] == sizes[aid] for aid, spans in body_ranges.items())
        tools = Counter(a["tool"] for a in agent.tools.actions)
        total_chars = sum(r.char_end - r.char_start for r in result.read_results)
        assert tools["database_search"] == budget["per_tool_limits"]["database_search"]
        assert tools["reader"] <= budget["per_tool_limits"]["reader"] and sum(tools.values()) <= budget["max_tool_calls"]
        assert total_chars <= budget["max_total_read_chars"] and client.turn <= budget["max_steps"]
        return {
            "matched_executed_actions": len(old_actions), "old_ninth_menu": original_menu,
            "new_ninth_menu": client.boundary_menu, "original_status": historical["status"],
            "original_body_reads": sum(r["role"] == "extracted_text" for r in historical["read_results"]),
            "scripted_status": result.status.value, "scripted_turns": client.turn, "executions": dict(tools),
            "total_read_chars": total_chars, "body_ranges": body_ranges,
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--original", type=Path, default=ORIGINAL)
    parser.add_argument("--materials", type=Path, default=MATERIALS)
    args = parser.parse_args()
    print(json.dumps(asyncio.run(replay(args.original, args.materials)), ensure_ascii=False, indent=2))
