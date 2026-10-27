"""Original-span selection and per-source Card generation, without external models."""
import asyncio
import hashlib
import json
from pathlib import Path

import pytest
from backend.env import ModelResponse, ModelCallBudgetExceeded, PromptLibrary
from novelty_agent_framework.core.research_card_harness import ResearchCardHarness, original_spans
from novelty_agent_framework.schemas import ResearcherToolObservation, ResearchFinishDraft, SourceKind
from novelty_agent_framework.schemas.failures import FailureCode as C
from novelty_agent_framework.tools import EvidenceCardBuilder, ResearcherToolRegistry
from novelty_agent_framework.tools.evidence_card_builder import BoundQuote
from novelty_agent_framework.workflows.research_task import TaskResearcherWorkflow, TaskResearcherConfig
from test_evidence_card_builder import prepare_store, scope, read, TEXT_A, TEXT_B, card, quote
from test_research_reading_policy import Database, MenuModel, Reader


PROMPTS = PromptLibrary(Path('backend/src/novelty_agent_framework/prompts'))


def selection(option):
    return {'card':{'main_contribution':'当前文献提出了一个方法。', 'overlaps':['共享一项机制。'],
        'differences':['当前材料没有说明分布式训练。'],
        'quote_selections':[{'option_id':option, 'interpretation':'原文描述当前文献的方法。', 'confidence':0.8}],
        'relevance':0.8, 'confidence':0.8}, 'no_evidence_reason':None}


class Model:
    def __init__(self, respond=None):
        self.calls = []
        self.respond = respond

    async def acomplete(self, messages, *, options):
        self.calls.append((messages[:], options))
        materials = json.loads(messages[1].content)
        choices = materials['quotation_options']
        assert options.tools == () and options.tool_choice == 'none'
        schema = options.response_format['json_schema']['schema']
        assert schema['$defs']['ResearchQuoteSelection']['properties']['option_id']['enum'] == list(choices)
        assert 'read_id' not in messages[1].content and 'artifact_id' not in messages[1].content
        assert 'char_start' not in messages[1].content and 'work_id' not in messages[1].content
        payload = self.respond(self, materials, messages) if self.respond else selection(next(iter(choices)))
        if isinstance(payload, ModelResponse):
            return payload
        return ModelResponse(content=json.dumps(payload, ensure_ascii=False))


def run(tmp_path, model, reads=None, *, store=None, request=None):
    builder = EvidenceCardBuilder(store or prepare_store(tmp_path))
    harness = ResearchCardHarness(model, builder, system_prompt=PROMPTS.render('research/card_selection').system)
    return asyncio.run(harness.run(request or scope(), reads if reads is not None else [read()]))


def test_two_works_are_isolated_and_quotes_are_program_bound(tmp_path):
    model = Model()
    result = run(tmp_path, model, [read(), read('wrk_b','art_b',TEXT_B,sha256='b'*64)])
    assert not result.failures and len(result.built.evidence_cards) == 2 and result.steps == 2
    assert [e.work_id for e in result.built.evidence] == ['wrk_a','wrk_b']
    assert [e.quote for e in result.built.evidence] == [TEXT_A,TEXT_B]
    first, second = [json.loads(messages[1].content) for messages,_ in model.calls]
    assert TEXT_B not in json.dumps(first) and TEXT_A not in json.dumps(second)
    assert first['candidate']['title'] == 'Trusted Work A'
    assert second['candidate']['title'] == 'Trusted Work B'
    assert set(first['quotation_options']).isdisjoint(second['quotation_options'])
    assert all(len(messages) == 2 for messages,_ in model.calls)
    assert all(e.locator.char_start == 0 and e.locator.char_end == len(e.quote) for e in result.built.evidence)
    assert all(a['status'] == 'completed' and len(a['selected_options']) == 1 for a in result.audit)


def test_identical_text_in_two_works_does_not_make_source_ambiguous(tmp_path):
    result = run(tmp_path, Model(), [read(text='Shared statement.'),
        read('wrk_b','art_b','Shared statement.',sha256='b'*64)])
    assert not result.failures
    assert {e.work_id for e in result.built.evidence} == {'wrk_a','wrk_b'}
    assert len({e.evidence_id for e in result.built.evidence}) == 2


