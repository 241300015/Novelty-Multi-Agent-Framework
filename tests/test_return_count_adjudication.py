"""Offline checks of physical-run adjudication against the pinned first-return inputs."""
import asyncio
from datetime import datetime
import json
from pathlib import Path

import pytest

from novelty_agent_framework.agents import DemoCoordinator, DemoSearchPlanner, DemoTaskResearcher, NoveltyEvidenceReviewer
from novelty_agent_framework.core.metadata_verification import compare_metadata
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.ports import MetadataQuery, SearchHit
from novelty_agent_framework.schemas import TaskResearchRequest, TaskResearchResult
from novelty_agent_framework.tools import ReferenceArtifactReaderTool, ResearcherToolRegistry, ReviewerReaderTool
from novelty_agent_framework.tools.database_search.structured_retrieval import StructuredRetrievalAdapter
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService
from novelty_agent_framework.workflows import NoveltyWorkflow, NoveltyWorkflowServices
from scripts.return_count.adjudicate import FrozenVersionMetadata, _check_scope, adjudicate

ROOT = Path(__file__).resolve().parents[1] / "docs/experiments/retrieval-return-count"


def inputs():
    pool = json.loads((ROOT / "freeze/pools.json").read_text())["dev-01"]["A"]
    materials = json.loads((ROOT / "materials/index.json").read_text())["works"]
    return pool, materials


def workflow_for(path):
    class NeverCall:
        async def acomplete(self, *_args, **_kwargs):
            raise AssertionError("Empty-card production branch must not call a model")
    store = ReferenceStore(path)
    reviewer = NoveltyEvidenceReviewer(NeverCall(), tool_registry=ResearcherToolRegistry(
        [ReviewerReaderTool(ReferenceArtifactReaderTool(store))]))
    return NoveltyWorkflow(NoveltyWorkflowServices(coordinator=DemoCoordinator(),
        search_planner=DemoSearchPlanner(), task_researcher=DemoTaskResearcher(store), reviewer=reviewer),
        output_root=path)


def test_frozen_metadata_has_independent_observations_and_cannot_escape_prefix():
    pool, all_materials = inputs()
    allowed, outside = pool["ranked"][:2]
    raw = {allowed: all_materials[allowed]}
    provider = MetadataRetrievalService([FrozenVersionMetadata(raw, pool)])
    hit = pool["works"][allowed]
    query = MetadataQuery(title=hit["title"], authors=tuple(hit["authors"]), year=hit["year"])
    result = provider.retrieve(query)
    assert compare_metadata(query, result)[0] == "passed"
    assert result.providers[0].records[0].raw_metadata["observations"][0]["body_sha256"]
    wrong = MetadataQuery(title=hit["title"], year=hit["year"] + 1, authors=tuple(hit["authors"]))
    assert compare_metadata(wrong, provider.retrieve(wrong))[0] == "failed"
    assert not provider.retrieve(MetadataQuery(title=pool["works"][outside]["title"])).cards
    unavailable = FrozenVersionMetadata({allowed: dict(raw[allowed], metadata_status="unavailable")}, pool)
    assert unavailable.retrieve(query).status == "error"


def test_store_refuses_foreign_work_before_review(tmp_path):
    pool, materials = inputs()
    workflow = workflow_for(tmp_path)
    allowed, outside = pool["ranked"][:2]
    work, record, _ = StructuredRetrievalAdapter().adapt_hit(
        SearchHit(document_id=outside, title=materials[outside]["title"], external_id=outside+"v1"),
        "arxiv", datetime.fromisoformat(pool["queries"][0]["started"]))
    workflow.reference_store.merge_manifest("frozen-test", works=[work], source_records=[record])
    with pytest.raises(ValueError, match="outside the frozen view"):
        _check_scope(workflow, "frozen-test", tmp_path, {allowed: materials[allowed]})


