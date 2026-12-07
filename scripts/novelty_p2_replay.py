"""Compare a fixed Planner–Provider–Reader–Validator path across S0 and S1."""

from __future__ import annotations

import argparse
import asyncio
from dataclasses import fields
import json
from pathlib import Path
import tempfile
from unittest.mock import patch

import httpx

from backend.env import ModelProfile, OpenAICompatibleChatClient
from novelty_agent_framework.agents import DefaultEvidenceValidator, DemoCoordinator, DemoPointExtractor
from novelty_agent_framework.agents.independent_search_planner import IndependentSearchPlannerAgent
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.persistence import ReferenceStore, persist_workflow_input
from novelty_agent_framework.schemas import NoveltyPoint, PaperInput, ResearchTask
from novelty_agent_framework.schemas.domain import INDEPENDENT_ROUTE_LEVELS
from novelty_agent_framework.tools import EvidenceCardBuilder, ReaderTool, ReferenceArtifactReaderTool, ResearcherToolRegistry
from novelty_agent_framework.tools.database_search import DatabaseSearchTool, RetrievalSource, StructuredSourceRetrievalTool
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.database_search.providers.arxiv_web import ArxivWebSearchTool, ArxivWebSession
from novelty_agent_framework.workflows import NoveltyWorkflow, NoveltyWorkflowConfig, NoveltyWorkflowServices
from novelty_agent_framework.workflows import TaskResearcherConfig, TaskResearcherWorkflow


class _Response:
    status = 200
    headers = {}

    def __init__(self, value):
        self.value = value

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return None

    def read(self):
        return json.dumps(self.value).encode()


def _parse_tool(payload):
    message = next(row for row in reversed(payload["messages"]) if row["role"] == "tool")
    return json.loads(message["content"])


def _call(name, **arguments):
    return {"content": None, "tool_calls": [{
        "id": f"fixture-{name}", "type": "function",
        "function": {"name": name, "arguments": json.dumps(arguments)},
    }]}


class _FixedModelTransport:
    def __init__(self):
        self.requests = []

    def __call__(self, req, **_):
        payload = json.loads(req.data)
        self.requests.append(payload)
        step = len(self.requests)
        if step == 1:
            concepts = [["molecular graph representation"], ["wavelet denoising"], ["noise reduction"]]
            message = {"content": json.dumps({"routes": [
                {"level": level, "purpose": level, "verify_on_read": "Read the stated method",
                 "concepts": [terms]}
                for level, terms in zip(INDEPENDENT_ROUTE_LEVELS, concepts, strict=True)
            ]})}
        elif step == 2:
            message = _call("database_search", source_id="arxiv")
        elif step == 3:
            response = _parse_tool(payload)
            assert response["results"], response.get("execution_summary")
            found = response["results"][0]
            if found["artifact_ids"]:
                message = _call("reader", artifact_id=found["artifact_ids"][0], max_chars=400)
            else:
                message = _call("reader", candidate={
                    "source_record_id": found["source_record_id"], "part": "abstract",
                }, max_chars=400)
        elif step == 4:
            data = _parse_tool(payload)
            read = data.get("read_result") or (data.get("read_results") or [data])[0]
            quote = read["text"][:65].strip()
            message = {"content": json.dumps({
                "cards": [{"main_contribution": "Fixed replay card",
                           "overlaps": ["molecular graph representation"], "differences": [],
                           "quotes": [{"quote": quote, "interpretation": "A limited excerpt",
                                       "confidence": 0.9}],
                           "possible_baseline": True, "relevance": 0.9, "confidence": 0.9}],
                "no_evidence_reason": None,
            })}
        else:
            raise AssertionError(f"unexpected model request {step}")
        return _Response({"id": f"fixed-{step}", "choices": [{"message": message}]})


def _normalize_model_requests(requests):
    # Predeclared non-business differences. Messages including all dynamic
    # budget text, tool receipts, tool schemas and actions remain comparable.
    output = json.loads(json.dumps(requests))
    for payload in output:
        for message in payload["messages"]:
            content = message["content"]
            prefix = "MACHINE_RUNTIME_STATE\n"
            if message["role"] == "system" and isinstance(content, str) and content.startswith(prefix):
                state = json.loads(content[len(prefix):])
                state["invocation_id"] = "<invocation-id>"
                message["content"] = prefix + json.dumps(state, ensure_ascii=False, sort_keys=True)
    return output


def _normal_search(rows):
    return [row.model_dump(mode="json", exclude={"started_at", "completed_at", "execution_id"}) for row in rows]


