"""Offline smoke tests for the Compact Trace recorder."""
import json
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path

from backend.env import ModelCallBudgetExceeded, ModelCallEvent, ModelResponse
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.runtime_trace import read_trace


class TraceTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def manager(self, trace=True):
        return RuntimeArtifactManager("paper", run_id="trace" if trace else "legacy",
            config=RuntimeDebugConfig(output_root=self.root, archive_root=self.root / "archive",
                                      trace_mode=trace))

    def call(self, manager, number, payload, complete=True):
        params = dict(alias="local", provider="offline", model="test",
                      started_at=datetime.now(timezone.utc), message_count=len(payload["messages"]),
                      request_payload=payload, call_id=str(number))
        manager.record_model_call(ModelCallEvent(**params, phase="START", duration_ms=0))
        if complete:
            manager.record_model_call(ModelCallEvent(**params, phase="TRANSPORT_INVOKED", duration_ms=1))
            manager.record_model_call(ModelCallEvent(**params, duration_ms=10,
                response=ModelResponse(content="answer", usage={"prompt_tokens": 10,
                                      "completion_tokens": 2, "total_tokens": 12})))

    def test_review_closure_available_before_run_summary(self):
        m = self.manager()
        stage = m.start_stage("review_evidence", {
            "novelty_points": [{"point_id": "NP-1"}],
            "validator_accepted_cards": [], "raw_evidence": [],
        })
        m.finish_stage(stage, {"evidence_cards": [], "novelty_reviews": []})
        events = list(read_trace(next((m.run_dir / "traces").glob("*.jsonl"))))
        end = next(e["data"] for e in events if e["type"] == "stage.end")
        self.assertNotIn("debug_details", end)
        self.assertEqual(end["reviewer_check"], {
            "cards_preserved": True, "missing_review_point_ids": ["NP-1"],
            "unresolved_evidence_ids": [],
        })
        m.finish_run("SUCCESS")

    def test_context_replacement_and_nested_scope(self):
        m = self.manager()
        outer = m.start_stage("researcher", {"current_task": {"novelty_point_id": "NP1", "task_id": "T1"}})
        a, b, c = [{"role": "user", "content": x * 5000} for x in "ABC"]
        history = [[a], [a, b], [c, b], [b, a, b]]
        for i, messages in enumerate(history):
            self.call(m, i, {"messages": messages, "tools": [{"name": "read"}]})
        inner = m.start_stage("reader", {})
        self.call(m, 8, {"messages": [b], "api_key": "private-value"})
        m.finish_stage(inner, {})
        m.finish_stage(outer, {})
        summary, archive = m.finish_run("SUCCESS")
        self.assertIsNone(archive)
        self.assertFalse((m.run_dir / "stages").exists())
        totals = json.loads(summary.read_text("utf8"))["llm_usage"]["totals"]
        self.assertEqual(totals["calls"], 5)
        self.assertEqual(totals["input_tokens"], 50)
        path = m.run_dir / "traces/stage_0001.jsonl"
        events = list(read_trace(path))
        self.assertEqual([e["data"]["request_payload"]["messages"] for e in events
                          if e["type"] == "model.request"], history)
        self.assertEqual(path.read_text("utf8").count("A"*5000), 1)
        child = path.with_name("stage_0002.jsonl")
        self.assertNotIn("private-value", child.read_text("utf8"))
        self.assertEqual(next(read_trace(child))["data"]["parent_stage_id"], outer.stage_id)
        self.assertEqual(sum(e["type"] == "model.response" for e in events), 4)

    def test_interruption(self):
        m = self.manager()
        self.call(m, 1, {"messages": []}, complete=False)
        path = m.run_dir / "traces/workflow.jsonl"
        with path.open("ab") as f:
            f.write(b'{"type":')
        self.assertEqual(list(read_trace(path))[-1]["type"], "model.request")

    def test_failure(self):
        m = self.manager()
        stage = m.start_stage("researcher", {})
        handle = m.start_tool_call("reader", agent_arguments={}, resolved_arguments={})
        exc = RuntimeError("offline")
        exc.code = "provider.request.timeout"
        m.finish_tool_call(handle, raw_result={}, normalized_result={}, succeeded=False, error=exc)
        m.fail_stage(stage, exc)
        summary, _ = m.finish_run("FAILED", error=exc)
        events = list(read_trace(m.run_dir / "traces/stage_0001.jsonl"))
        self.assertIn("tool.end", [e["type"] for e in events])
        self.assertTrue(any(e["type"] == "error" and e["data"].get("code") == exc.code for e in events))
        data = json.loads(summary.read_text("utf8"))
        self.assertEqual(data["run"]["status"], "FAILED")
        self.assertFalse(any(d["status"] == "ERROR" for d in data["diagnostics"]))

    def test_legacy(self):
        m = self.manager(False)
        stage = m.start_stage("researcher", {})
        self.call(m, 1, {"messages": []})
        m.finish_stage(stage, {})
        _, archive = m.finish_run("SUCCESS")
        self.assertTrue(list((archive / "llm_calls").glob("*.json")))
        self.assertFalse((m.run_dir / "traces").exists())

    def test_budget_rejection(self):
        m = RuntimeArtifactManager("paper", config=RuntimeDebugConfig(
            output_root=self.root, trace_mode=True, max_model_calls=1))
        self.call(m, 1, {"messages": []})
        with self.assertRaises(ModelCallBudgetExceeded):
            self.call(m, 2, {"messages": []})
        event = list(read_trace(m.run_dir / "traces/workflow.jsonl"))[-1]
        self.assertEqual(event["data"]["code"], "model.budget.calls_exhausted")
        self.assertEqual(event["data"]["client_call_id"], "2")


def test_workflow_defaults_to_compact_and_honors_explicit_legacy(tmp_path, monkeypatch):
    from novelty_agent_framework.config import build_workflow, load_application_config
    from novelty_agent_framework.config.loader import legacy_shape

    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "fixture-only")
    for overrides, expected in [({}, True), ({"project": {"runtime_debug": {"trace_mode": False}}}, False)]:
        config = load_application_config(environ={}, overrides=overrides)
        for source in (config, legacy_shape(config)):
            workflow = build_workflow(source, output_root=tmp_path)
            assert workflow.config.runtime_debug.trace_mode is expected
