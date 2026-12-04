"""Standard Reviewer. Card evidence and point adoption use separate invocations."""
from __future__ import annotations

import asyncio
from collections import Counter
from contextlib import nullcontext
from dataclasses import replace
from datetime import datetime, timezone
import json
import time
import uuid

from backend.env import ChatMessage, ModelCallOptions, PromptRenderError
from pydantic import ValidationError

from ..core.review_validation import feature_catalog, validate_review_references
from ..core.reviewer_judgments import compile_support, validate_feature_grid
from ..core.reviewer_publication import ReviewDates, has_earlier_coverage
from ..core.reviewer_summary import assemble_summary, conflicts, SummaryVerification
from ..core.runtime_artifacts import current_runtime_artifacts
from ..core.standard_loop import BoundProblem, Completion, LoopLimits, Problem, run_standard
from ..core.standard_prompts import freeze_standard_prompt, LoadSkillTool, prompt_root, Source
from ..core.standard_status import StatusBar
from ..schemas import NoveltyPointReview, NoveltyPointReviewRequest, ReviewStatus
from ..schemas.domain import ReviewerSupportReview
from ..schemas.failures import CodedFailure, FailureCode as C, failure_family, FailureScope, make_failure
from ..schemas.reviewer_handoff import StandardCardDraft, StandardPointDraft
from ..tools.researcher_registry import ResearcherToolRegistry
from .evidence_reviewer import (
    _bind_summary_ledger, _compact_summary_rows, _insufficient_review, _record_review_event,
    _review_exception_issue, _summary_incomplete_reason, _summary_model_rows, _validate_verdict_coverage,
)
from .reviewer_standard_tools import callbacks, CardReader, PointRecheck
from .reviewer_standard_history import summary_history


def _source(value, origin, identity, trust="runtime", **labels):
    return Source(json.dumps(value, ensure_ascii=False), origin, identity, trust=trust, **labels)


def _request(request):
    request = NoveltyPointReviewRequest.model_validate(request.model_dump())
    for ids in ([card.card_id for card in request.cards], [e.evidence_id for e in request.evidence]):
        if len(ids) != len(set(ids)):
            raise ValueError("duplicate identity in Reviewer scope")
    return request


def _single(request, card):
    return request.model_copy(update={"cards": [card], "evidence": [
        item for item in request.evidence if item.evidence_id in card.evidence_ids]})


async def review_point(reviewer, request):
    """The direct API obeys the same isolation as the graph's card fan-out."""
    request = _request(request)
    if not request.cards or not request.evidence:
        return _insufficient_review(request.novelty_point.point_id, "缺少本点可核对的卡片或依据。",
                                    cause="material_unavailable")
    rows = []
    for index, card in enumerate(request.cards):
        result = await reviewer.review_card(_single(request, card))
        rows.append({"index": index, "novelty_point_id": card.novelty_point_id, "card_id": card.card_id,
                     "status": "completed", "review": result.model_dump(mode="json")})
    return await reviewer.summarize_reviews(request, rows)


def _bundle(reviewer, *, card=None, verification=None, timing=None, expected_manifest=None):
    tools = [LoadSkillTool()]
    if card is None:
        role, draft = "reviewer_summary", StandardPointDraft
        tools.append(PointRecheck(verification, timing))
    else:
        role, draft = "reviewer_card", StandardCardDraft
        if card.reader is not None:
            tools.append(card)
    registry = ResearcherToolRegistry(tools)
    startup = getattr(reviewer, "_review_manifests", {}).get(role)
    if expected_manifest is not None and startup != expected_manifest:
        raise ValueError("summary checkpoint differs from the frozen role contract")
    try:
        prompt = freeze_standard_prompt(role, registry, draft, root=prompt_root(reviewer._prompts),
                                        expected_manifest=startup)
    except PromptRenderError as exc:
        raise ValueError(f"cannot verify frozen {role} dependencies") from exc
    return registry, prompt