def test_selected_repeated_text_keeps_exact_later_location(tmp_path):
    text = 'Same sentence.\n\nSame sentence.'
    def last(model, materials, messages):
        return selection(list(materials['quotation_options'])[-1])
    result = run(tmp_path, Model(last), [read(text=text)])
    evidence = result.built.evidence[0]
    assert evidence.quote == 'Same sentence.'
    assert evidence.locator.char_start == text.rfind('Same sentence.')
    assert evidence.provenance['read_char_start'] == 0
    assert evidence.provenance['read_char_end'] == len(text)
    assert evidence.provenance['read_id'] == 'read_wrk_a'


def test_typography_and_internal_whitespace_are_not_regenerated(tmp_path):
    text = '  The “method” preserves $x_{i}$\n and   whitespace.  '
    result = run(tmp_path, Model(), [read(text=text)])
    e = result.built.evidence[0]
    assert e.quote == text[2:-2]
    assert (e.locator.char_start, e.locator.char_end) == (2,len(text)-2)


@pytest.mark.parametrize('injection', ['quote', 'work_id', 'char_start', 'read_id'])
def test_model_cannot_write_quote_or_provenance_even_during_repair(tmp_path, injection):
    def malicious(model, materials, messages):
        payload = selection(next(iter(materials['quotation_options'])))
        if len(model.calls) == 1:
            payload['card']['quote_selections'][0][injection] = 'forged target claim'
        return payload
    model = Model(malicious)
    result = run(tmp_path, model)
    assert result.steps == 2 and not result.failures
    assert result.built.evidence[0].quote == TEXT_A
    assert model.calls[0][1].response_format == model.calls[1][1].response_format
    assert result.audit[0]['attempts'][0]['status'] == 'rejected'


def test_foreign_option_rejected_without_losing_previous_source(tmp_path):
    first = None
    def foreign(model, materials, messages):
        nonlocal first
        if first is None:
            first = next(iter(materials['quotation_options']))
        return selection(first)
    result = run(tmp_path, Model(foreign), [read(), read('wrk_b','art_b',TEXT_B,sha256='b'*64)])
    assert result.steps == 3
    assert [e.work_id for e in result.built.evidence] == ['wrk_a']
    assert result.audit[1]['status'] == 'failed'
    assert result.failures[0].code == C.HARNESS_OPTION_UNKNOWN


def test_source_failure_does_not_pollute_next_request(tmp_path):
    def respond(model, materials, messages):
        if materials['candidate']['title'] == 'Trusted Work A':
            return {'cards':[{'quote':'TARGET CLAIM'}]}
        assert len(messages) == 2 and 'TARGET CLAIM' not in json.dumps([m.content for m in messages])
        return selection(next(iter(materials['quotation_options'])))
    result = run(tmp_path, Model(respond), [read(), read('wrk_b','art_b',TEXT_B,sha256='b'*64)])
    assert result.steps == 3
    assert [c.document_title for c in result.built.evidence_cards] == ['Trusted Work B']
    assert result.failures and result.audit[0]['status'] == 'failed'


def test_options_cannot_be_reused_in_another_invocation(tmp_path):
    old = []
    def capture(model, materials, messages):
        old.extend(materials['quotation_options'])
        return selection(old[0])
    first = run(tmp_path, Model(capture))
    second = run(tmp_path, Model(lambda *args: selection(old[0])))
    assert not first.failures and not second.built.evidence_cards
    assert second.failures[0].code == C.HARNESS_OPTION_UNKNOWN


@pytest.mark.parametrize('excluded', ['generated', 'web', 'metadata'])
def test_summaries_web_and_metadata_never_become_quotation_options(tmp_path, excluded):
    store = prepare_store(tmp_path)
    manifest = store.load_manifest('paper-1')
    if excluded == 'generated':
        manifest.artifacts[0].provenance['content_origin'] = 'llm_summary'
    elif excluded == 'web':
        manifest.source_records[0].source_kind = SourceKind.WEB_SUPPLEMENT
    else:
        from novelty_agent_framework.schemas import ArtifactRole
        manifest.artifacts[0].role = ArtifactRole.METADATA
    store.persist_manifest('paper-1',manifest)
    model = Model()
    result = run(tmp_path, model, [read(role=manifest.artifacts[0].role)], store=store)
    assert not model.calls and not result.built.evidence_cards
    assert result.audit[0]['status'] == 'excluded' and not result.audit[0]['options']


