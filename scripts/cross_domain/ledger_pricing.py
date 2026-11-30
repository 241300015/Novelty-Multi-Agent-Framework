"""Frozen experiment-only estimates for provider-reported token use."""

from collections.abc import Mapping
from decimal import Decimal
from typing import Any

SOURCE = "https://developers.openai.com/api/docs/models/gpt-6-luna"
LUNA_MODEL = "gpt-6-luna"
RATES = {
    "input": Decimal("0.10"),
    "cache_read": Decimal("0.01"),
    "cache_write": Decimal("0.125"),
    "output": Decimal("0.50"),
}
LONG_CONTEXT_ABOVE = 272_000
USD_TO_CNY_SCENARIO = Decimal("7.2")
TIERS = {
    "default": Decimal("1"),
    "standard": Decimal("1"),
    "flex": Decimal("0.5"),
    "batch": Decimal("0.5"),
    "priority": Decimal("2"),
    "fast": Decimal("2"),
}


def token_int(value: Any) -> int | None:
    return value if type(value) is int and value >= 0 else None


def token_parts(usage: Mapping[str, Any]) -> dict[str, int | None]:
    prompt_details = usage.get("prompt_tokens_details", usage.get("input_tokens_details", {}))
    output_details = usage.get("completion_tokens_details", usage.get("output_tokens_details", {}))
    prompt_details = prompt_details if isinstance(prompt_details, Mapping) else {}
    output_details = output_details if isinstance(output_details, Mapping) else {}
    return {
        "input_tokens": token_int(usage.get("prompt_tokens", usage.get("input_tokens"))),
        "output_tokens": token_int(usage.get("completion_tokens", usage.get("output_tokens"))),
        "total_tokens": token_int(usage.get("total_tokens")),
        "cached_input_tokens": token_int(prompt_details.get(
            "cached_tokens", usage.get("cache_read_input_tokens"))),
        "cache_write_input_tokens": token_int(prompt_details.get(
            "cache_write_tokens", prompt_details.get("cache_creation_input_tokens",
                usage.get("cache_write_input_tokens", usage.get("cache_creation_input_tokens"))))),
        "reasoning_tokens": token_int(output_details.get("reasoning_tokens")),
    }


def estimate_usage(row: Mapping[str, Any]) -> dict[str, Any]:
    result: dict[str, Any] = {
        "reserved_charge": None,
        "usage_estimated_charge": None,
        "usage_estimated_charge_cny": None,
        "actual_bill": None,
        "cost_currency": None,
        "price_source": None,
        "pricing_basis": "not_dispatched",
    }
    if not row["transport_invoked"]:
        return result
    if row["experiment_phase"] == "P3":
        result["pricing_basis"] = "local_compute_unpriced"
        return result
    result.update(cost_currency="USD", price_source=SOURCE)
    input_tokens = row["input_tokens"]
    output_tokens = row["output_tokens"]
    if input_tokens is None or output_tokens is None:
        result["pricing_basis"] = "provider_usage_missing_or_incomplete"
        return result
    response_model = row.get("response_model")
    if response_model and response_model != LUNA_MODEL and not response_model.startswith(LUNA_MODEL + "-"):
        result["pricing_basis"] = "unexpected_response_model_price_unverified"
        return result
    tier = row.get("response_service_tier") or row.get("requested_service_tier") or "default"
    multiplier = TIERS.get(tier)
    if multiplier is None:
        result["pricing_basis"] = "service_tier_price_unverified"
        return result
    cache_read = row["cached_input_tokens"]
    cache_write = row["cache_write_input_tokens"]
    ordinary = input_tokens - (cache_read or 0) - (cache_write or 0)
    if ordinary < 0:
        result["pricing_basis"] = "provider_cache_breakdown_inconsistent"
        return result
    in_multiplier = Decimal("2") if input_tokens > LONG_CONTEXT_ABOVE else Decimal("1")
    out_multiplier = Decimal("1.5") if input_tokens > LONG_CONTEXT_ABOVE else Decimal("1")
    input_cost = (ordinary * RATES["input"] + (cache_read or 0) * RATES["cache_read"]
                  + (cache_write or 0) * RATES["cache_write"])
    cost = (input_cost * in_multiplier + output_tokens * RATES["output"] * out_multiplier) * multiplier
    cost /= 1_000_000
    result.update(
        usage_estimated_charge=float(cost),
        usage_estimated_charge_cny=float(cost * USD_TO_CNY_SCENARIO),
        pricing_basis=("provider_token_breakdown" if cache_read is not None and cache_write is not None
                       else "unclassified_input_priced_as_standard_input"),
        pricing_tier=tier,
        pricing_tier_source=("provider" if row.get("response_service_tier") else "requested_or_default"),
        long_context=input_tokens > LONG_CONTEXT_ABOVE,
        standard_input_tokens_assumed=ordinary,
    )
    return result
