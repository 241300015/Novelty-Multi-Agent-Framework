"""Controlled single-card orchestration, separate from point-level adjudication."""
from __future__ import annotations

import asyncio
import json
import time
from copy import deepcopy
from dataclasses import replace

from backend.env import ModelCallOptions
from pydantic import ValidationError

from ..core.format_repair import repair_json
from ..core.review_validation import feature_catalog, validate_review_references
from ..core.reviewer_evidence import reviewer_model_view
from ..core.reviewer_choices import ReviewerSelectionError
from ..core.tool_call_harness import ToolCallHarness, ToolCallHarnessConfig, ToolCallHarnessEvent
from ..response_language import with_chinese_explanations
from ..schemas import ReviewStatus
from ..schemas.domain import ReviewerSupportReview
from ..tools.reader import ReviewerReaderTool
from ..tools.researcher_registry import ResearcherToolRegistry
from ..workflows.reviewer_reading_policy import ReviewerReadingPolicy


SUPPORT_INSTRUCTION = """<role>
You review one EvidenceCard. Compare the reference Work's read material with the target Technical Features. MUST NOT adjudicate novelty at the Novelty Point level.
</role>

<constraints>
novelty_point.claim and feature_catalog describe the Query Paper's claims under assessment. cards, the reference Work, and selected original text provide comparison material. MUST NOT treat the target claim as a fact about the reference Work or use it to prove itself. Use the reference Work and Technical Feature bound by the current judgment_menu.
</constraints>

<task>
## Follow the current phase
- assess_card / reassess_card: Judge material usability. A usable card provides traceable support for a bounded comparison. It does not establish that every Technical Feature was disclosed or establish the Query Paper's novelty. Preserve both partial support and unknowns.
- decide_reading: Identify the Technical Feature and the type of missing support. If only navigation, background, or an overview is available, the key mechanism remains unknown, and the menu allows body reading within budget, PREFER reading the relevant reference Work. The single-card Reader follows program-managed offsets in sequence. MUST NOT jump to a section, choose an offset, or call a search tool outside the menu.
- You MAY finish and state the limitations when material supports a bounded assessment or further reading is unavailable or cannot resolve the gap. Reading every page is optional. Saving full text, finishing the abstract, or seeing a section heading does not show that the relevant body text was read.
- With a nonempty menu, return ONLY {"option_id":"an option from the current menu"}. After a read, choose another read or select the stop option that states your updated material usability rating. If only ratings remain, choose one. Output the final JSON matching review_schema ONLY when stage=draft and the menu is empty.

## Judge each slot
Review the reference Work, target Technical Feature, and option meanings in judgment_menu. Check Evidence for that same Work before choosing a relation. MUST NOT infer meaning from option order or reuse judgments across slots.
- Disclosed: Evidence establishes the key mechanism and necessary conditions. A term or method name is insufficient.
- Partially disclosed: Evidence confirms an identifiable part of the mechanism but leaves essential conditions unconfirmed. Explain both.
- Explicitly incompatible: Evidence gives an incompatible mechanism or constraint for the same object and conditions. Different methods may coexist. MUST NOT infer incompatibility solely from a different method.
- Unknown: use the unknown option and the insufficient basis when the feature is unmentioned, unread, only background, or the mechanism cannot be confirmed. You MAY retain Evidence that explains the limitation or select no Evidence.
- For example, if a target requires a new graph of a fixed size and the source only describes graph embeddings or names an autoencoder, the size is unknown. If the reason is simply that the mechanism was not described in enough detail to verify it, use unknown. MUST NOT convert missing Evidence into incompatibility by calling it inference.

## Ground the judgment
- For a non-unknown relation, select Evidence from the same reference Work. It MUST have been displayed and support that relation. Choose the basis type for direct statement, mechanism equivalence, or limited inference. Explain conditions and limits for equivalence or inference. A table of contents, navigation, title, or successful registration cannot establish a technical relationship.
- In attribution_choice, the authors are those of the reference Work. Use related_work for a method by other authors described in a survey and unknown when attribution cannot be confirmed. A paper can mention a method without proposing it.
- In reason, briefly explain the mechanism the original text confirms, its correspondence or incompatibility with the current Technical Feature, and remaining unknowns. MUST NOT restate the target contribution or repeat irrelevant source text. Check consistency between the selected option and the reason before returning the response. MUST NOT output an extra field for that check.
- Use material_assessment to state the bounded comparisons and limitations of the material actually read. Choose its support in material_evidence_choices. MUST NOT infer paper-wide absence from a local omission. If there is a specific Evidence gap, fill supplement_request. Otherwise return null.
</task>"""


