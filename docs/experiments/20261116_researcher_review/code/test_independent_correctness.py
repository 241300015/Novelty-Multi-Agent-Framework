"""Offline reproductions against the Researcher worktree; no production edits."""
import asyncio
import sys
from pathlib import Path

TARGET = Path('/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher')
sys.path.insert(0, str(TARGET / 'tests'))

from test_research_card_harness import Model, ReadingTool, ReadingDatabase, PROMPTS
from test_research_reading_policy import MenuModel
from test_evidence_card_builder import prepare_store, scope, read, TEXT_B
from novelty_agent_framework.schemas import ResearcherToolObservation
from novelty_agent_framework.schemas.failures import FailureCode
from novelty_agent_framework.tools import EvidenceCardBuilder, ResearcherToolRegistry
from novelty_agent_framework.workflows.research_task import TaskResearcherWorkflow, TaskResearcherConfig
from novelty_agent_framework.core.research_card_harness import ResearchCardHarness
import novelty_agent_framework.core.research_card_harness as card_module
import pytest


def test_failed_reader_is_reported_completed(tmp_path):
    class FailedReader(ReadingTool):
        async def ainvoke(self, arguments, *, scope):
            return ResearcherToolObservation(tool_name='reader', succeeded=False,
                error='offline missing material', payload={'error_type':'FileNotFoundError'})
    class Client:
        async def acomplete(self, messages, *, options):
            assert not (options.response_format and options.response_format.get('json_schema', {}).get('name') == 'research_card_selection')
            return await MenuModel().acomplete(messages, options=options)
    workflow = TaskResearcherWorkflow(Client(), ResearcherToolRegistry([ReadingDatabase(), FailedReader()]),
        EvidenceCardBuilder(prepare_store(tmp_path)), config=TaskResearcherConfig(
            guided_reading=True, text_choices=True, max_steps=20, max_tool_calls=10))
    result = asyncio.run(workflow.ainvoke(scope()))
    assert not result.evidence_cards and not result.read_results
    assert len(result.execution_failures) == 2
    assert all(f.code == FailureCode.MATERIAL_UNAVAILABLE for f in result.execution_failures)
    assert result.status.value == 'completed'  # Bug: all requested reads failed.


def test_cancellation_loses_already_compiled_card(tmp_path, monkeypatch):
    class Runtime:
        def __init__(self):
            self.finished = []
        def start_stage(self, *args):
            return object()
        def finish_stage(self, stage, output):
            self.finished.append(output)
        def fail_stage(self, *args):
            pass
    class CountingBuilder(EvidenceCardBuilder):
        def build(self, *args, **kwargs):
            result = super().build(*args, **kwargs)
            self.completed = result
            return result
    def response(model, materials, messages):
        if len(model.calls) == 2:
            raise asyncio.CancelledError()
        from test_research_card_harness import selection
        return selection(next(iter(materials['quotation_options'])))
    runtime = Runtime()
    monkeypatch.setattr(card_module, 'current_runtime_artifacts', lambda: runtime)
    builder = CountingBuilder(prepare_store(tmp_path))
    harness = ResearchCardHarness(Model(response), builder, system_prompt=PROMPTS.render('research/card_selection').system)
    with pytest.raises(asyncio.CancelledError):
        asyncio.run(harness.run(scope(), [read(), read('wrk_b','art_b',TEXT_B,sha256='b'*64)]))
    assert len(builder.completed.evidence_cards) == 1
    assert len(runtime.finished) == 1
    assert runtime.finished[0]['status'] == 'completed'
    assert 'evidence_cards' not in runtime.finished[0] and 'evidence' not in runtime.finished[0]
    assert not list(tmp_path.rglob('*checkpoint*'))


def test_completed_no_evidence_source_is_mislabeled_interrupted(tmp_path):
    def respond(model, materials, messages):
        if materials['candidate']['title'] == 'Trusted Work A':
            raise RuntimeError('offline per-source model error')
        return {'card': None, 'no_evidence_reason': '当前文献与查新点无直接关联。'}
    generator, selector = Model(respond), MenuModel()
    class Client:
        async def acomplete(self, messages, *, options):
            if options.response_format and options.response_format.get('json_schema', {}).get('name') == 'research_card_selection':
                return await generator.acomplete(messages, options=options)
            return await selector.acomplete(messages, options=options)
    workflow = TaskResearcherWorkflow(Client(), ResearcherToolRegistry([ReadingDatabase(), ReadingTool()]),
        EvidenceCardBuilder(prepare_store(tmp_path)), config=TaskResearcherConfig(
            guided_reading=True, text_choices=True, max_steps=20, max_tool_calls=10))
    result = asyncio.run(workflow.ainvoke(scope()))
    assert result.status.value == 'partial' and len(result.execution_failures) == 1
    assert [row['status'] for row in result.card_generation_audit] == ['failed', 'no_evidence']
    candidates = {row.work_id: row for row in result.candidate_audit}
    assert candidates['wrk_b'].status == 'read_task_interrupted'  # Bug: B completed a valid no-evidence result.
    assert 'no valid card was returned' in candidates['wrk_b'].reason