def test_zero_cards_exercise_three_production_nodes(tmp_path):
    pool, all_materials = inputs()
    request = TaskResearchRequest(subject_paper_id="frozen-test", run_id="check1",
        novelty_point=pool["novelty_point"], research_task=pool["research_task"], search_plan=pool["plan"])
    empty = TaskResearchResult(task_id=request.research_task.task_id, novelty_point_id=request.novelty_point.point_id,
                               status="completed", steps_used=1)
    output = asyncio.run(adjudicate(workflow_for(tmp_path), request, empty, tmp_path, pool["summary_input_date"],
        {pool["ranked"][0]: all_materials[pool["ranked"][0]]}, tmp_path / "raw", pool=pool))
    assert output["validator"]["metadata_mode"] == "external"
    assert output["metrics"]["reviewer_adopted_cards"] == 0
    assert output["metrics"]["reviewer_incomplete_reason"] == "material_unavailable"
    assert output["metrics"]["summary_input_date"] == pool["summary_input_date"]
    assert output["gate"]["validation_passed"]


def test_known_version_card_can_be_verified_and_reopened_in_real_workflow(tmp_path, monkeypatch):
    import socket
    from novelty_agent_framework.agents.evidence_validator import DefaultEvidenceValidator
    from novelty_agent_framework.schemas import NoveltyPointReviewRequest, ReferenceReadResult
    from novelty_agent_framework.tools.evidence_card_builder import EvidenceCardBuilder
    from scripts.return_count.downstream import assemble

    def forbidden(*args, **kwargs):
        raise AssertionError("offline verification cannot use the network")

    monkeypatch.setattr(socket, "getaddrinfo", forbidden)
    pool, materials = inputs()
    allowed = pool["ranked"][0]
    _cfg, workflow, request, frozen = assemble(pool, [allowed], materials, tmp_path / "store")
    researcher = workflow.services.task_researcher
    scope = request
    result = asyncio.run(researcher.tools.execute("database_search", {"source_id": "arxiv"}, scope=scope))
    assert result.succeeded
    rd = asyncio.run(researcher.tools.execute("reader", {
        "candidate": {"source_record_id": frozen.records[allowed].source_record_id, "part": "abstract"},
        "max_chars": 1600,
    }, scope=scope))
    assert rd.succeeded
    read = ReferenceReadResult.model_validate(rd.payload["read_result"])
    quote = read.text.split(". ")[0] + "."
    assert quote in read.text
    compiled = EvidenceCardBuilder(workflow.reference_store).build({"cards": [{
        "main_contribution": quote,
        "quotes": [{"quote": quote, "interpretation": "Archival quote binding test", "confidence": 0.9}],
        "relevance": 0.5, "confidence": 0.9,
    }]}, scope=scope, read_results=[read])
    assert len(compiled.evidence_cards) == 1, compiled.warnings
    service = MetadataRetrievalService([FrozenVersionMetadata(frozen.materials, pool)])
    verified = DefaultEvidenceValidator(metadata_retrieval=service).validate(compiled.evidence_cards,
        tasks=[scope.research_task], evidence=compiled.evidence, novelty_points=[scope.novelty_point],
        paper_id=scope.subject_paper_id, reference_store=workflow.reference_store)
    assert len(verified.accepted) == 1, verified.integrity
    request = NoveltyPointReviewRequest(subject_paper_id=scope.subject_paper_id, novelty_point=scope.novelty_point,
        tasks=[scope.research_task], cards=list(verified.accepted), evidence=compiled.evidence)
    tool = workflow.services.reviewer.tools.get("reader")
    assert {item["work_id"] for item in tool.material_catalog(request)} == {read.work_id}
    args = tool.args_schema.model_validate({"reads": [
        {"artifact_id": read.artifact_id, "max_chars": 200},
        {"artifact_id": "forbidden-outside-K", "max_chars": 200}]})
    observation = asyncio.run(tool.ainvoke(args, scope=request))
    assert len(observation.payload["read_results"]) == 1
    assert observation.payload["read_results"][0]["work_id"] == read.work_id
    assert observation.payload["read_errors"][0]["error_type"] == "PermissionError"