SUPPORT_CHOICE_CONTRACT = """
<choice_contract>
- During finalization return ONLY material_assessment, material_evidence_choices, feature_judgments, and supplement_request.
- Each feature_judgments item contains ONLY judgment_choice, basis_choice, attribution_choice, evidence_choices, and reason. Return an object keyed by judgment_menu slot. Use ONLY judgments from the slot's own group.
- Choose ONLY options from the current Harness. MUST NOT output novelty_point_id, feature_id, work_choice, work_id, relation, basis_type, source_context, card_ids, evidence_refs, support_reason, or highly_relevant_works. The program binds or assembles them.
- supported means the reference Work discloses the Technical Feature and does not verify the Query Paper's claim.
- Relation, basis, and reason MUST agree. Use unknown if the feature was unmentioned, unread, or unconfirmed. contradicted requires incompatible original Evidence for the same object and conditions.
</choice_contract>"""


def _strict_support_schema(schema: dict) -> dict:
    """Require explicit fields on the wire without changing stored model defaults.

    Walk schema keywords, not arbitrary annotations/property names. References
    stay intact; their definitions and every union/array branch are visited.
    Existing nullable types and non-unknown evidence constraints are preserved.
    """
    result = deepcopy(schema)

    def visit(node):
        if not isinstance(node, dict):
            return
        node.pop("default", None)  # A generation contract does not fill defaults.
        if node.get("type") == "object" or "properties" in node:
            node["required"] = list(node.get("properties", {}))
            node["additionalProperties"] = False
        for keyword in ("properties", "$defs", "definitions", "patternProperties"):
            for child in node.get(keyword, {}).values():
                visit(child)
        for keyword in ("items", "additionalProperties"):
            visit(node.get(keyword))
        for keyword in ("anyOf", "oneOf", "allOf", "prefixItems"):
            for child in node.get(keyword, []):
                visit(child)

    visit(result)
    return result


