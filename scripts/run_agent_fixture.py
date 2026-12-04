"""Run one explicitly selected Chat model on public synthetic material only.

The model can incur charges. The catalog is offline and reports absent queries
as fixture failures. Every invocation needs a new output directory.
"""

from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
import sys

import httpx

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]

from novelty_agent_framework.config import factory, load_application_config
from novelty_agent_framework.config.experiment import prepare_startup
from novelty_agent_framework.core.integrity_gates import validate_synthesis_input
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager
from novelty_agent_framework.core.target_paper_identity import identity_from_paper
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import NoveltyPoint, PaperInput, ResearchTask, TaskResearchRequest
from novelty_agent_framework.schemas.search_routes import RouteDraftSet
from novelty_agent_framework.tools.database_search import RetrievalSource, RetrievalSourceRegistry
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.database_search.providers.arxiv_materials import ArxivMaterialProvider
from novelty_agent_framework.tools.database_search.providers.arxiv_web import ArxivWebSession


FIXTURE = ROOT / "tests/fixtures/agent_legacy"


class Catalog:
    source_id = "arxiv"

    def __init__(self, material):
        self.material = material

    def article(self, request):
        if request.url.host != "arxiv.org" or request.url.path != f'/html/{self.material["id"]}v1':
            raise ValueError("fixture_missing_article")
        text = f'<article class="ltx_document"><p>{self.material["abstract"]}</p></article>'
        return httpx.Response(200, text=text, headers={"content-type": "text/html; charset=utf-8"})

    def search(self, query, *, limit):
        row = self.material
        if query not in {f'all:"{row["term"]} {suffix}"' for suffix in ("mechanism", "method", "effect")}:
            raise ValueError("fixture_missing_query")
        return [SearchHit(document_id=row["id"], external_id=row["id"] + "v1", source_id=self.source_id,
                          title=row["title"], abstract=row["abstract"], year=2024,
                          url=f'https://example.test/{row["id"]}', authors=("Synthetic Author",))][:limit]


def sample():
    case = json.loads((FIXTURE / "input.json").read_text(encoding="utf-8"))
    replies = json.loads((FIXTURE / "replay.json").read_text(encoding="utf-8"))["calls"]
    paper = PaperInput.model_validate(case["paper"])
    material = case["materials"][0]
    task = ResearchTask(task_id="T-1", novelty_point_id="NP-1", task_type="initial", language="en",
                        description="Check the proposed mechanism against the supplied synthetic catalog.")
    return material, TaskResearchRequest(
        subject_paper_id=paper.paper_id, run_id="synthetic", research_task=task,
        novelty_point=NoveltyPoint(point_id="NP-1", claim=material["feature"],
                                  technical_features=[material["feature"]]),
        search_plan=RouteDraftSet.model_validate(replies[4]["reply"]).bind(task),
        target_identity=identity_from_paper(paper),
    )


async def run(profile, output, mode, calls, *, agent_profile=None):
    if calls < 1:
        raise ValueError("calls must be positive")
    material, request = sample()
    catalog = Catalog(material)
    with httpx.Client(transport=httpx.MockTransport(catalog.article)) as client:
        session = ArxivWebSession(client=client, min_interval=0, max_retries=0)
        return await _run(profile, output, mode, calls, request, catalog, session, agent_profile)


async def _run(profile, output, mode, calls, request, catalog, session, agent_profile):
    output = output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    config = load_application_config(profile_path=profile, agent_profile_path=agent_profile, environ={}, overrides={
        "project": {"workflow": {"metadata_verification_enabled": False}, "runtime_debug": {
            "enabled": True, "trajectory": "approved", "max_model_calls": calls,
            "output_root": str(output), "archive_root": str(output / "archive"),
        }},
        "researcher": {"execution_mode": mode, "harness": {"max_turns": calls},
                       "tools": {"web_search": {"enabled": False}, "browser": {"enabled": False},
                                 "database_search": {"active_source": "arxiv", "providers": {
                                     "springer": {"enabled": False}, "sciencedirect": {"enabled": False},
                                     "ieee_xplore": {"enabled": False}, "arxiv": {"enabled": True},
                                 }}}},
    })
    providers = config.researcher.tools.database_search.providers
    if any(k != "arxiv" and v.get("enabled") and not v.get("testing_only") for k, v in providers.items()):
        raise ValueError("fixture permits only the synthetic arXiv adapter")
    frozen = prepare_startup(config, entrypoint="single_task", output_root=output,
                             input_contents={"input.json": (FIXTURE / "input.json").read_bytes(),
                                             "request.json": request.model_dump_json().encode()},
                             active_roles=("researcher",), require_reviewer=False)
    registry = RetrievalSourceRegistry()
    registry.register("arxiv", lambda _: RetrievalSource(
        source_id="arxiv", query_adapter=ArxivQueryAdapter(), search_tool=catalog,
        material_provider_factory=lambda store: ArxivMaterialProvider(store, session=session)))
    graph = factory.build_workflow(config, output_root=output, source_registry=registry)
    role = graph.services.task_researcher
    # Keep only the selected deployment, including when a local alias normally
    # has interactive fallback profiles. The fixture never switches accounts.
    from backend.env import OpenAICompatibleChatClient
    role.model_client = OpenAICompatibleChatClient(role.model_client.profile)
    if mode == "legacy":
        role.harness.model_client = role.model_client
    with RuntimeArtifactManager(request.subject_paper_id, run_id=request.run_id,
                                config=graph.config.runtime_debug, runtime_config=frozen,
                                enabled_tools=frozen["execution_audit"]["researcher_registry"]["tools"]) as runtime:
        stage = runtime.start_stage("run_research_task", request)
        try:
            result = await role.ainvoke(request)
        except BaseException as exc:
            runtime.fail_stage(stage, exc)
            runtime.finish_run("FAILED", error=exc)
            raise
        runtime.finish_stage(stage, result)
        stage = runtime.start_stage("validate_synthesis_input", {"cards": result.evidence_cards})
        try:
            gate = validate_synthesis_input(
                result.evidence_cards, evidence=result.evidence, tasks=[request.research_task],
                novelty_points=[request.novelty_point], paper_id=request.subject_paper_id,
                reference_store=ReferenceStore(output),
            )
            audit = gate.audit()
        except BaseException as exc:
            runtime.fail_stage(stage, exc)
            runtime.finish_run("FAILED", error=exc)
            raise
        runtime.finish_stage(stage, {"synthesis_integrity": audit})
        pending = runtime.publication_pending()
        passed = (result.status.value == "completed" and bool(result.evidence_cards)
                  and not gate.rejected and not pending)
        runtime.record_outcome({"status": result.status.value, "synthesis_integrity": audit})
        runtime.finish_run("SUCCESS" if passed else "INTERRUPTED")
    (output / "gate.json").write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (output / "result.json").write_text(result.model_dump_json(indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"model": role.model_client.profile.model, "mode": mode, "status": result.status.value,
                      "steps": result.steps_used, "searches": len(result.search_executions),
                      "reads": len(result.read_results), "cards": len(result.evidence_cards),
                      "gate_rejected": len(gate.rejected),
                      "unresolved": len(pending), "fixture_passed": passed,
                      "failures": [f.code.value for f in result.execution_failures]}))
    return int(not passed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, required=True)
    parser.add_argument("--agent-profile", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mode", choices=("legacy", "standard"), default="standard")
    parser.add_argument("--calls", type=int, default=8)
    args = parser.parse_args()
    return asyncio.run(run(args.profile, args.output, args.mode, args.calls, agent_profile=args.agent_profile))


if __name__ == "__main__":
    raise SystemExit(main())