async def replay(temporary, html, *, legacy_projection, new_projection, harness_status=None):
    provider_requests = []

    def provider(request):
        provider_requests.append({"method": request.method, "url": str(request.url)})
        return httpx.Response(200, text=html)

    http = httpx.Client(transport=httpx.MockTransport(provider))
    web = ArxivWebSearchTool(session=ArxivWebSession(client=http, min_interval=0, max_retries=0))
    store = ReferenceStore(temporary)
    retrieval = StructuredSourceRetrievalTool(
        source=RetrievalSource(source_id="arxiv", query_adapter=ArxivQueryAdapter(), search_tool=web),
        reference_store=store, full_text_limit=0,
    )
    driver = _FixedModelTransport()
    client = OpenAICompatibleChatClient(ModelProfile(
        alias="wire-fixture", model="wire-fixture", base_url="http://fixture.invalid/v1", api_key="fixture",
    ))
    config = RuntimeDebugConfig(output_root=temporary, archive_root=temporary / "archive")
    settings = {}
    if harness_status is not None:
        settings["harness_status"] = harness_status
    elif new_projection or any(field.name == "harness_status" for field in fields(TaskResearcherConfig)):
        from novelty_agent_framework.schemas.harness_status import HarnessStatusConfig

        settings["harness_status"] = HarnessStatusConfig(
            mode="status_and_protocol" if new_projection else "off",
        )
    researcher = TaskResearcherWorkflow(
        client, ResearcherToolRegistry([DatabaseSearchTool({"arxiv": retrieval}, store),
                                       ReaderTool(ReferenceArtifactReaderTool(store))]),
        EvidenceCardBuilder(store), config=TaskResearcherConfig(
            runtime_state_projection=legacy_projection, reuse_reader_results=legacy_projection, **settings,
        ),
    )
    planner = IndependentSearchPlannerAgent(client, prompt_name="search_planner/routes", **settings)
    workflow = NoveltyWorkflow(NoveltyWorkflowServices(
        coordinator=DemoCoordinator(), task_researcher=researcher, search_planner=planner,
        point_extractor=DemoPointExtractor(), validator=DefaultEvidenceValidator(),
    ), config=NoveltyWorkflowConfig(metadata_verification_enabled=False, runtime_debug=config, **settings))
    paper = PaperInput(paper_id="phase2-replay", title="Synthetic query paper",
                       full_text="Fixture description of a distinct molecular representation.")
    point = NoveltyPoint(point_id="NP-1", claim="Molecular graph representation",
                         technical_features=["different signal representation"])
    task = ResearchTask(task_id="T-1", novelty_point_id="NP-1", language="en", task_type="literature_search")
    run_id = "phase2-fixed"
    persist_workflow_input(paper, output_root=temporary, run_id=run_id)
    manager = RuntimeArtifactManager(paper.paper_id, config=config, run_id=run_id)
    initial = {"run_id": run_id, "current_point": point, "current_task": task,
               "subject_paper_id": paper.paper_id}
    token = None
    if new_projection:
        from novelty_agent_framework.core.harness_state import HarnessRunState, current_harness_run
        token = current_harness_run.set(HarnessRunState(run_id))
    try:
        with manager, patch("urllib.request.urlopen", driver):
            planned = await workflow._plan_research_task(initial)
            plan = planned["search_plans"][0]
            result = await workflow._run_research_task({**initial, "current_search_plan": plan})
            outcome = result["task_research_results"][0]
            validation = await workflow._validate_evidence({
                **result, "paper": paper, "run_id": run_id,
                "all_research_tasks": [task], "novelty_points": [point],
                "search_plans": [plan],
            })
    finally:
        if token is not None:
            current_harness_run.reset(token)
        http.close()
    assert outcome.status.value == "completed", outcome.warnings
    assert len(provider_requests) and outcome.candidate_audit and outcome.read_results and outcome.evidence_cards
    assert len(driver.requests) == 4
    output = {
        "planner_model_requests": _normalize_model_requests(driver.requests[:1]),
        "researcher_model_requests": _normalize_model_requests(driver.requests[1:]),
        "provider_requests": provider_requests,
        "search_plan": plan.model_dump(mode="json"),
        "search_executions": _normal_search(outcome.search_executions),
        "candidates": [item.model_dump(mode="json") for item in outcome.candidate_audit],
        "reads": [item.model_dump(mode="json") for item in outcome.read_results],
        "evidence_cards": [item.model_dump(mode="json") for item in outcome.evidence_cards],
        "validator_accepted": [item.card_id for item in validation["validator_accepted_cards"]],
        "validator_rejected": [item.model_dump(mode="json") for item in validation["rejected_evidence"]],
        "status": outcome.status.value, "steps": outcome.steps_used,
    }
    if new_projection:
        output["status_trace"] = [
            json.loads(p.read_text()) for p in sorted((manager.run_dir / "harness_state").glob("*.json"))
        ]
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", required=True, type=Path,
                        help="Checkout providing Python modules and the fixed HTML fixture")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--new-projection", action="store_true")
    args = parser.parse_args()
    html = (args.source_root / "tests/fixtures/arxiv_web/search_advanced.html").read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix="novelty-p2-fixed-replay-") as temporary:
        rows = {
            name: asyncio.run(replay(Path(temporary) / name, html, legacy_projection=legacy,
                                     new_projection=args.new_projection))
            for name, legacy in [("legacy_projection_off", False), ("legacy_projection_on", True)]
        }
    args.output.write_text(json.dumps(rows, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                           encoding="utf-8")


if __name__ == "__main__":
    main()