def summary_manifest(reviewer):
    # No live ledger is needed to freeze the public summary catalog and templates.
    return _bundle(reviewer)[1].manifest


def card_manifest(reviewer):
    reader = reviewer.tools.get("reader") if "reader" in reviewer.tools.names else None
    return _bundle(reviewer, card=CardReader(None, reader))[1].manifest


def freeze_manifests(reviewer):
    return {"reviewer_card": card_manifest(reviewer), "reviewer_summary": summary_manifest(reviewer)}


def _state(state, prompt, prior, *, stage, invocation):
    tools = Counter(prior.get("tool_counts", {}))
    tools.update(state.tool_counts)
    latest = next((row.view for row in reversed(state.records)
                   if row.call.name in {"reader", "reviewer_recheck"}), {})
    error = latest.get("error")
    return {"execution_mode": "standard", "stage": stage, "prompt_ref": prompt.manifest_ref,
            "invocation_id": invocation,
            "last_evidence_error": error["code"] if error else None,
            "model_calls_used": prior.get("model_calls_used", 0) + state.turns_used,
            "tool_counts": dict(tools), "read_chars": prior.get("read_chars", 0) + state.read_chars}


def _failure_code(reason):
    if reason == "model_call_budget_exhausted":
        return C.MODEL_CALL_BUDGET
    if reason == "deadline_exhausted":
        return C.BUDGET_EXHAUSTED
    try:
        return C(reason)
    except ValueError:
        return C.UNKNOWN


def _unresolved_read(state, fallback=None):
    code = state.get("last_evidence_error")
    if not code:
        return fallback
    family = failure_family(_failure_code(code))
    if family == C.BUDGET_EXHAUSTED or fallback == "budget_exhausted":
        return "budget_exhausted"
    if family == C.MATERIAL_UNAVAILABLE and fallback != "technical_error":
        return "material_unavailable"
    return "technical_error"


class _Stopped(CodedFailure):
    def __init__(self, reason, state, denials):
        super().__init__(_failure_code(reason), reason)
        self.state = {**state, "stop_reason": reason}
        self.denials = denials


def _denials(request, state):
    issues = []
    for row in state.records:
        error = row.view.get("error")
        if not error or row.dispatched:
            continue
        issues.append(make_failure(_failure_code(error["code"]), scope=FailureScope(
            paper_id=request.subject_paper_id, point_id=request.novelty_point.point_id,
            card_id=request.cards[0].card_id if row.call.name == "reader" else None),
            message="Reviewer tool request was not dispatched.", occurrence_id=row.call.id))
    return issues


def _invocation(point_id, role_id, attempt):
    """Keep prompt, native loop and final business event in one causal scope."""
    runtime = current_runtime_artifacts()
    bound = runtime.bound_invocation_id if runtime else None
    invocation = bound or f"reviewer/{role_id}/{uuid.uuid4().hex}"
    binding = (runtime.invocation(invocation, point_id=point_id, task_id=role_id, attempt=attempt)
               if runtime and not bound else nullcontext())
    return invocation, binding