def test_target_claim_never_becomes_an_option_without_reads(tmp_path):
    model = Model()
    result = run(tmp_path, model, [])
    assert not model.calls and not result.built.evidence and not result.failures
    assert 'No successful original-text reads' in result.built.warnings[0]


def test_model_can_decline_current_source(tmp_path):
    model = Model(lambda *args: {'card':None,'no_evidence_reason':'当前文献与查新点无直接关联。'})
    result = run(tmp_path, model)
    assert not result.failures and not result.built.evidence_cards
    assert result.audit[0]['status'] == 'no_evidence'


def test_explicit_truncation_is_not_a_quote_repair_loop(tmp_path):
    result = run(tmp_path, Model(lambda *args: ModelResponse(content='{"card":',
        raw={'choices':[{'finish_reason':'length'}]})))
    assert result.steps == 1 and result.failures[0].code == C.MODEL_OUTPUT_TRUNCATED


def test_budget_exhaustion_marks_other_works_not_run(tmp_path):
    def exhausted(*args):
        raise ModelCallBudgetExceeded('offline exhausted')
    model = Model(exhausted)
    result = run(tmp_path, model, [read(), read('wrk_b','art_b',TEXT_B,sha256='b'*64)])
    assert len(model.calls) == 1 and result.steps == 1
    assert [a['status'] for a in result.audit] == ['failed','not_run']
    assert all(f.code == C.MODEL_CALL_BUDGET for f in result.failures)


def test_cancellation_propagates(tmp_path):
    def cancelled(*args):
        raise asyncio.CancelledError()
    with pytest.raises(asyncio.CancelledError):
        run(tmp_path, Model(cancelled))


def test_original_span_partition_is_exact_bounded_and_does_not_drop_nonspace_text():
    text = ' Leading \n internal   text.\n\n' + 'word ' * 400 + '\n\n末段。\n'
    spans = list(original_spans(text, max_chars=80))
    assert all(0 < end-start <= 80 for start,end in spans)
    assert ''.join(c for start,end in spans for c in text[start:end] if not c.isspace()) == ''.join(c for c in text if not c.isspace())


def test_duplicate_observations_do_not_duplicate_options(tmp_path):
    model = Model()
    result = run(tmp_path, model, [read(),read(),read(read_id='another-read')])
    assert len(result.audit[0]['options']) == 1 and result.steps == 1


def test_builder_rejects_tampering_with_bound_quote(tmp_path):
    builder = EvidenceCardBuilder(prepare_store(tmp_path))
    r = read()
    with pytest.raises(ValueError, match='differs'):
        builder.build(ResearchFinishDraft(cards=[card(quote('Alpha unique quote.'))]), scope=scope(),
            read_results=[r], selected_quotes=[BoundQuote(r,1,19)])


class ReadingDatabase(Database):
    async def ainvoke(self, arguments, *, scope):
        assert not arguments.full_text_source_record_ids
        return ResearcherToolObservation(tool_name=self.name, succeeded=True, payload={'research_bundle':{
            'source_records':[{'source_record_id':'src_a','work_id':'wrk_a','source_id':'arxiv','title':'Trusted Work A'},
                              {'source_record_id':'src_b','work_id':'wrk_b','source_id':'arxiv','title':'Trusted Work B'}],
            'artifacts':[{'artifact_id':'art_a','source_record_id':'src_a','role':'abstract'},
                         {'artifact_id':'art_b','source_record_id':'src_b','role':'abstract'}]}})


class ReadingTool(Reader):
    async def ainvoke(self, arguments, *, scope):
        self.calls.append(arguments)
        value = read() if arguments.artifact_id == 'art_a' else read('wrk_b','art_b',TEXT_B,sha256='b'*64)
        return ResearcherToolObservation(tool_name=self.name, succeeded=True,
            payload={'read_result':value.model_dump(mode='json')})


