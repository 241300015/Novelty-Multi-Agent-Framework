"""Source-isolated Card generation from Harness-issued original-text options.

Reader stays a content adapter. Only this layer binds selection handles to original
spans; model outputs contain neither copied quotes nor provenance coordinates.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, field, replace
import hashlib
import json
import re
import uuid

from pydantic import ValidationError
from backend.env import ChatMessage, ModelCallBudgetExceeded, ModelCallOptions

from ..schemas import EvidenceCardBuilderResult, EvidenceCardDraft, EvidenceQuoteDraft, ResearchFinishDraft
from ..schemas.research_tools import ResearchCardSelectionDraft
from ..schemas.failures import FailureCode as C, CodedFailure, FailureScope, make_failure
from ..tools.evidence_card_builder import BoundQuote
from .failure_classification import model_failure_code, output_failure_code
from .runtime_artifacts import current_runtime_artifacts


def original_spans(text, *, max_chars=800):
    """Partition paragraphs into bounded, exact slices; never normalize their text."""
    if max_chars < 1:
        raise ValueError("span length must be positive")
    for match in re.finditer(r"\S[\s\S]*?(?=\n[ \t]*\n|\Z)", text):
        start, end = match.span()
        while end > start and text[end-1].isspace():
            end -= 1
        while start < end:
            stop = min(start + max_chars, end)
            if stop < end:
                boundaries = [m.end() for m in re.finditer(r"\s+", text[start:stop])]
                if boundaries and boundaries[-1] >= max_chars // 2:
                    stop = start + boundaries[-1]
            trimmed = stop
            while trimmed > start and text[trimmed-1].isspace():
                trimmed -= 1
            if trimmed > start:
                yield start, trimmed
            start = stop
            while start < end and text[start].isspace():
                start += 1


def selection_schema(options):
    """Export both conditional fields and the same option set checked at runtime."""
    schema = ResearchCardSelectionDraft.model_json_schema()
    schema['$defs']['ResearchQuoteSelection']['properties']['option_id'] = {
        'type': 'string', 'enum': list(options)}
    fields = {key: schema[key] for key in ('type', 'properties', 'required', 'additionalProperties')}
    with_card, without_card = deepcopy(fields), deepcopy(fields)
    with_card['properties'].update(card={'$ref':'#/$defs/ResearchCardAssessment'},
                                  no_evidence_reason={'type':'null'})
    without_card['properties'].update(card={'type':'null'},
                                     no_evidence_reason={'type':'string', 'minLength':1, 'pattern':r'\S'})
    schema['anyOf'] = [with_card, without_card]
    return schema


@dataclass
class CardGenerationResult:
    built: EvidenceCardBuilderResult = field(default_factory=EvidenceCardBuilderResult)
    failures: list = field(default_factory=list)
    audit: list[dict] = field(default_factory=list)
    steps: int = 0


class ResearchCardHarness:
    def __init__(self, client, builder, *, system_prompt, options=None):
        self.client, self.builder = client, builder
        self.system_prompt = system_prompt
        self.options = options or ModelCallOptions()

    async def run(self, request, reads, *, execution_limits=(), stop_reason=None):
        result = CardGenerationResult()
        groups = {}
        # Catalogs are per invocation, including retries of the same Task/Work.
        invocation = uuid.uuid4().hex[:16]
        for read in reads:
            if not read.text.strip():
                continue
            address = (read.namespace, read.work_id)
            group = groups.setdefault(address, {'reads':[], 'options':{}, 'title':None, 'audit':{
                'namespace':read.namespace.value, 'work_id':read.work_id,
                'status':'pending', 'options':{}, 'attempts':[], 'excluded_reads':[]}})
            if read in group['reads']:
                continue
            group['reads'].append(read)
            try:
                indexes = self.builder._manifest_indexes(request.subject_paper_id, [read])
                artifact = indexes[read.namespace].artifacts.get(read.artifact_id)
                if artifact is not None and artifact.sha256 != read.sha256:
                    raise CodedFailure(C.READER_HASH_MISMATCH, 'read hash differs from persisted artifact')
                if artifact is not None and artifact.role != read.role:
                    raise CodedFailure(C.READER_VERIFICATION_FAILED, 'read role differs from persisted artifact')
                if read.role.value == 'metadata':
                    group['audit']['excluded_reads'].append({'read_id':read.read_id,
                        'reason':'Metadata is not original-text evidence'})
                    result.built.warnings.append(f'Metadata excluded from quotation options for {read.work_id}.')
                    continue
                # Reuse the compiler's original-source admission rules, including
                # generated summaries and supplementary-web exclusion.
                self.builder._matching_reads(EvidenceQuoteDraft(quote=read.text,
                    interpretation='source admission', confidence=0), [read], indexes, request)
                group['title'] = indexes[read.namespace].works[read.work_id].title
                for start, end in original_spans(read.text):
                    binding = BoundQuote(read, start, end)
                    identity = json.dumps([invocation, read.namespace.value, read.work_id, read.artifact_id,
                        read.sha256, read.char_start + start, read.char_start + end], ensure_ascii=False)
                    option = 'span_' + hashlib.sha256(identity.encode()).hexdigest()[:24]
                    if option in group['options']:
                        continue
                    group['options'][option] = binding
                    group['audit']['options'][option] = {
                        'read_id':read.read_id, 'artifact_id':read.artifact_id, 'sha256':read.sha256,
                        'char_start':read.char_start + start, 'char_end':read.char_start + end,
                        'text_sha256':hashlib.sha256(binding.text.encode()).hexdigest()}
            except Exception as exc:
                code = getattr(exc, 'code', C.READER_VERIFICATION_FAILED)
                group['audit']['excluded_reads'].append({'read_id':read.read_id,
                    'code':code.value, 'error':str(exc)})
                result.built.warnings.append(f'Original text excluded for {read.work_id}: {exc}')
                if code not in {C.BUILDER_WEB_SUPPLEMENT, C.BUILDER_QUOTE_GENERATED}:
                    result.failures.append(self._failure(request, code, str(exc), read.work_id + ':' + read.read_id))

        budget_stopped = False
        for (_, work_id), group in groups.items():
            audit = group['audit']
            result.audit.append(audit)
            if not group['options']:
                audit.update(status='excluded', reason='No eligible original-text options')
                continue
            if budget_stopped:
                audit.update(status='not_run', reason='Shared model-call budget exhausted')
                result.failures.append(self._failure(request, C.MODEL_CALL_BUDGET,
                    audit['reason'], work_id))
                continue
            try:
                built, steps = await self._work(request, group, stop_reason=stop_reason,
                                                 execution_limits=execution_limits)
                result.steps += steps
                result.built.evidence.extend(built.evidence)
                result.built.evidence_cards.extend(built.evidence_cards)
                result.built.warnings.extend(built.warnings)
                # These are post-selection compiler failures, never repair prompts
                # asking the model to rewrite trusted quotation text.
                if built.rejections:
                    audit['status'] = 'failed'
                    audit['compiler_rejections'] = [r.model_dump(mode='json') for r in built.rejections]
                    for rejection in built.rejections:
                        result.failures.append(self._failure(request, rejection.code, rejection.reason, work_id))
            except Exception as exc:
                result.steps += len(audit['attempts'])
                code = (output_failure_code(exc) if isinstance(exc, (ValidationError, json.JSONDecodeError))
                        else model_failure_code(exc))
                audit.update(status='failed', code=code.value, error=str(exc))
                result.failures.append(self._failure(request, code, str(exc), work_id))
                result.built.warnings.append(f'Card generation failed for {work_id}: {exc}')
                budget_stopped = isinstance(exc, ModelCallBudgetExceeded)
        if not groups:
            result.built.warnings.append('No successful original-text reads; Harness generated no Cards.')
        return result

    async def _work(self, request, group, *, stop_reason, execution_limits):
        options = group['options']
        audit = group['audit']
        schema = selection_schema(options)
        point = request.novelty_point.model_dump(mode='json', include={
            'claim', 'claim_en', 'technical_features', 'technical_features_en'})
        materials = {
            'comparison_target': {'purpose':'comparison only; not selectable evidence', **point},
            'candidate': {'title':group['title']},
            'quotation_options': {key:{'text':span.text, 'role':span.read.role.value}
                                  for key, span in options.items()},
            'coverage': {'read_has_more':any(r.has_more for r in group['reads']),
                         'stop_reason':stop_reason,
                         'execution_limits':[{'tool':i['tool'], 'reason':i['reason']} for i in execution_limits]},
        }
        messages = [ChatMessage(role='system', content=self.system_prompt),
                    ChatMessage(role='user', content=json.dumps(materials, ensure_ascii=False))]
        call_options = replace(self.options, tools=(), tool_choice='none', response_format={
            'type':'json_schema', 'json_schema':{'name':'research_card_selection', 'strict':True, 'schema':schema}})
        runtime = current_runtime_artifacts()
        stage = runtime.start_stage('research_card', {'novelty_point': request.novelty_point.model_dump(mode='json'),
            'research_task': request.research_task.model_dump(mode='json'),
            'work_id':audit['work_id'], 'namespace':audit['namespace'], 'options':audit['options']}) if runtime else None
        try:
            draft = None
            # Temporary bounded correction: one feedback opportunity, then retain
            # this source's failure and continue other independent source drafts.
            for attempt in range(2):
                record = {'attempt':attempt+1}
                audit['attempts'].append(record)
                response = await self.client.acomplete(messages, options=call_options)
                record['raw_output'] = response.content
                record['provider_usage'] = response.usage
                choices = response.raw.get('choices', []) if isinstance(response.raw, dict) else []
                if choices and choices[0].get('finish_reason') == 'length':
                    raise CodedFailure(C.MODEL_OUTPUT_TRUNCATED, 'single-source Card output truncated')
                try:
                    if response.tool_calls:
                        raise CodedFailure(C.HARNESS_NATIVE_CALL, 'Card generation has no tools')
                    draft = ResearchCardSelectionDraft.model_validate_json(response.content or '')
                    selected = draft.card.quote_selections if draft.card else []
                    if any(item.option_id not in options for item in selected):
                        raise CodedFailure(C.HARNESS_OPTION_UNKNOWN, 'select only quotation options issued for this source')
                    record['status'] = 'accepted'
                    break
                except (ValidationError, CodedFailure) as exc:
                    draft = None
                    record.update(status='rejected', code=output_failure_code(exc).value, error=str(exc))
                    if attempt:
                        raise
                    messages.extend([ChatMessage(role='assistant', content=response.content or '[invalid tool call]'),
                        ChatMessage(role='user', content=json.dumps({'correction':str(exc),
                            'instruction':'只纠正当前单篇结果的结构或选项。沿用同一 quotation_options，禁止填写 quote、来源和定位。'
                                          '这是一次临时协议纠正机会；仍失败则保留失败并结束当前文献生成。'}, ensure_ascii=False))])
            if draft.card is None:
                audit.update(status='no_evidence', reason=draft.no_evidence_reason, selected_options=[])
                built = EvidenceCardBuilderResult(warnings=[f"No Card for {group['title']}: {draft.no_evidence_reason}"])
            else:
                selections = draft.card.quote_selections
                spans = [options[item.option_id] for item in selections]
                card = EvidenceCardDraft(**draft.card.model_dump(exclude={'quote_selections'}), quotes=[
                    EvidenceQuoteDraft(quote=span.text, interpretation=item.interpretation, confidence=item.confidence)
                    for item, span in zip(selections, spans, strict=True)])
                built = self.builder.build(ResearchFinishDraft(cards=[card]), scope=request,
                    read_results=group['reads'], selected_quotes=spans)
                if not built.rejections:
                    built.evidence = [e.model_copy(update={'provenance':{**e.provenance,
                        'quotation_option_id':item.option_id}})
                        for e, item in zip(built.evidence, selections, strict=True)]
                audit.update(status='completed' if not built.rejections else 'failed',
                    selected_options=[item.option_id for item in selections],
                    card_ids=[c.card_id for c in built.evidence_cards])
            if runtime and stage:
                if built.rejections:
                    runtime.fail_stage(stage, ValueError('selected Card compilation failed'))
                else:
                    runtime.finish_stage(stage, audit)
            return built, len(audit['attempts'])
        except BaseException as exc:
            if runtime and stage:
                runtime.fail_stage(stage, exc)
            raise

    @staticmethod
    def _failure(request, code, message, work_id):
        return make_failure(code, scope=FailureScope(paper_id=request.subject_paper_id,
            run_id=request.run_id, point_id=request.novelty_point.point_id,
            task_id=request.research_task.task_id, node='researcher.card_generation'),
            message=message[:500], occurrence_id=work_id)
