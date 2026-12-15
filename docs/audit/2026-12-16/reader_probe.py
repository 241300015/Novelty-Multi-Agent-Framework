"""Run with PYTHONPATH=backend/src:. python -B docs/audit/2026-12-16/reader_probe.py.

Only synthetic inputs and temp stores. No transport. The menu model and database
stand in for external decisions/results. All Reader I/O and budgeting are real.
"""
import asyncio
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from backend.env import ModelResponse, ModelToolCall
from novelty_agent_framework.config.schemas import ReaderConfig
from novelty_agent_framework.core.tool_call_harness import ToolCallHarness, ToolCallHarnessConfig
from novelty_agent_framework.persistence import ReferenceStore, SubjectReferenceStore
from novelty_agent_framework.schemas import (
    AccessStatus, DatabaseSearchArguments, NoveltyPointReviewRequest, ResearchFinishDraft, ResearcherToolObservation,
)
from novelty_agent_framework.schemas.search_routes import FB4RouteDraftSet
from novelty_agent_framework.tools import EvidenceCardBuilder, ReaderTool, ReferenceArtifactReaderTool, ResearcherToolRegistry
from novelty_agent_framework.tools.reader import ReviewerReaderTool
from novelty_agent_framework.tools.reference_reader import ReviewerArtifactReader
from novelty_agent_framework.workflows.research_task import (
    TaskResearcherConfig, TaskResearcherWorkflow, _trusted_reads,
)

# Reuse only deterministic fixture constructors from the namespace tests.
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tests"))
from test_reader_namespace_chain import PAPER_ID, _draft, _put, _scope


def scope():
    request = _scope()
    routes = FB4RouteDraftSet(routes=[
        dict(level=level, purpose="Test", verify_on_read="Check", concepts=[[term]])
        for level, term in zip(("direct_precedent", "similar_mechanism", "similar_effect"),
                               ("graphs", "embeddings", "scaling"))
    ])
    return request.model_copy(update={"search_plan": routes.bind(request.research_task)})


class Search:
    name = "database_search"
    description = "Synthetic discovery pages"
    args_schema = DatabaseSearchArguments
    tools_by_source = {"arxiv": object()}

    def __init__(self, store):
        self.store = store

    async def ainvoke(self, arguments, *, scope):
        assert scope.search_plan.retrieval_policy == "fb4" and arguments.discovery_only
        records = self.store.load_manifest(PAPER_ID).source_records
        return ResearcherToolObservation(tool_name=self.name, succeeded=True, payload={
            "research_bundle": {"source_records": [r.model_dump(mode="json") for r in records]}
        })


class Select:
    async def acomplete(self, messages, *, options):
        labels = json.loads(messages[-1].content.split("valid):\n", 1)[1].split("\n", 1)[0])
        key = next(k for intent in ("Run search", "Read abstract", "Read the remainder", "Keep as")
                   for k, v in labels.items() if intent in v)
        return ModelResponse(content=json.dumps({"option_id": key}))


async def window(root, texts, width, total):
    store = ReferenceStore(root)
    _put(store, work_id="w0", artifact_id="artifact0", title="Study 0", text=texts[0])
    first = store.load_manifest(PAPER_ID)
    for i, text in enumerate(texts[1:], 1):
        identity = {"work_id": f"w{i}", "title": f"Study {i}"}
        store.merge_manifest(PAPER_ID, works=[first.works[0].model_copy(update=identity)],
            source_records=[first.source_records[0].model_copy(update={
                **identity, "source_record_id": f"src_w{i}", "abstract": text,
                "access_status": AccessStatus.METADATA_ONLY,
            })])
    cfg = ReaderConfig(default_chars_per_read=8000, max_chars_per_read=width, max_total_read_chars=total)
    reader = ReaderTool(ReferenceArtifactReaderTool(store, max_chars_per_read=cfg.max_chars_per_read),
                        default_chars_per_read=cfg.default_chars_per_read)
    research = TaskResearcherWorkflow(
        Select(), ResearcherToolRegistry([Search(store), reader]), EvidenceCardBuilder(store),
        config=TaskResearcherConfig(guided_reading=True, text_choices=True,
                                    max_chars_per_read=cfg.max_chars_per_read,
                                    max_total_read_chars=cfg.max_total_read_chars))
    result = await research.harness.run(system_prompt="audit", initial_user_message="read", scope=scope())
    reads, warnings = _trusted_reads(result.trace)
    assert not warnings and all(r.text for r in reads)
    rejected = []
    for event in result.trace:
        if event.kind == "tool_result" and event.message and "read_budget_exceeded" in event.message.content:
            payload = json.loads(event.message.content.split("\n", 1)[1])
            rejected.append((payload["requested_chars"], payload["remaining_chars"]))
    assert bool(rejected) == bool(result.stop_reason)
    exact = all("".join(r.text for r in reads if r.work_id == f"w{i}") == t for i, t in enumerate(texts))
    assert exact == (not rejected), (rejected, result.stop_reason)
    assert len(reads) + 1 == result.tool_calls_used  # one discovery, then completed reads
    assert not reads[-1].has_more or rejected
    print("window", width, "total", total, "tool calls", result.tool_calls_used,
          "chars", [len(r.text) for r in reads], "denials", rejected)
    return rejected


