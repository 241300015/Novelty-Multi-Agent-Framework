"""Fit the standard narrative by point without shortening any point's evidence."""

from collections import Counter
from uuid import uuid4

from backend.env import ChatMessage, ModelCallBudgetExceeded
from backend.env.chat_history import ChatHistory
from ..response_language import with_chinese_explanations
from ..schemas import ReportNarrativeDraft
from .coordinator_standard import render_report
from .report_binding import validate_report_draft
from .runtime_artifacts import current_runtime_artifacts
from .standard_compression import prepare_report, smaller_after_refusal
from .standard_single import invocation
from .trajectory import payload_fingerprint


class PartitionedReportDraft(ReportNarrativeDraft):
    """Internal assembly result. Each reply already satisfied its own prose limits.

    Keep point-local prose separate from whole-report limitations. As with a
    single draft, publication uses only the traceable limitations from binding.
    """

    point_limitations: dict[str, list[str]]


def input_overflow(admission):
    used, budget = admission.get("input_tokens"), admission.get("input_budget")
    output, limit = admission.get("output_tokens_reserved"), admission.get("output_limit")
    return (
        admission.get("decision") == "reject" and admission.get("code") == "CONTEXT_LIMIT_EXCEEDED"
        and type(used) is int and type(budget) is int and used > budget > 0
        and (limit is None or (type(output) is int and output <= limit))
    )


def point_inputs(payload):
    """Preserve shared constraints. Partition all point-owned inputs by validated ID."""
    brief = payload["brief"]
    points = brief["novelty_points"]
    ids = [p["point_id"] for p in points]
    if not 2 <= len(ids) <= 32 or len(set(ids)) != len(ids):
        raise ValueError("split reports require unique points within the draft limit")
    if Counter(r["novelty_point_id"] for r in payload["novelty_reviews"]) != Counter(ids):
        raise ValueError("each report point needs exactly one review")
    cards = [c["card_id"] for c in payload["evidence"]]
    if len(set(cards)) != len(cards):
        raise ValueError("ambiguous report card")
    fields = ("novelty_reviews", "evidence", "insufficient_final_evidence_points")
    groups = [brief["research_tasks"], *(payload[k] for k in fields)]
    if any(row["novelty_point_id"] not in ids for group in groups for row in group):
        raise ValueError("cannot partition a report with data outside its points")

    def select(rows, point):
        return [row for row in rows if row["novelty_point_id"] == point]

    for point in points:
        pid = point["point_id"]
        yield pid, {
            **payload,
            "brief": {**brief, "novelty_points": [point], "research_tasks": select(brief["research_tasks"], pid)},
            **{k: select(payload[k], pid) for k in fields},
        }


def require_calls(count):
    """Avoid a known dead end. The dispatch lock still enforces the actual budget."""
    runtime = current_runtime_artifacts()
    if not runtime:
        return
    calls = runtime.budget_snapshot()["model_calls"]
    if calls["remaining"] < count:
        code = "model_call_budget_exhausted"
        runtime.record_event(
            "model.denied", {"purpose": "report_partition", "model_calls": calls},
            code=code, metrics={"remaining": calls["remaining"], "required": count},
        )
        raise ModelCallBudgetExceeded(code)


def split_report(client, prompts, standard, submit, options, payload, points, reviews, cards, admission, *, refusal=None):
    """Preflight all partitions, generate sequentially and revalidate the entire draft."""
    runtime = current_runtime_artifacts()
    batch = uuid4().hex
    if runtime:
        runtime.record_event("report.partition", {
            "batch": batch, "point_ids": [p.point_id for p in points],
            "trigger": "provider_refusal" if refusal else "local_admission",
            "refused_sha256": refusal.wire_hash if refusal else None,
            "input_sha256": payload_fingerprint(payload),
            "input_tokens": admission["input_tokens"], "input_budget": admission["input_budget"],
        })
    require_calls(len(points))
    ready = []
    for pid, part in point_inputs(payload):
        rendered = render_report(prompts, part, single_point=True)
        messages = [
            ChatMessage(role="system", content=with_chinese_explanations(rendered.system)),
            ChatMessage(role="user", content=rendered.user),
        ]
        with invocation(point_id=pid), ChatHistory().activate():
            prepared = prepare_report(client, messages, options, standard, required=True, purpose="report_point")
            if refusal is not None:
                prepared = smaller_after_refusal(prepared, refusal)
        ready.append((pid, messages, prepared))

    conclusions, limitations = [], {}
    for index, (pid, messages, prepared) in enumerate(ready):
        with invocation(point_id=pid):
            draft = submit(
                messages, options,
                [p for p in points if p.point_id == pid],
                [r for r in reviews if r.novelty_point_id == pid],
                [c for c in cards if c.novelty_point_id == pid],
                client=client, prepared=prepared, remaining_points=len(ready) - index,
            )
            conclusions.extend(draft.conclusions)
            limitations[pid] = list(draft.limitations)
            if runtime:
                runtime.record_event("report.point_drafted", {
                    "batch": batch, "point_id": pid, "first_request_sha256": prepared.wire_hash,
                    "draft_sha256": payload_fingerprint(draft.model_dump(mode="json")),
                })

    combined = PartitionedReportDraft(conclusions=conclusions, point_limitations=limitations)
    validate_report_draft(combined, novelty_reviews=reviews, novelty_points=points, evidence_cards=cards)
    if runtime:
        runtime.record_event("report.partition_merged", {
            "batch": batch, "draft_sha256": payload_fingerprint(combined.model_dump(mode="json")),
        })
    return combined
