"""Model usage under the runtime manager's dispatch lock.

A request holds its measured input bound and maximum output until the worker
proves non-dispatch or the provider reports consumption. The price book gives a
project cost estimate in RMB. It cannot certify the provider's invoice.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from decimal import Decimal

from backend.env import ModelCallBudgetExceeded, ModelCallEvent

from ..diagnostics.llm_usage import LlmPricingCatalog, TokenRates, normalize_usage


@dataclass
class _Charge:
    inputs: int
    outputs: int
    rates: TokenRates | None
    tokens: int
    units: Decimal
    status: str = "held"


class ModelAllowance:
    """One entry per transport attempt. Cancellation alone cannot release it."""

    def __init__(self, tokens: int | None, cost: Decimal | None, pricing: LlmPricingCatalog | None):
        self.tokens = tokens
        self.cost = cost
        self.pricing = pricing
        self.unit = pricing.unit_tokens if pricing else 1
        self.charges: dict[str, _Charge] = {}
        self.blocked = False

    @property
    def enabled(self) -> bool:
        return self.tokens is not None or self.cost is not None

    def _totals(self) -> tuple[int, Decimal]:
        return (sum(c.tokens for c in self.charges.values()),
                sum((c.units for c in self.charges.values()), Decimal(0)))

    def publication_pending(self) -> set[str]:
        # A reservation protects later admission. Only reconciled usage can
        # establish that a completed run respected every configured dimension.
        pending = {f"model_usage/{key}" for key, charge in self.charges.items()
                   if charge.status in {"held", "partial", "inconsistent"}}
        if self.blocked:
            pending.add("budget/model_usage_bound_invalid")
        return pending

    def snapshot(self) -> dict:
        if not self.enabled:
            return {}
        tokens, units = self._totals()
        result = {"model_usage_blocked": self.blocked,
                  "model_usage_unsettled": sum(c.status in {"held", "partial"} for c in self.charges.values())}
        if self.tokens is not None:
            result["model_tokens"] = dict(used=tokens, limit=self.tokens, remaining=max(0, self.tokens - tokens))
        if self.cost is not None:
            result["model_cost_rmb"] = dict(
                used=str(units / self.unit), limit=str(self.cost),
                remaining=str(max(Decimal(0), self.cost * self.unit - units) / self.unit),
            )
        return result

    def _reserve(self, event: ModelCallEvent) -> None:
        if self.blocked:
            raise ModelCallBudgetExceeded("model_usage_bound_invalid")
        info = event.details
        inputs, outputs = info.get("input_tokens"), info.get("output_tokens_reserved")
        if (not event.call_id or event.call_id in self.charges
                or type(inputs) is not int or inputs < 0 or type(outputs) is not int or outputs < 1
                or not (info.get("exact") is True or (
                    info.get("measurement") == "estimate" and info.get("input_upper_bound") == inputs))):
            raise ModelCallBudgetExceeded("model_usage_bound_required")
        tokens, units = self._totals()
        if self.tokens is not None and tokens + inputs + outputs > self.tokens:
            raise ModelCallBudgetExceeded("run_model_tokens_exhausted")
        rates = None
        reserve = Decimal(0)
        if self.cost is not None:
            rates = self.pricing.rates_at(event.model, event.started_at) if self.pricing else None
            if rates is None:
                raise ModelCallBudgetExceeded("model_price_unavailable")
            reserve = rates.upper_units(inputs, outputs)
            if units + reserve > self.cost * self.unit:
                raise ModelCallBudgetExceeded("run_model_cost_exhausted")
        self.charges[event.call_id] = _Charge(inputs, outputs, rates, inputs + outputs, reserve)

    def _settle(self, charge: _Charge, usage: Mapping) -> None:
        # Reasoning and cached tokens are subsets. Never add them to the total.
        normalized = normalize_usage(usage)
        total = usage.get("total_tokens")
        has_total = type(total) is int and total >= 0
        complete = normalized["billable_breakdown_available"]
        inputs = normalized["input_tokens"]
        outputs = normalized["output_tokens"]
        cached = normalized["cached_input_tokens"]
        count = inputs + outputs
        if (inputs > charge.inputs or outputs > charge.outputs
                or (complete and (cached > inputs or normalized["reasoning_tokens"] > outputs))
                or (has_total and (total > charge.inputs + charge.outputs or total < count
                                   or (complete and total != count)))):
            self.blocked = True
            charge.tokens = max(charge.tokens, count, total if has_total else 0)
            if charge.rates:
                charge.units = max(charge.units, charge.rates.upper_units(inputs, outputs))
            charge.status = "inconsistent"
            return
        if not complete:
            if has_total and charge.status != "settled":
                charge.tokens = total
                charge.status = "partial" if charge.rates else "settled"
            return
        charge.tokens = count
        if charge.rates:
            details = usage.get("prompt_tokens_details", usage.get("input_tokens_details"))
            if (not isinstance(details, Mapping) or type(details.get("cached_tokens")) is not int
                    or details["cached_tokens"] < 0):
                charge.units = charge.rates.upper_units(inputs, outputs)
            else:
                charge.units = charge.rates.charge_units(inputs, outputs, cached)
        charge.status = "settled"

    def observe(self, event: ModelCallEvent) -> dict | None:
        if not self.enabled:
            return None
        if event.phase == "CONTEXT_ADMISSION" and event.details.get("decision") == "allow":
            self._reserve(event)
        else:
            charge = self.charges.get(event.call_id)
            if event.phase == "TRANSPORT_INVOKED" and (self.blocked or not charge or charge.status != "held"):
                raise ModelCallBudgetExceeded("model_usage_reservation_required")
            if charge is None or charge.status in {"released", "inconsistent"}:
                return None
            usage = event.provider_usage if event.response is None else event.response.usage
            previous = charge.status, charge.tokens, charge.units
            if isinstance(usage, Mapping) and usage:
                self._settle(charge, usage)
            elif (event.phase in {"COMPLETE", "CANCELLED"} and event.details.get("transport_invoked") is False
                  and charge.status == "held"):
                charge.tokens, charge.units, charge.status = 0, Decimal(0), "released"
            if previous == (charge.status, charge.tokens, charge.units):
                return None
        charge = self.charges[event.call_id]
        return {"status": charge.status, "input_bound": charge.inputs, "output_bound": charge.outputs,
                "tokens": charge.tokens, "cost_rmb": str(charge.units / self.unit) if charge.rates else None,
                "pricing_sha256": self.pricing.source_sha256 if charge.rates else None,
                "rate_name": charge.rates.name if charge.rates else None, "run": self.snapshot()}