async def _run(reviewer, request, registry, prompt, limits, scope, materials, complete, *,
               invocation, revalidate_history, prior=None):
    prior = prior or {}
    started = time.monotonic()
    point = request.novelty_point
    constraints = {"model_calls": limits.max_turns, "tool_calls": limits.max_tool_calls,
                   "per_tool": dict(limits.per_tool_limits), "read_chars": limits.max_read_chars}
    scope = {**scope, "publication_cutoff_year": request.publication_cutoff_year}
    rendered = prompt.render(
        objective=_source({"novelty_point": point.model_dump(mode="json"),
                           "feature_catalog": feature_catalog(point)}, "target", point.point_id, "user"),
        scope=_source(scope, "review_scope", request.subject_paper_id),
        constraints=_source(constraints, "review_limits", point.point_id),
        plan=[], materials=materials,
    )
    # The shared prompt and request recorders already own exact rendered inputs.
    identity = scope.get("card_id", point.point_id)
    _record_review_event("standard_review_start", request, {
        "manifest_ref": prompt.manifest_ref, "scope": scope, "review_invocation_id": invocation,
    })

    def verify(state, wire):
        try:
            result = complete(wire, _state(state, prompt, prior, stage="complete", invocation=invocation),
                              _denials(request, state))
            return result if isinstance(result, Problem) else Completion(result)
        except ValidationError as exc:
            first = exc.errors(include_input=False, include_url=False)[0]
            return Problem(C.MODEL_OUTPUT_SCHEMA.value, first["msg"],
                           field=".".join(map(str, first["loc"])), retryable=True)
        except ValueError as exc:
            return Problem(C.MODEL_OUTPUT_REFERENCE.value, str(exc), retryable=True)

    authorize, verify_result = callbacks(registry)
    options = reviewer.model_options or ModelCallOptions(temperature=reviewer.config.temperature)
    standard = reviewer.config.standard
    status = StatusBar(standard.status_mode, allow_replace=standard.allow_status_replace,
        objective_ref=identity, invocation_id=invocation,
        facts=lambda state: {"point_id": point.point_id, "card_id": scope.get("card_id"),
                             "completed_card_ids": scope.get("completed_card_ids", []),
                             "successful_read_calls": sum(row.view["status"] in {"ok", "partial"} and
                                 row.call.name in {"reader", "reviewer_recheck"} for row in state.records)})
    limits = replace(limits, timeout_seconds=max(0, limits.timeout_seconds - (time.monotonic() - started)))
    result = await run_standard(client=reviewer._client(), registry=registry, scope=request,
        messages=[ChatMessage("system", rendered.system), ChatMessage("user", rendered.user)],
        expected_tools=prompt.tools, standard=standard, status=status,
        limits=limits, options=replace(options, response_format=None), authorize=authorize,
        verify_result=verify_result, verify_completion=verify, revalidate_history=revalidate_history)
    if result.status == "cancelled":
        raise asyncio.CancelledError
    if result.status != "completed":
        raise _Stopped(result.reason, _state(result.state, prompt, prior, stage="incomplete", invocation=invocation),
                       _denials(request, result.state))
    return result.value


def _failure(exc, request, stage):
    if not isinstance(exc, CodedFailure):
        return "technical_error", _review_exception_issue(exc, request, "reference")
    issue = make_failure(exc.code, scope=FailureScope(
        paper_id=request.subject_paper_id, point_id=request.novelty_point.point_id,
        card_id=request.cards[0].card_id if stage == "card" else None, node=f"reviewer.{stage}"),
        message="Standard Reviewer did not complete.")
    reason = "budget_exhausted" if failure_family(exc.code) == C.BUDGET_EXHAUSTED else "technical_error"
    return reason, issue


async def review_card(reviewer, request):
    request = _request(request)
    card, = request.cards
    invocation, binding = _invocation(request.novelty_point.point_id, "card/" + card.card_id, 1)
    with binding:
        return await _review_card(reviewer, _single(request, card), invocation)


