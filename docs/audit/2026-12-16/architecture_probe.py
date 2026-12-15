"""Observe Web, graph stage and run closure with an in-process model transport.

Use PYTHONPATH=backend/src:. python -B docs/audit/2026-12-16/architecture_probe.py.
All business fixtures and model messages are synthetic. No HTTP or real approval.
"""
import asyncio
import json
import logging
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from backend.env.model_client import (
    ChatMessage, ModelClientError, ModelProfile, ModelResponse, OpenAICompatibleChatClient,
)
from novelty_agent_framework.agents.demo import DemoCoordinator, DemoSearchPlanner, DemoTaskResearcher
from novelty_agent_framework.agents.evidence_reviewer import DemoEvidenceReviewer
from novelty_agent_framework.agents.point_extractor import DemoPointExtractor
from novelty_agent_framework.core.runtime_artifacts import RuntimeDebugConfig
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.runtime_trace import read_trace
from novelty_agent_framework.schemas import PaperInput
from novelty_agent_framework.schemas.research import TaskResearchResult
from novelty_agent_framework.services.workflow_service import NoveltyWorkflowService
from novelty_agent_framework.workflows.novelty import NoveltyWorkflow
from novelty_agent_framework.workflows.state import NoveltyWorkflowConfig, NoveltyWorkflowServices


async def scenario(root, mode, compact):
    calls = []
    models = [ModelProfile(alias=alias, model=alias) for alias in ("primary", "reserve")]
    client = OpenAICompatibleChatClient(
        models[0], fallback_profiles=models[1:] if mode == "deny" else ()
    )

    def offline_transport(model, messages, *, options=None):
        calls.append(model.profile.alias)
        if mode == "success":
            return ModelResponse(content="sample")
        raise ModelClientError("offline transport failure", failure_reason="model.transport")

    class Extract(DemoPointExtractor):
        def extract(self, *args, **kwargs):
            client.complete([ChatMessage(role="user", content="synthetic")])
            return super().extract(*args, **kwargs)

    def factory(output_root):
        services = NoveltyWorkflowServices(
            point_extractor=Extract(), coordinator=DemoCoordinator(),
            search_planner=DemoSearchPlanner(), reviewer=DemoEvidenceReviewer(),
            task_researcher=DemoTaskResearcher(ReferenceStore(output_root)),
        )
        config = NoveltyWorkflowConfig(
            max_rounds=1, metadata_verification_enabled=False,
            runtime_debug=RuntimeDebugConfig(
                output_root=output_root, archive_root=root / "archive", trace_mode=compact,
            ),
        )
        return NoveltyWorkflow(services, config=config, output_root=output_root)

    service = NoveltyWorkflowService(runs_root=root, workflow_factory=factory)
    key = service.create_run().task_id
    paper = PaperInput(paper_id="probe", title="Probe", abstract="One.", full_text="One.")
    with patch.object(OpenAICompatibleChatClient, "_complete", offline_transport):
        task = asyncio.create_task(service.execute(key, paper))
        try:
            if mode == "deny":
                async with asyncio.timeout(10):
                    while not (request := service.store.get(key).model_approval):
                        if task.done():
                            await task
                            raise AssertionError("approval not requested")
                        await asyncio.sleep(0.01)
                service.decide_model_switch(key, request["request_id"], False)
            await asyncio.wait_for(task, 20)
        finally:
            if not task.done():
                task.cancel()
                await asyncio.gather(task, return_exceptions=True)

    assert calls == ["primary"], calls
    snapshot = service.store.get(key)
    (directory,) = (root / key / "probe" / "runtime").glob("run-*")
    manifest = json.loads((directory / "manifest.json").read_text())
    events = sorted((event for f in (directory / "traces").glob("*.jsonl")
                     for event in read_trace(f)), key=lambda event: event["seq"])
    if compact:
        rows = [e["data"] for e in events if e["type"] == "stage.end"]
    else:
        rows = [json.loads(p.read_text()) for p in sorted((directory / "stages").glob("*/meta.json"))]
    stages = [(r["stage_name"], r["status"]) for r in rows if r["status"] != "NOT_RUN"]
    print(json.dumps({
        "compact": compact, "mode": mode, "transports": calls, "job": snapshot.status,
        "error": snapshot.error.code if snapshot.error else None,
        "manifest": manifest["status"], "end_time": manifest["end_time"] is not None,
        "summary": (directory / "summary.json").is_file(),
        "run.end": sum(e["type"] == "run.end" for e in events) if compact else None,
        "stages": stages,
    }))


async def binding(root, mode):
    """Hold everything except the injected service's returned task ID fixed."""
    class Planner(DemoSearchPlanner):
        async def aplan(self, point, task):
            plan = await super().aplan(point, task)
            return plan.model_copy(update={"task_id": "T-1"}) if mode == "plan" else plan

    class Researcher:
        async def ainvoke(self, request):
            task = request.research_task
            return TaskResearchResult(
                novelty_point_id=task.novelty_point_id,
                task_id="T-1" if mode == "result" else task.task_id,
                status="partial", steps_used=0, warnings=[f"originally {task.task_id}"],
            )

    services = NoveltyWorkflowServices(
        point_extractor=DemoPointExtractor(), coordinator=DemoCoordinator(),
        search_planner=Planner(), reviewer=DemoEvidenceReviewer(),
        task_researcher=Researcher(),
    )
    config = NoveltyWorkflowConfig(
        max_rounds=1, max_concurrency=1, metadata_verification_enabled=False,
        runtime_debug=RuntimeDebugConfig(output_root=root, archive_root=root / "archive", trace_mode=True),
    )
    workflow = NoveltyWorkflow(services, config=config, output_root=root)
    paper = PaperInput(paper_id="probe", title="Probe", abstract="One.", full_text="One.")
    error = None
    try:
        await workflow.arun(paper)
    except Exception as exc:
        error = type(exc).__name__
    folder = root / "probe"
    audit = folder / "candidate-audit.json"
    rows = json.loads(audit.read_text())["tasks"] if audit.is_file() else []
    attempts = {
        path.parent.name: json.loads(path.read_text())["warnings"]
        for path in sorted((folder / "research-runs").glob("*/*/attempt-1.json"))
    }
    print(json.dumps({
        "wrong_binding": mode, "error": error, "attempts": attempts,
        "audit_ids": [item["task_id"] for item in rows],
        "rendered": bool(workflow.last_rendered_report_path),
    }))


if __name__ == "__main__":
    logging.getLogger("novelty_agent_framework.services.workflow_service").disabled = True
    with TemporaryDirectory() as tmp:
        for compact in (True, False):
            for mode in ("success", "failure", "deny"):
                asyncio.run(scenario(Path(tmp) / str(compact) / mode, mode, compact))
        for mode in ("none", "plan", "result"):
            asyncio.run(binding(Path(tmp) / mode, mode))