class Repeat:
    def __init__(self, store, insert):
        self.store, self.insert = store, insert
        self.turn = 0

    async def acomplete(self, messages, *, options):
        self.turn += 1
        if self.turn == 2 and self.insert:
            _put(self.store, work_id="wr", artifact_id="shared", title="Research", text="RESEARCH QUOTE")
        if self.turn == 3:
            return ModelResponse(content="done")
        call = ModelToolCall(id=f"r{self.turn}", name="reader", arguments={"artifact_id": "shared"})
        return ModelResponse(content=None, tool_calls=(call,))


async def repeat(root, insert, reuse):
    store = ReferenceStore(root)
    _put(SubjectReferenceStore(root), work_id="ws", artifact_id="shared", title="Subject", text="SUBJECT QUOTE")
    request = scope()
    registry = ResearcherToolRegistry([ReaderTool(ReferenceArtifactReaderTool(store))])
    result = await ToolCallHarness(Repeat(store, insert), registry,
        config=ToolCallHarnessConfig(reuse_reader_results=reuse)).run(
            system_prompt="audit", initial_user_message="read", scope=request)
    observations = [json.loads(e.message.content)["read_result"] for e in result.trace if e.kind == "tool_result"]
    tags = [r["namespace"] for r in observations]
    assert tags == ["subject_reference", "research_reference" if insert and not reuse else "subject_reference"]
    reads, warnings = _trusted_reads(result.trace)
    assert not warnings and len(reads) == result.tool_calls_used == (1 if reuse else 2)
    print("insert", insert, "reuse", reuse, "namespaces", tags, "trusted reads", len(reads))
    if not insert or reuse:
        return
    built = EvidenceCardBuilder(store).build(
        ResearchFinishDraft(cards=[_draft(r.text).cards[0] for r in reads]), scope=request, read_results=reads)
    assert len(built.evidence_cards) == len(built.evidence) == 2
    reviewer = ReviewerReaderTool(ReviewerArtifactReader(store))
    for n in (1, 2):
        cards = built.evidence_cards[:n]
        ids = {eid for card in cards for eid in card.evidence_ids}
        review = NoveltyPointReviewRequest(subject_paper_id=PAPER_ID, novelty_point=request.novelty_point,
            tasks=[request.research_task], cards=cards, evidence=[
                item for item in built.evidence if item.evidence_id in ids])
        catalog = reviewer.material_catalog(review)
        observed = await ResearcherToolRegistry([reviewer]).execute("reader", {"artifact_id": "shared"}, scope=review)
        assert len(catalog) == n and observed.succeeded == (n == 1)
        if n == 1:
            assert observed.payload["read_result"]["namespace"] == "subject_reference"
        else:
            assert "outside reviewer scope" in observed.error
        print("reviewer catalog", len(catalog), "success", observed.succeeded)


async def main():
    for width, texts, total, expected in [
        (16000, ("A" * 1798, "B" * 900), 16000, [(16000, 14202)]),
        (14203, ("A" * 1798, "B" * 900), 16000, [(14203, 14202)]),
        (14202, ("A" * 1798, "B" * 900), 16000, []),
        (16000, ("A" * 1798, "B" * 900), 192000, []),
        (16000, ("A" * 6000,), 16000, []),
        (16000, ("文" * 6000,), 16000, [(16000, 10667)]),
        (8000, ("文" * 6000,), 16000, []),
    ]:
        with TemporaryDirectory() as tmp:
            denials = await window(Path(tmp), texts, width, total)
            assert denials == expected
    for insert in (False, True):
        for reuse in (False, True):
            with TemporaryDirectory() as tmp:
                await repeat(Path(tmp), insert, reuse)


if __name__ == "__main__":
    asyncio.run(main())