async def _review_card(reviewer, request, invocation):
    card, = request.cards
    cfg = reviewer.config
    deadline = time.monotonic() + cfg.card_timeout_seconds
    tool = None
    try:
        reader = reviewer.tools.get("reader") if "reader" in reviewer.tools.names else None
        tool = CardReader(request, reader)
        ledger = tool.ledger
        registry, prompt = _bundle(reviewer, card=tool)
        materials = [_source(card.model_dump(mode="json"), "researcher", card.card_id, "proposal"),
                     _source(tool.catalog, "authorized_catalog", card.card_id, "external")]
        for item in request.evidence:
            if item.evidence_id in ledger.choices():
                materials.append(_source({"evidence_id": item.evidence_id, **tool.timing[item.evidence_id],
                    "artifact_id": item.artifact_id, "quote": item.quote}, "card_evidence", item.evidence_id,
                    "external", namespace=item.provenance.get("artifact_namespace", "research_reference"),
                    read_id=item.provenance.get("read_id")))

        def complete(wire, state, denials):
            draft = StandardCardDraft.model_validate(wire)
            bound = compile_support(request, ledger, draft.material_assessment, draft.material_evidence_ids,
                [item.model_dump() for item in draft.feature_judgments], draft.supplement_request)
            state["publication_timing"] = {eid: tool.timing[eid] for work in bound.highly_relevant_works
                                           for eid in work.evidence_ids}
            issues = [*tool.issues, *denials]
            cause = None
            if not any(item.relation != "unknown" for item in bound.feature_comparisons):
                cause = _unresolved_read(state)
            if cause:
                state["stage"] = "incomplete"
            review = ReviewerSupportReview(**bound.model_dump(), incomplete_reason=cause,
                status=ReviewStatus.INSUFFICIENT_EVIDENCE if cause else ReviewStatus.REVIEWED,
                support_status=draft.support_status, harness_state=state, review_evidence=list(ledger.evidence.values()),
                reader_observations=list(ledger.audits.values()), execution_issues=issues)
            return validate_review_references(review, request)

        result = await _run(reviewer, request, registry, prompt,
            LoopLimits(cfg.max_steps, cfg.max_tool_calls, max_read_chars=cfg.max_total_read_chars,
                       timeout_seconds=max(0, deadline - time.monotonic())),
            {"card_id": card.card_id, "work_ids": sorted({e.work_id for e in request.evidence})},
            materials, complete, invocation=invocation, revalidate_history=tool.history.check)
    except Exception as exc:
        if not cfg.fail_closed:
            raise
        reason, issue = _failure(exc, request, "card")
        result = ReviewerSupportReview(novelty_point_id=card.novelty_point_id,
            status=ReviewStatus.INSUFFICIENT_EVIDENCE, incomplete_reason=reason,
            support_reason="单卡核验未完成，保留实际取得的材料和执行原因。",
            harness_state=getattr(exc, "state", {"execution_mode": "standard", "stage": "incomplete"}),
            review_evidence=list(tool.ledger.evidence.values()) if tool else [],
            reader_observations=list(tool.ledger.audits.values()) if tool else [],
            execution_issues=[*(tool.issues if tool else []), *getattr(exc, "denials", ()), issue])
    phase = "single_card_result" if result.status is ReviewStatus.REVIEWED else "single_card_incomplete"
    _record_review_event(phase, request, {"review": result.model_dump(mode="json")})
    return result


def _completed(request, handoffs):
    """Recheck persisted judgments before exposing even their compact projection."""
    originals = {card.card_id: card for card in request.cards}
    cards = {}
    for row in handoffs:
        if row["status"] != "completed":
            continue
        cid, review = row["card_id"], row["review"]
        if not review or review["review_status"] != "reviewed" or not review["support_status"]:
            raise ValueError("standard summary requires completed single-card support judgments")
        validate_feature_grid(_single(request, originals[cid]), review["feature_comparisons"])
        by_work = {}
        for work in review["highly_relevant_works"]:
            wid, refs = work["work_id"], work["evidence_ids"]
            if wid in by_work or work["card_ids"] != [cid] or not refs or len(refs) != len(set(refs)):
                raise ValueError("expected a unique, cited Work bound to this card")
            by_work[wid] = set(refs)
        for item in review["feature_comparisons"]:
            refs = item["evidence_refs"]
            if len(set(refs)) != len(refs) or not set(refs) <= by_work.get(item["work_id"], set()):
                raise ValueError("feature citations must be retained in the bound Work")
        cards[cid] = row
    return cards


def _handoff_timing(rows, cards, verification, dates):
    """Verify dated handoffs and reconstruct historical handles from the same source."""
    timing = {}
    originals = {row["card_id"]: row for row in rows}
    for cid, card in cards.items():
        previous = originals[cid]["review"]["harness_state"].get("publication_timing")
        current = {}
        for handle in card["selected_evidence"]:
            eid = handle["evidence_id"]
            current[eid] = dates.evidence(verification.sources[eid])
            handle.update(current[eid])
        if previous is not None and previous != current:
            raise ValueError("publication facts changed since single-card verification")
        timing.update(current)
    return timing


