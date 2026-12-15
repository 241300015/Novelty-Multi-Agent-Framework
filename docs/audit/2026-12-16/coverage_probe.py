"""Exercise Builder -> local Validator -> sufficiency with one Work in two tasks."""
import asyncio
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from novelty_agent_framework.agents import DefaultEvidenceValidator
from novelty_agent_framework.agents.coordinator import NoveltyCoordinatorAgent
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import (
    NoveltyPointReview, PaperInput, TaskResearchRequest, TaskResearchResult,
    ResearchFinishDraft, SupplementRequest,
)
from novelty_agent_framework.schemas.references import SearchExecution
from novelty_agent_framework.tools import EvidenceCardBuilder, ReaderTool, ReferenceArtifactReaderTool

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tests"))
from test_reader_namespace_chain import NOW, PAPER_ID, _draft, _put, _scope, minimal_search_plan
from test_workflow import build_workflow


async def trial(root, second, gap):
    store = ReferenceStore(root)
    point = _scope().novelty_point
    paper = PaperInput(paper_id=PAPER_ID, title="fixture", full_text="fixture")
    brief = NoveltyCoordinatorAgent(research_languages=("en", "zh")).plan(
        paper, points=[point], attempt=1)
    saved = []
    for letter in "ABC":
        _put(store, work_id="work_" + letter, artifact_id="artifact_" + letter,
             title="Paper " + letter, text="Grounded text " + letter)
        saved.append(store.load_manifest(PAPER_ID))
        saved[-1].source_records[0].landing_url = "https://example.test/paper/" + letter
    store.persist_manifest(PAPER_ID, saved[0].model_copy(update={
        key: [item for manifest in saved for item in getattr(manifest, key)]
        for key in ("artifacts", "works", "source_records")}))
    reader = ReaderTool(ReferenceArtifactReaderTool(store))
    builder = EvidenceCardBuilder(store)
    rows = []
    for task, letters in zip(brief.research_tasks, ("AB", second)):
        scope = TaskResearchRequest(subject_paper_id=PAPER_ID, run_id="probe", novelty_point=point,
                                    research_task=task, search_plan=minimal_search_plan(task.task_id, point.point_id))
        reads = []
        for letter in sorted(set(letters or "A")):
            obs = await reader.ainvoke(reader.args_schema(artifact_id="artifact_" + letter), scope=scope)
            reads.append(obs.payload["read_result"])
        draft = (ResearchFinishDraft(cards=[_draft("Grounded text " + x).cards[0] for x in letters])
                 if letters else ResearchFinishDraft(cards=[], no_evidence_reason="No additional evidence"))
        built = builder.build(draft, scope=scope, read_results=reads)
        if task.task_id == "T-1":
            repeat = builder.build(ResearchFinishDraft(cards=[draft.cards[0], draft.cards[0]]),
                                   scope=scope, read_results=reads)
            assert len(repeat.evidence_cards) == 1 and repeat.rejections
        event = SearchExecution(execution_id=task.task_id, run_id="probe", tool_name="database_search",
                                source_id="fixture", query="fixture", status="succeeded", started_at=NOW,
                                results=[{"source_record_id": "src_work_" + x, "rank": i}
                                         for i, x in enumerate(letters or "A", 1)])
        rows.append(TaskResearchResult(task_id=task.task_id, novelty_point_id=point.point_id,
                                       status="completed", steps_used=1, evidence=built.evidence,
                                       evidence_cards=built.evidence_cards, search_executions=[event]))
    cards = [c for r in rows for c in r.evidence_cards]
    evidence = [e for r in rows for e in r.evidence]
    valid = DefaultEvidenceValidator().validate(
        cards, tasks=brief.research_tasks, evidence=evidence,
        novelty_points=[point], paper_id=PAPER_ID, reference_store=store)
    assert len(valid.accepted) == len(cards) == 2 + len(second), valid.rejected
    review = NoveltyPointReview(novelty_point_id=point.point_id, status="insufficient_evidence",
                                incomplete_reason="semantic_evidence",
                                supplement_request=SupplementRequest(reason="Mechanism unclear", coverage_gap_kind=gap))
    workflow, _ = build_workflow(output_root=root, max_rounds=2)
    state = dict(run_id="probe", paper=paper, brief=brief, research_tasks=brief.research_tasks,
                 task_research_results=rows, evidence_cards=list(valid.accepted), rounds=1,
                 novelty_reviews=[review])
    checked = await workflow._check_final_evidence_sufficiency(state)
    decision, = checked["recovery_decisions"]
    print("AB", second or "-", gap, "cards", len(valid.accepted), "works",
          len({e.work_id for e in evidence}), decision.action.value, decision.reason_code)
    assert (decision.reason_code == "semantic_supplement_coverage_sufficient") == bool(second and not gap)


if __name__ == "__main__":
    for second, gap in [("", None), ("A", None), ("C", None), ("A", "cross_language")]:
        with TemporaryDirectory() as td:
            asyncio.run(trial(Path(td), second, gap))
