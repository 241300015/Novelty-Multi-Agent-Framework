"""Normalize provider usage payloads and calculate model-call cost in RMB."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from datetime import datetime, time
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Mapping
from zoneinfo import ZoneInfo


DEFAULT_PRICING_PATH = (
    Path(__file__).resolve().parents[1] / "config" / "llm_pricing.json"
)


@dataclass(frozen=True)
class TokenRates:
    name: str
    input: Decimal
    cached_input: Decimal
    output: Decimal

    def charge_units(self, inputs: int, outputs: int, cached: int) -> Decimal:
        """Keep exact catalog units until display or comparison against a scaled cap."""
        return (inputs - cached) * self.input + cached * self.cached_input + outputs * self.output

    def upper_units(self, inputs: int, outputs: int) -> Decimal:
        return inputs * max(self.input, self.cached_input) + outputs * self.output


@dataclass(frozen=True)
class LlmPricingCatalog:
    currency: str
    unit_tokens: int
    timezone_name: str
    models: Mapping[str, Any]
    source_path: Path
    source_sha256: str | None = None

    @classmethod
    def load(cls, path: str | Path = DEFAULT_PRICING_PATH) -> "LlmPricingCatalog":
        resolved = Path(path)
        data = resolved.read_bytes()
        raw = json.loads(data.decode("utf-8"), parse_float=Decimal)
        if not isinstance(raw, Mapping):
            raise ValueError("LLM pricing catalog must be an object")
        currency = raw.get("currency")
        unit_tokens = raw.get("unit_tokens")
        timezone_name = raw.get("timezone")
        models = raw.get("models")
        if currency != "RMB":
            raise ValueError("LLM pricing currency must be RMB")
        if (
            not isinstance(unit_tokens, int)
            or isinstance(unit_tokens, bool)
            or unit_tokens < 1
        ):
            raise ValueError("LLM pricing unit_tokens must be a positive integer")
        if not isinstance(timezone_name, str) or not timezone_name:
            raise ValueError("LLM pricing timezone must be a non-empty string")
        ZoneInfo(timezone_name)
        if not isinstance(models, Mapping):
            raise ValueError("LLM pricing models must be an object")
        return cls(currency, unit_tokens, timezone_name, models, resolved, hashlib.sha256(data).hexdigest())

    def calculate(
        self,
        model: str,
        usage: Mapping[str, Any] | None,
        *,
        occurred_at: datetime,
    ) -> dict[str, Any]:
        tokens = normalize_usage(usage)
        result: dict[str, Any] = {
            "status": "USAGE_UNAVAILABLE" if not tokens["available"] else "UNPRICED",
            "currency": self.currency,
            "amount": None,
            "unit_tokens": self.unit_tokens,
            "rate_name": None,
            "rates_per_unit": None,
            "pricing_table": str(self.source_path),
        }
        if not tokens["available"]:
            return {"tokens": tokens, "billing": result}
        if not tokens["billable_breakdown_available"]:
            result["status"] = "USAGE_INCOMPLETE"
            return {"tokens": tokens, "billing": result}

        rates = self.rates_at(model, occurred_at)
        if rates is None:
            return {"tokens": tokens, "billing": result}
        cached = min(tokens["cached_input_tokens"], tokens["input_tokens"])
        amount = rates.charge_units(tokens["input_tokens"], tokens["output_tokens"], cached) / self.unit_tokens
        result.update(
            status="FREE" if amount == 0 else "PRICED",
            amount=float(amount),
            rate_name=rates.name,
            rates_per_unit={
                "input": float(rates.input),
                "cached_input": float(rates.cached_input),
                "output": float(rates.output),
            },
        )
        return {"tokens": tokens, "billing": result}

    def rates_at(self, model: str, occurred_at: datetime) -> TokenRates | None:
        rates, name = self._select_rates(self.models.get(model), occurred_at)
        if rates is None or name is None:
            return None
        inputs = _decimal_rate(rates, "input")
        cached = _decimal_rate(rates, "cached_input", default=inputs)
        outputs = _decimal_rate(rates, "output")
        if inputs is None or cached is None or outputs is None:
            return None
        return TokenRates(name, inputs, cached, outputs)

    def _select_rates(
        self, entry: Any, occurred_at: datetime
    ) -> tuple[Mapping[str, Any] | None, str | None]:
        if not isinstance(entry, Mapping):
            return None, None
        local_time = occurred_at.astimezone(ZoneInfo(self.timezone_name)).time()
        overrides = entry.get("time_overrides", [])
        if isinstance(overrides, list):
            for override in overrides:
                if not isinstance(override, Mapping):
                    continue
                if _time_in_range(
                    local_time, override.get("start"), override.get("end")
                ):
                    return override, str(override.get("name") or "time_override")
        rates = entry.get("default")
        return (rates, "default") if isinstance(rates, Mapping) else (None, None)


def normalize_usage(usage: Mapping[str, Any] | None) -> dict[str, Any]:
    raw = usage if isinstance(usage, Mapping) else {}
    input_tokens = _token_count(raw.get("prompt_tokens", raw.get("input_tokens")))
    output_tokens = _token_count(
        raw.get("completion_tokens", raw.get("output_tokens"))
    )
    total_tokens = _token_count(raw.get("total_tokens"))
    prompt_details = raw.get(
        "prompt_tokens_details", raw.get("input_tokens_details", {})
    )
    completion_details = raw.get(
        "completion_tokens_details", raw.get("output_tokens_details", {})
    )
    cached_tokens = _detail_token_count(prompt_details, "cached_tokens")
    reasoning_tokens = _detail_token_count(completion_details, "reasoning_tokens")
    available = (
        input_tokens is not None
        or output_tokens is not None
        or total_tokens is not None
    )
    billable_breakdown_available = (
        input_tokens is not None and output_tokens is not None
    )
    input_tokens = input_tokens or 0
    output_tokens = output_tokens or 0
    return {
        "available": available,
        "billable_breakdown_available": billable_breakdown_available,
        "input_tokens": input_tokens,
        "cached_input_tokens": cached_tokens,
        "output_tokens": output_tokens,
        "reasoning_tokens": reasoning_tokens,
        "total_tokens": (
            total_tokens if total_tokens is not None else input_tokens + output_tokens
        ),
    }


def _token_count(value: Any) -> int | None:
    return (
        value
        if isinstance(value, int) and not isinstance(value, bool) and value >= 0
        else None
    )


def _detail_token_count(value: Any, key: str) -> int:
    if not isinstance(value, Mapping):
        return 0
    return _token_count(value.get(key)) or 0


def _decimal_rate(
    rates: Mapping[str, Any], key: str, *, default: Decimal | None = None
) -> Decimal | None:
    value = rates.get(key)
    if value is None:
        return default
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError):
        return None
    return result if result.is_finite() and result >= 0 else None


def _time_in_range(current: time, start_value: Any, end_value: Any) -> bool:
    if not isinstance(start_value, str) or not isinstance(end_value, str):
        return False
    try:
        start = time.fromisoformat(start_value)
        end = time.fromisoformat(end_value)
    except ValueError:
        return False
    if start <= end:
        return start <= current < end
    return current >= start or current < end


__all__ = ["DEFAULT_PRICING_PATH", "LlmPricingCatalog", "normalize_usage"]