def _check_verdict(draft, request, cards, adopted, unresolved, timing):
    if draft.status is not ReviewStatus.REVIEWED:
        return
    usable = [cid for cid in adopted if cards[cid]["review"]["support_status"] in {"usable", "partially_usable"}]
    grounded = [item for cid in usable for item in cards[cid]["review"]["feature_comparisons"]
                if item["relation"] != "unknown" and item["source_context"] != "unknown" and item["evidence_refs"]]
    if unresolved or not grounded:
        raise ValueError("unresolved conflicts or no attributed, usable comparison require insufficient_evidence")
    if draft.verdict and draft.verdict.value == "not_novel":
        # A disclosure attributed to another method cannot complete the author's own method.
        usable_rows = [item for item in draft.feature_comparisons if item.model_dump(mode="json") in grounded]
        supported = draft.model_copy(update={"feature_comparisons": usable_rows})
        if not has_earlier_coverage(supported, request.novelty_point, timing):
            raise ValueError("not_novel needs one earlier_year Work covering every feature with cited "
                             "author_method support. If publication order is unverified, retain the "
                             "technical comparison and report insufficient_evidence.")


def _adopt(request, rows, cards, verification, validated_ids, timing, wire, state, denials):
    selection = StandardPointDraft.model_validate(wire)
    adopted = selection.adopt
    discarded = [d.card_id for d in selection.discard]
    all_ids = adopted + discarded
    if len(set(all_ids)) != len(all_ids) or set(all_ids) != set(cards):
        raise ValueError("adopt and discard must partition all completed card_ids exactly once")
    narrative = selection.narrative
    draft = assemble_summary(request.novelty_point.point_id, cards, adopted, narrative)
    unresolved = conflicts(cards, adopted)
    selected = {h["evidence_id"]: timing[h["evidence_id"]] for cid in adopted for h in cards[cid]["selected_evidence"]}
    _check_verdict(draft, request, cards, adopted, unresolved, selected)
    if draft.status is ReviewStatus.INSUFFICIENT_EVIDENCE:
        if narrative.confidence is not None:
            return BoundProblem(C.MODEL_OUTPUT_REFERENCE.value, "insufficient_evidence requires null confidence",
                                field="narrative.confidence", allowed={"required_value": "JSON_null"}, retryable=True)
        if not (narrative.supplement_request or narrative.verdict_reason):
            return BoundProblem(C.MODEL_OUTPUT_REFERENCE.value, "explain why evidence is insufficient",
                                field="narrative", allowed={"explain_in": ["verdict_reason", "supplement_request"]},
                                retryable=True)
    state["publication_timing"] = selected
    state.update(adopted_card_ids=adopted, discarded_card_ids=discarded, conflicts=unresolved,
                 discard=[d.model_dump() for d in selection.discard],
                 rechecks=[{k: v for k, v in r.items() if k != "quotes"} for r in verification.records])
    cause = (_unresolved_read(state, _summary_incomplete_reason(rows))
             if draft.status is ReviewStatus.INSUFFICIENT_EVIDENCE else None)
    review = NoveltyPointReview(**draft.model_dump(), summary_harness_state=state, incomplete_reason=cause)
    review = _bind_summary_ledger(review, request, rows, validated_ids)
    review.execution_issues.extend(denials)
    review.summary_harness_state["comparison_origins"] = verification.validate(review, adopted_card_ids=adopted)
    return _validate_verdict_coverage(review, request)


async def summarize(reviewer, request, card_reviews, *, input_date=None, expected_manifest=None,
                    prior=None, expires_at=None, snapshot=None, source_root=None):
    request = _request(request)
    point_id = request.novelty_point.point_id
    invocation, binding = _invocation(point_id, "summary/" + point_id, 2 if prior else 1)
    with binding:
        return await _summarize(reviewer, request, card_reviews, invocation, input_date=input_date,
                                expected_manifest=expected_manifest, prior=prior or {}, expires_at=expires_at,
                                snapshot=snapshot, source_root=source_root)


