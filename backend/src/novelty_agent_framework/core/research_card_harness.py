"""Source-isolated Card generation from Harness-issued original-text options.

Reader stays a content adapter. Only this layer binds selection handles to original
spans; model outputs contain neither copied quotes nor provenance coordinates.
"""
from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field, replace
import hashlib
import json
import re
import uuid

from pydantic import ValidationError
from backend.env import ChatMessage, ModelCallBudgetExceeded, ModelCallOptions

from ..schemas import EvidenceCardBuilderResult, EvidenceCardDraft, EvidenceQuoteDraft, ResearchFinishDraft
from ..schemas.domain import SearchStrategy
from ..schemas.references import ArtifactNamespace, SearchExecutionStatus, SourceKind
from ..schemas.research_tools import ResearchCardSelectionDraft
from ..schemas.failures import FailureCode as C, CodedFailure, FailureScope, make_failure
from ..tools.evidence_card_builder import BoundQuote
from .failure_classification import model_failure_code, output_failure_code
from .harness_status import research_card_status
from .runtime_artifacts import current_runtime_artifacts


def project_search_route(strategy: SearchStrategy) -> dict:
    return {
        "level": strategy.level,
        "expression": strategy.expression,
        "description": strategy.description,
        "verify_on_read": strategy.verify_on_read,
    }


def _retrieved_routes(request, executions):
    """Index executed route identity by actual, source-scoped result record."""
    route_counts = Counter(
        (strategy.strategy_id, strategy.level) for strategy in request.search_plan.strategies
    )
    routes = {}
    for execution in executions:
        parameters = execution.parameters
        if (
            execution.run_id != request.run_id
            or parameters.get("task_id", request.research_task.task_id) != request.research_task.task_id
            or parameters.get("novelty_point_id", request.novelty_point.point_id) != request.novelty_point.point_id
            or execution.status not in {SearchExecutionStatus.SUCCEEDED, SearchExecutionStatus.PARTIAL}
        ):
            continue
        strategy_id = parameters.get("strategy_id")
        level = parameters.get("level")
        if not isinstance(strategy_id, str) or not isinstance(level, str):
            continue
        base_strategy = parameters.get("base_strategy")
        if parameters.get("variant_id") == strategy_id and isinstance(base_strategy, str):
            strategy_id = base_strategy
        key = (strategy_id, level)
        if route_counts[key] != 1:
            continue
        for result in execution.results:
            routes.setdefault((execution.source_id, result.source_record_id), set()).add(key)
    return routes


def _work_route_context(plan, records, work_id, retrieved_routes):
    bound_routes = set()
    for record in records:
        if record.work_id == work_id and record.source_kind == SourceKind.STRUCTURED_DATABASE:
            bound_routes.update(retrieved_routes.get((record.source_id, record.source_record_id), ()))
    return {
        "scope": "work_bound" if bound_routes else "task_reference",
        "routes": [
            project_search_route(strategy) for strategy in plan.strategies
            if not bound_routes or (strategy.strategy_id, strategy.level) in bound_routes
        ],
    }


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
    """Emit a portable strict object; domain validation enforces card/reason exclusivity."""
    schema = ResearchCardSelectionDraft.model_json_schema()
    schema["$defs"]["ResearchQuoteSelection"]["properties"]["option_id"] = {
        "type": "string", "enum": list(options),
    }
    assessment = schema["$defs"]["ResearchCardAssessment"]
    assessment["required"] = list(assessment["properties"])
    for property_schema in assessment["properties"].values():
        property_schema.pop("default", None)
    schema["properties"]["no_evidence_reason"]["anyOf"] = [
        {"type": "string", "minLength": 1, "pattern": r"\S"}, {"type": "null"},
    ]
    return schema


@dataclass
class CardGenerationResult:
    built: EvidenceCardBuilderResult = field(default_factory=EvidenceCardBuilderResult)
    failures: list = field(default_factory=list)
    audit: list[dict] = field(default_factory=list)
    steps: int = 0


