"""Compare actual consumer settings; no transport. Run at repository root."""
import json
import os
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from novelty_agent_framework.config.factory import build_workflow
from novelty_agent_framework.config.loader import load_application_config, legacy_shape
from novelty_agent_framework.agents.search_planner import SearchPlannerExhaustedError
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import StructuredSourceRetrievalRequest
from novelty_agent_framework.tools.database_search import RetrievalSource

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tests"))
from test_independent_search_routes import PlannerClient, POINT, TASK, route_payload


def dispatch(workflow, k):
    source, = workflow.services.task_researcher.tools.get("database_search").tools_by_source.values()
    limits = []

    class Fixture:
        source_id = source.source_id

        def search(self, query, *, limit):
            limits.append(limit)
            ids = [f"2010.{12000 + 10 * len(limits) + i}" for i in range(limit)]
            return [SearchHit(source_id=self.source_id, document_id=x, external_id=x,
                              title="Test " + x) for x in ids]

    source.source = RetrievalSource(source_id=source.source_id, query_adapter=source.source.query_adapter,
                                    search_tool=Fixture())
    source.material_provider = None
    payload = route_payload()
    for route in payload["routes"]:
        while len(route["concepts"]) < 3:
            route["concepts"].append([f"filter {len(route['concepts'])}"])
    planner = workflow.services.search_planner
    planner.model_client = PlannerClient(json.dumps(payload))
    request = StructuredSourceRetrievalRequest(
        source_id=source.source_id, subject_paper_id=f"fixture-{k}", run_id="audit",
        novelty_point=POINT, research_task=TASK, search_plan=planner.plan(POINT, TASK))
    result = source.invoke(request)
    print("dispatch", source.source_id, k, limits, "records", len(result.source_records))
    assert limits == [8] * 6 and len(result.source_records) == min(8, k)


def inspect(workflow):
    p = workflow.services.search_planner
    r = workflow.services.task_researcher
    source, = r.tools.get("database_search").tools_by_source.values()
    p.model_client = PlannerClient(json.dumps(route_payload()))
    plan = p.plan(POINT, TASK)
    p.model_client = PlannerClient("broken")
    try:
        p.plan(POINT, TASK)
    except SearchPlannerExhaustedError as exc:
        assert exc.failure_category == "draft_validation"
    else:
        raise AssertionError("bad plan accepted")
    return dict(planner=p.strategy_mode, attempts=p.max_attempts, bad_calls=len(p.model_client.calls),
                alias=r.model_client.profile.alias, workflow_k=workflow.config.candidate_limit_per_task,
                adapter_k=source.candidate_limit, limits=source._search_limits(plan),
                window=(r.config.max_chars_per_read, r.tools.get("reader").reader.max_chars_per_read))


def run(root):
    def build(x):
        return build_workflow(x, output_root=root)

    for k, attempts in [(4, 1), (8, 3), (16, 5), (32, 5)]:
        config = load_application_config(environ={}, overrides={
            "search_planner": {"max_attempts": attempts},
            "researcher": {"tools": {"database_search": {"candidate_limit_per_task": k,
                                                         "per_query_limit": 16, "max_provider_requests": 9}}}
        })
        legacy = legacy_shape(config)
        typed = inspect(build(config))
        compat = inspect(build(legacy))
        print("paired", k, typed, "same selected fields", typed == compat)
        assert typed == compat and typed["bad_calls"] == 1 and typed["limits"] == (8, 6, min(k, 8))
        dispatch(build(config), k)

    # Use a synthetic process environment only. Never dispatch a request.
    override = {"researcher": {"model": {"alias": "local-qwen2.5-7b"}}}
    with patch.dict(os.environ, {"NOVELTY_RESEARCH_MODEL": "r1-qwen3-8b"}):
        config = load_application_config(environ=dict(os.environ), overrides=override)
        legacy = legacy_shape(config)
        a = inspect(build(config))["alias"]
        b = inspect(build(legacy))["alias"]
        print("explicit, typed, projected mapping", config.researcher.model.alias, a, b)
        assert a == "local-qwen2.5-7b" and b == "r1-qwen3-8b"
    for field in ("task_researcher", "researcher_runtime"):
        edited = legacy_shape(config)
        target = edited[field] if field == "task_researcher" else edited[field]["tools"]["reader"]
        target["max_chars_per_read"] = 12000
        actual = inspect(build(edited))["window"]
        print("mapping edit", field, actual)
        assert actual == ((12000, 16000) if field == "task_researcher" else (16000, 12000))
    legacy = legacy_shape(config)
    del legacy["search_planner_runtime"]["strategy_mode"]
    mode = build(legacy).services.search_planner.strategy_mode
    print("mapping without mode", mode)
    assert mode == "independent_routes"


if __name__ == "__main__":
    with patch.dict(os.environ, {}, clear=True), TemporaryDirectory() as directory:
        run(Path(directory))