async def _summarize(reviewer, request, card_reviews, invocation, *, input_date, expected_manifest,
                     prior, expires_at, snapshot, source_root):
    cfg = reviewer.config
    deadline = time.monotonic() + min(cfg.summary_timeout_seconds,
        expires_at - time.time() if expires_at is not None else cfg.summary_timeout_seconds)
    try:
        if (len(card_reviews) != len(request.cards)
                or {r["card_id"] for r in card_reviews} != {c.card_id for c in request.cards}
                or any(r.get("status") not in {"completed", "failed"} for r in card_reviews)):
            raise ValueError("expected one terminal row per requested card")
        rows, validated_ids = _compact_summary_rows(request, card_reviews)
        handoffs = _summary_model_rows(rows)
        cards = _completed(request, handoffs)
        if not cards:
            cause = _summary_incomplete_reason(rows)
            _record_review_event("summary_skipped", request, {"reason": "all_card_reviews_incomplete"})
            result = _insufficient_review(request.novelty_point.point_id, "没有完成核验的单卡，未调用点级模型。",
                                          cause=cause)
            return _bind_summary_ledger(result, request, rows, validated_ids)
        verification = SummaryVerification(request, rows, max_chars=cfg.summary_max_recheck_chars,
                                            max_requests=cfg.summary_max_rechecks)
        reader = reviewer.tools.get("reader") if "reader" in reviewer.tools.names else None
        dates = ReviewDates.for_request(request, reader, snapshot=snapshot)
        timing = _handoff_timing(rows, cards, verification, dates)
        registry, prompt = _bundle(reviewer, verification=verification, timing=timing, expected_manifest=expected_manifest)
        materials = [_source(h, "reviewer_card", cid, "proposal", via=("card_handoff",))
                     for cid, h in cards.items()]
        scope = {"point_id": request.novelty_point.point_id, "completed_card_ids": list(cards),
                 "incomplete_card_ids": [h["card_id"] for h in handoffs if h["status"] != "completed"],
                 "today": input_date or cfg.summary_input_date or datetime.now(timezone.utc).date().isoformat()}
        counts = prior.get("tool_counts", {})
        limits = LoopLimits(cfg.summary_max_calls - prior.get("model_calls_used", 0),
            cfg.max_tool_calls - sum(counts.values()),
            per_tool_limits={"reviewer_recheck": cfg.summary_max_rechecks - counts.get("reviewer_recheck", 0)},
            max_read_chars=cfg.summary_max_recheck_chars - prior.get("read_chars", 0),
            timeout_seconds=max(0, deadline - time.monotonic()))
        review = await _run(reviewer, request, registry, prompt, limits, scope, materials,
            lambda wire, state, denied: _adopt(request, rows, cards, verification, validated_ids, timing, wire, state, denied),
            prior=prior, invocation=invocation,
            revalidate_history=summary_history(request, reader, dates, cards, verification, source_root))
        _record_review_event("summary_result", request, {"rows": rows, "review": review.model_dump(mode="json"),
            "harness_state": review.summary_harness_state, "targeted_verifications": verification.records})
        return review
    except Exception as exc:
        if not cfg.fail_closed:
            raise
        reason, issue = _failure(exc, request, "summary")
        _record_review_event("summary_fallback_returned", request, {"reason": reason, "error_type": type(exc).__name__})
        failure = _insufficient_review(request.novelty_point.point_id, "点级核验未完成，保留单卡结果。", cause=reason)
        if isinstance(exc, _Stopped):
            failure = _bind_summary_ledger(failure, request, rows, validated_ids)
        return failure.model_copy(update={
            "execution_issues": [*failure.execution_issues, *getattr(exc, "denials", ()), issue],
            "summary_harness_state": getattr(exc, "state", {}),
        })