async def review_controlled_card(reviewer, request):
    # Import shared legacy helpers lazily: the public reviewer owns compatibility.
    from .evidence_reviewer import (_BudgetedClient, _extract_json, _record_review_event,
        _review_execution_facts, _review_exception_issue, _review_failure_cause)

    # Registry correction bookkeeping is mutable; tools themselves expose request-scoped I/O.
    registry = ResearcherToolRegistry([reviewer.tools.get(name) for name in reviewer.tools.names])
    policy = None
    result = None
    phase = "material"
    selection_draft = None
    client = _BudgetedClient(reviewer._client(), reviewer.config.card_timeout_seconds,
                             max_calls=reviewer.config.max_steps)
    options = replace(reviewer.model_options or ModelCallOptions(temperature=reviewer.config.temperature),
        tools=(), tool_choice="none", response_format=None)

    def state():
        return {**(policy.snapshot() if policy else {"stage": phase}),
                "model_calls_used": client.calls_used, "model_call_limit": reviewer.config.max_steps}

    def execution_issues():
        # The ledger alone owns successful read audits. Retain tool failures even
        # when a deadline cancels the harness before it can return its trace.
        trace = [ToolCallHarnessEvent(kind="tool_result", observation=obs.model_copy(update={
            "payload": {key: value for key, value in obs.payload.items()
                        if key not in {"read_result", "read_results"}}
        })) for obs in policy.observations] if policy else []
        issues, _ = _review_execution_facts(trace, request)
        return issues

    async def run():
        nonlocal policy, phase, result
        reader = registry.get("reader") if "reader" in registry.names else None
        catalog = reader.material_catalog(request) if isinstance(reader, ReviewerReaderTool) else []
        policy = ReviewerReadingPolicy(registry, request, catalog=catalog,
            max_read_chars=reviewer.config.max_total_read_chars, max_tool_calls=reviewer.config.max_tool_calls)
        system = with_chinese_explanations(reviewer._render_instruction(reviewer.config.support_prompt_name, SUPPORT_INSTRUCTION) + SUPPORT_CHOICE_CONTRACT)
        schema = policy.draft_schema()
        card = request.cards[0].model_dump(mode="json")
        card["evidence_ids"] = [eid for eid in card["evidence_ids"] if eid in policy.ledger.choices()]
        user = json.dumps(policy.references.project({"novelty_point": request.novelty_point.model_dump(mode="json"),
            "tasks": [task.model_dump(mode="json") for task in request.tasks],
            "cards": [card],
            "evidence": reviewer_model_view([e.model_dump(mode="json") for e in request.evidence
                                               if e.evidence_id in policy.ledger.choices()]),
            "feature_catalog": feature_catalog(request.novelty_point)}), ensure_ascii=False)
        _record_review_event("reviewer_case_start", request, {"actual_model_input": {"system": system, "user": user},
            "draft_schema": schema, "harness_state": state()})
        harness = ToolCallHarness(client, registry, config=ToolCallHarnessConfig(
            max_turns=reviewer.config.max_steps, max_tool_calls=reviewer.config.max_tool_calls,
            max_total_read_chars=reviewer.config.max_total_read_chars, text_choices=True),
            action_policy_factory=lambda _registry, _scope: policy)
        phase = "model"
        result = await harness.run(system_prompt=system, initial_user_message=user, scope=request, options=options)
        phase = "schema"
        schema = policy.draft_schema()
        final_options = policy.final_options(options)

        def parse_draft(content):
            nonlocal selection_draft
            selection_draft = json.loads(_extract_json(content))
            return policy.judgments.compile(selection_draft)

        try:
            draft = parse_draft(result.final_content)
        except ReviewerSelectionError:
            raise
        except (ValueError, ValidationError) as exc:
            repaired = await repair_json(client, result.final_content,
                schema, final_options, validation_error=exc)
            draft = parse_draft(repaired)
        phase = "reference"
        refs = [eid for work in draft.highly_relevant_works for eid in work.evidence_ids]
        refs += [eid for item in draft.feature_comparisons for eid in item.evidence_refs]
        if any(eid not in policy.ledger.choices() for eid in refs):
            raise ValueError("single-card draft cites evidence absent from its ledger")
        issues = execution_issues()
        # Validate references before marking the invocation completed.
        review = ReviewerSupportReview(**draft.model_dump(), status=ReviewStatus.INSUFFICIENT_EVIDENCE,
            support_status=policy.support_history[-1]["status"], harness_state=state(),
            review_evidence=list(policy.ledger.evidence.values()), reader_observations=list(policy.ledger.audits.values()),
            execution_issues=issues)
        validate_review_references(review, request)
        policy.complete()
        review = ReviewerSupportReview.model_validate({**review.model_dump(), "status": "reviewed",
                                                       "harness_state": state()})
        _record_review_event("single_card_result", request, {"review": review.model_dump(mode="json"),
            "raw_draft": draft.model_dump(mode="json"), "model_calls": client.calls_used,
            "model_selection": selection_draft,
            "judgment_menu": policy.judgments.menu(),
            "execution_status": "completed", "choice_bindings": policy.references.bindings})
        return review

    try:
        return await asyncio.wait_for(run(), reviewer.config.card_timeout_seconds)
    except Exception as exc:
        if not reviewer.config.fail_closed:
            raise
        cause = ("budget_exhausted" if isinstance(exc, TimeoutError) and time.monotonic() >= client.deadline
                 else _review_failure_cause(exc))
        issues = execution_issues()
        review = ReviewerSupportReview(novelty_point_id=request.novelty_point.point_id,
            status=ReviewStatus.INSUFFICIENT_EVIDENCE, support_reason="单卡核验未完成；保留实际读取账本，需恢复核验。",
            incomplete_reason=cause, harness_state=state(),
            support_status=policy.support_history[-1]["status"] if policy and policy.support_history else None,
            review_evidence=list(policy.ledger.evidence.values()) if policy else [],
            reader_observations=list(policy.ledger.audits.values()) if policy else [],
            execution_issues=[*issues, _review_exception_issue(exc, request, phase)])
        _record_review_event("single_card_incomplete", request, {"review": review.model_dump(mode="json"),
            "error_type": type(exc).__name__, "error": str(exc), "model_calls": client.calls_used,
            "choice_bindings": policy.references.bindings if policy else {}})
        return review
