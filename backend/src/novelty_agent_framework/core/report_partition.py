"""Prepare point-local narrative input and size the rendered wire projection."""
from backend.env import ModelContextAdmissionError


def estimate_report_input(messages, schema):
    # UTF-8 accounts for Chinese, mathematical notation and mixed-language IDs.
    # Live context admission still uses the provider's policy and tokenizer.
    size = sum(len(message.content.encode("utf-8")) for message in messages)
    size += len(schema.encode("utf-8"))
    return (size + 2) // 3 + 32


def is_context_overflow(error):
    if isinstance(error, ModelContextAdmissionError):
        admission = error.admission
        used, cap = admission.get("input_tokens"), admission.get("input_budget")
        if type(used) is int and type(cap) is int:
            return error.code == "CONTEXT_LIMIT_EXCEEDED" and used > cap
        return error.code == "CONTEXT_LIMIT_EXCEEDED"
    return error.failure_reason == "model.context_limit"


def point_inputs(payload):
    """Keep shared context and scope point-owned records by their explicit IDs."""
    for point in payload["brief"]["novelty_points"]:
        point_id = point["point_id"]
        part = {**payload, "brief": {**payload["brief"], "novelty_points": [point]},
                # The workflow binds the complete rejection ledger after merging.
                "rejected_evidence": []}
        for key in ("evidence", "novelty_reviews", "insufficient_final_evidence_points"):
            part[key] = [row for row in payload[key] if row["novelty_point_id"] == point_id]
        yield point_id, part