class ResearchCardHarness:
    def __init__(self, client, builder, *, system_prompt, options=None, max_cards=3):
        self.client, self.builder = client, builder
        self.system_prompt = system_prompt
        self.options = options or ModelCallOptions()
        self.max_cards = max_cards

    async def run(self, request, reads, *, search_executions=(), stop_reason=None,
                  model_budget_exhausted=False, decisions=()):
        intents = {(row["namespace"], row["work_id"]): row["reason_code"] for row in decisions
                   if row.get("work_id") and row["reason_code"] in {
                       "selected_in_exploration", "skipped_in_exploration", "full_text_selected_in_exploration"}}

        result = CardGenerationResult()
        retrieved_routes = _retrieved_routes(request, search_executions)
        groups = {}
        # Catalogs are per invocation, including retries of the same Task/Work.
        invocation = uuid.uuid4().hex[:16]
        for read in reads:
            address = (read.namespace, read.work_id)
            group = groups.setdefault(address, {'reads':[], 'options':{}, 'title':None, 'audit':{
                'namespace':read.namespace.value, 'work_id':read.work_id,
                'status':'pending', 'options':{}, 'attempts':[], 'excluded_reads':[]}})
            if read in group['reads']:
                continue
            group['reads'].append(read)
            if not read.text.strip():
                group['audit']['excluded_reads'].append({'read_id': read.read_id,
                    'reason': 'Reader observation contained no selectable text'})
                continue
            try:
                indexes = self.builder._manifest_indexes(request.subject_paper_id, [read])
                if read.role.value == 'metadata':
                    group['audit']['excluded_reads'].append({'read_id':read.read_id,
                        'reason':'Metadata is not original-text evidence'})
                    result.built.warnings.append(f'Metadata excluded from quotation options for {read.work_id}.')
                    continue
                # Reuse the compiler's original-source admission rules, including
                # generated summaries and supplementary-web exclusion.
                source_quote = EvidenceQuoteDraft(quote=read.text, interpretation='source admission', confidence=0)
                self.builder._matching_reads(source_quote, [read], indexes, request, exact_selection=True)
                artifact = indexes[read.namespace].artifacts[read.artifact_id]
                group['title'] = indexes[read.namespace].works[read.work_id].title
                if 'route_context' not in group['audit']:
                    records = (indexes[read.namespace].records.values()
                               if read.namespace == ArtifactNamespace.RESEARCH_REFERENCE else ())
                    group['audit']['route_context'] = _work_route_context(
                        request.search_plan, records, read.work_id, retrieved_routes,
                    )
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
                        'source_record_id':artifact.source_record_id,
                        'char_start':read.char_start + start, 'char_end':read.char_start + end,
                        'text_sha256':hashlib.sha256(binding.text.encode()).hexdigest()}
            except Exception as exc:
                code = getattr(exc, 'code', C.READER_VERIFICATION_FAILED)
                group['audit']['excluded_reads'].append({'read_id':read.read_id,
                    'code':code.value, 'error':str(exc)})
                result.built.warnings.append(f'Original text excluded for {read.work_id}: {exc}')
                if code not in {C.BUILDER_WEB_SUPPLEMENT, C.BUILDER_QUOTE_GENERATED}:
                    result.failures.append(self._failure(request, code, str(exc), read.work_id + ':' + read.read_id))

        def priority(address):
            intent = intents.get((address[0].value, address[1]))
            route = groups[address]["audit"].get("route_context", {})
            levels = {r["level"] for r in route.get("routes", [])} if route.get("scope") == "work_bound" else set()
            return ({"full_text_selected_in_exploration": 0, "selected_in_exploration": 1}.get(intent, 2),
                    not bool(levels & {"direct_precedent", "strict"}))

        budget_stopped = model_budget_exhausted
        selected = 0
        for address in sorted(groups, key=priority):
            namespace, work_id = address
            group = groups[address]
            audit = group['audit']
            result.audit.append(audit)
            if intents.get((namespace.value, work_id)) == 'skipped_in_exploration':
                self._skip(request, audit, 'skipped_in_exploration', 'The Researcher skipped this candidate.')
                continue
            if not group['options']:
                audit.update(status='excluded', reason='No eligible original-text options')
                continue
            if budget_stopped:
                audit.update(status='not_run', reason='Shared model-call budget exhausted', code=C.MODEL_CALL_BUDGET.value)
                result.failures.append(self._failure(request, C.MODEL_CALL_BUDGET,
                    audit['reason'], work_id))
                continue
            if selected >= self.max_cards:
                self._skip(request, audit, 'capped_by_task_card_limit',
                           'The task card selection quota was exhausted.')
                continue
            selected += 1
            try:
                with research_card_status(namespace, work_id):
                    built, steps = await self._work(request, group, stop_reason=stop_reason)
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
                dispatched = sum(item.get('status') != 'not_dispatched' for item in audit['attempts'])
                result.steps += dispatched
                code = (output_failure_code(exc) if isinstance(exc, (ValidationError, json.JSONDecodeError))
                        else model_failure_code(exc))
                budget_stopped = isinstance(exc, ModelCallBudgetExceeded)
                status = 'not_run' if budget_stopped and not dispatched else 'failed'
                audit.update(status=status, code=code.value, error=str(exc))
                result.failures.append(self._failure(request, code, str(exc), work_id))
                result.built.warnings.append(f'Card generation {status} for {work_id}: {exc}')
        if not groups:
            result.built.warnings.append('No successful original-text reads; Harness generated no Cards.')
        return result

    @staticmethod
    def _skip(request, audit, code, reason):
        audit.update(status="excluded", reason_code=code, reason=reason)
        runtime = current_runtime_artifacts()
        if runtime is not None:
            stage = runtime.start_stage("research_card", {
                "work_id": audit["work_id"], "namespace": audit["namespace"],
                "task_id": request.research_task.task_id,
            })
            runtime.finish_stage(stage, audit)

    async def _work(self, request, group, *, stop_reason):
        options = group['options']
        audit = group['audit']
        schema = selection_schema(options)
        point = request.novelty_point.model_dump(mode='json', include={
            'claim', 'claim_en', 'technical_features', 'technical_features_en'})
        materials = {
            'comparison_target': {'purpose':'comparison only; not selectable evidence', **point},
            'candidate': {'title':group['title']},
            'route_context': audit['route_context'],
            'quotation_options': {key:{'text':span.text, 'role':span.read.role.value}
                                  for key, span in options.items()},
            'coverage': {'read_has_more':any(r.has_more for r in group['reads']), 'stop_reason':stop_reason},
        }
        messages = [ChatMessage(role='system', content=self.system_prompt),
                    ChatMessage(role='user', content=json.dumps(materials, ensure_ascii=False))]
        call_options = replace(self.options, tools=(), tool_choice='none', response_format={
            'type':'json_schema', 'json_schema':{'name':'research_card_selection', 'strict':True, 'schema':schema}})
        runtime = current_runtime_artifacts()
        stage = runtime.start_stage('research_card', {'novelty_point': request.novelty_point.model_dump(mode='json'),
            'research_task': request.research_task.model_dump(mode='json'),
            'work_id':audit['work_id'], 'namespace':audit['namespace'],
            'route_context':audit['route_context'], 'options':audit['options']}) if runtime else None
        try:
            draft = None
            # Temporary bounded correction: one feedback opportunity, then retain
            # this source's failure and continue other independent source drafts.
            for attempt in range(2):
                record = {'attempt':attempt+1}
                audit['attempts'].append(record)
                try:
                    response = await self.client.acomplete(messages, options=call_options)
                except ModelCallBudgetExceeded as exc:
                    record.update(status='not_dispatched', code=C.MODEL_CALL_BUDGET.value, error=str(exc))
                    raise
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
                            'instruction':'Correct ONLY the structure or choices for this Work. Use the same quotation_options. MUST NOT supply quote, provenance, or offsets. '
                                          'This is one temporary correction opportunity. If it still fails, the Harness records the failure and ends drafting for this Work.'}, ensure_ascii=False))])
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