@pytest.mark.parametrize('native', [False,True])
@pytest.mark.parametrize('max_steps', [1,20])
def test_guided_workflow_generates_per_source_in_normal_and_budget_finish(tmp_path,native,max_steps):
    selector, generator = MenuModel(native=native), Model()
    class Client:
        async def acomplete(self,messages,*,options):
            if options.response_format and options.response_format.get('json_schema',{}).get('name') == 'research_card_selection':
                return await generator.acomplete(messages,options=options)
            return await selector.acomplete(messages,options=options)
    reader = ReadingTool()
    workflow = TaskResearcherWorkflow(Client(),ResearcherToolRegistry([ReadingDatabase(),reader]),
        EvidenceCardBuilder(prepare_store(tmp_path)),config=TaskResearcherConfig(
            guided_reading=True,text_choices=not native,max_steps=max_steps,max_tool_calls=10))
    result = asyncio.run(workflow.ainvoke(scope()))
    assert len(result.evidence_cards) == len(reader.calls) == (1 if max_steps == 1 else 2)
    assert len(generator.calls) == len(result.evidence_cards)
    assert result.status.value == ('partial' if max_steps == 1 else 'completed')
    assert all(e.provenance['read_receipts'][0]['caller']['role']=='researcher' for e in result.evidence)
    assert result.card_generation_audit


def test_selected_spans_pass_real_persisted_provenance_validation(tmp_path):
    from novelty_agent_framework.agents import DefaultEvidenceValidator
    store = prepare_store(tmp_path)
    manifest = store.load_manifest('paper-1')
    text = 'First paragraph.\n\nRepeated “formula” $x_i$.\n\nRepeated “formula” $x_i$.'
    artifact = manifest.artifacts[0]
    store.write_document('paper-1',work_id=artifact.work_id,artifact_id=artifact.artifact_id,
                         extension='txt',content=text)
    artifact.sha256 = hashlib.sha256(text.encode()).hexdigest()
    store.persist_manifest('paper-1',manifest)
    model = Model(lambda model,materials,messages: selection(list(materials['quotation_options'])[-1]))
    result = run(tmp_path,model,[read(text=text,sha256=artifact.sha256)],store=store)
    assert not result.failures
    validation = DefaultEvidenceValidator().validate(result.built.evidence_cards,
        tasks=[scope().research_task],evidence=result.built.evidence,novelty_points=[scope().novelty_point],
        paper_id='paper-1',reference_store=store)
    assert validation.accepted == tuple(result.built.evidence_cards) and not validation.rejected
    evidence = result.built.evidence[0]
    assert evidence.locator.char_start == text.rfind('Repeated')
    assert evidence.provenance['quotation_option_id'] in result.audit[0]['selected_options']


def test_two_selected_identical_passages_have_distinct_exact_locations(tmp_path):
    def both(model,materials,messages):
        payload = selection(next(iter(materials['quotation_options'])))
        payload['card']['quote_selections'] = [
            {'option_id':option,'interpretation':'当前片段。','confidence':0.8}
            for option in materials['quotation_options']]
        return payload
    text = 'Same.\n\nSame.'
    result = run(tmp_path,Model(both),[read(text=text)])
    assert not result.failures
    assert len({e.evidence_id for e in result.built.evidence}) == 2
    assert [e.locator.char_start for e in result.built.evidence] == [0,7]


def test_single_source_read_recovery_uses_the_same_selection_contract(tmp_path):
    from novelty_agent_framework.schemas.failures import RecoveryDecision, RecoveryAction
    request = scope()
    request = request.model_copy(update={'recovery':RecoveryDecision(
        action=RecoveryAction.READ_ARTIFACT, point_id=request.novelty_point.point_id,
        cause_event_ids=['offline-read-failure'], reason='read saved material',
        artifacts=[{'namespace':'research_reference','artifact_id':'art_a'}])})
    reader, model = ReadingTool(), Model()
    workflow = TaskResearcherWorkflow(model,ResearcherToolRegistry([reader]),
        EvidenceCardBuilder(prepare_store(tmp_path)), config=TaskResearcherConfig(guided_reading=True,text_choices=True))
    result = asyncio.run(workflow.ainvoke(request))
    assert len(result.evidence_cards) == 1 and len(model.calls) == 1
    assert result.evidence[0].quote == TEXT_A
