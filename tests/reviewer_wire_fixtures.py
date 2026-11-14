"""Translate domain test fixtures into selections from the actual model request.

Production does not accept domain-ID output. These helpers let older semantic
fixtures exercise the new wire boundary without changing their expected facts.
"""
from copy import deepcopy
import json
from dataclasses import replace

FIELD_NAMES = {"evidence_id": "evidence_choice", "evidence_ids": "evidence_choices",
    "evidence_refs": "evidence_selections", "work_id": "work_choice",
    "card_id": "card_choice", "card_ids": "card_choices", "origin_card_id": "origin_card_choice"}


def translate(value, original, projected):
    mapping = {}

    def bind(a, b):
        if isinstance(a, list) and isinstance(b, list):
            for left, right in zip(a, b):
                bind(left, right)
        elif isinstance(a, dict) and isinstance(b, dict):
            for field, item in a.items():
                target = FIELD_NAMES.get(field, field)
                if target not in b:
                    continue
                if field in FIELD_NAMES:
                    left = item if isinstance(item, list) else [item]
                    right = b[target] if isinstance(b[target], list) else [b[target]]
                    mapping.update(zip(left, right))
                else:
                    bind(item, b[target])
    bind(original, projected)

    def encode(item):
        if isinstance(item, list):
            return [encode(v) for v in item]
        if not isinstance(item, dict):
            return item
        return {FIELD_NAMES.get(k, k): ([mapping.get(v, "invalid_option") for v in val]
                if isinstance(val, list) else mapping.get(val, "invalid_option"))
                if k in FIELD_NAMES else encode(val) for k, val in item.items()}
    result = encode(value)
    return result


def summary_menu_response(messages):
    """Legacy semantic fixtures adopt all cards; dedicated wire tests choose explicitly."""
    from backend.env import ModelResponse
    if not any((m.content or "").startswith('{"summary_state":') for m in messages):
        return None
    menu = json.loads(messages[-1].content.split("\n")[1])
    if menu:
        return ModelResponse(content=json.dumps({"option_id": next(iter(menu))}))
    return None


def summary_response(client, response, messages):
    # Compatibility is confined to test fixtures. Production accepts narrative only.
    if any((m.content or "").startswith('{"summary_state":') for m in messages):
        client.summary_narrative_fixture = True
    if not getattr(client, "summary_narrative_fixture", False) or response.content is None:
        return response
    try:
        value = json.loads(response.content)
    except ValueError:
        return response
    if isinstance(value, dict):
        value = {k: v for k, v in value.items() if k not in
                 {"novelty_point_id", "feature_comparisons", "highly_relevant_works"}}
    return replace(response, content=json.dumps(value))
