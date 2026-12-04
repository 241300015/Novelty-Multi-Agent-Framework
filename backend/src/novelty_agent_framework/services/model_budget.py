"""Web model dispatch ledger. Only proven pre-dispatch denials release a reserve."""

from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime
from decimal import Decimal
from pathlib import Path
from threading import RLock

from backend.env import ModelCallBudgetExceeded, ModelCallEvent
from novelty_agent_framework.diagnostics.llm_usage import LlmPricingCatalog


class RunModelBudget:
    def __init__(self, path: Path, *, cap_rmb: Decimal, max_attempts: int | None,
                 pricing: LlmPricingCatalog | None = None, resume: bool = False) -> None:
        if cap_rmb <= 0 or (max_attempts is not None and max_attempts < 1):
            raise ValueError("model budget caps must be positive")
        self.path = path
        self.cap_rmb = cap_rmb
        self.max_attempts = max_attempts
        self.pricing = pricing or LlmPricingCatalog.load()
        self._lock = RLock()
        # Exact live reserves. A restart cannot prove that an earlier request
        # was never dispatched, so prior unknown charges remain reserved.
        self._pending: dict[str, Decimal] = {}
        self._not_dispatched: list[dict] = []
        if resume:
            existing = json.loads(path.read_text())
            if (Decimal(str(existing["cap_rmb"])) != cap_rmb
                    or existing["max_attempts"] != max_attempts):
                raise ValueError("existing run budget caps do not match")
            self._attempts = {
                f"prior-{index}": entry
                for index, entry in enumerate(existing["attempts"])
            }
            self._not_dispatched = list(existing.get("not_dispatched", []))
            self._reserved = Decimal(str(existing["reserved_total_rmb"]))
            if self._reserved < sum(
                (Decimal(str(entry["reserved_rmb"])) for entry in self._attempts.values()),
                Decimal(0),
            ):
                raise ValueError("existing run budget reserve is inconsistent")
        else:
            if path.exists():
                raise FileExistsError(f"run budget ledger already exists: {path}")
            self._attempts = {}
            self._reserved = Decimal(0)
            self._write()

    def __call__(self, event: ModelCallEvent) -> None:
        if event.phase not in {"START", "NOT_DISPATCHED", "RESPONSE_PARSED", "COMPLETE", "CANCELLED"}:
            return
        with self._lock:
            if event.phase == "START":
                self._reserve(event)
                return
            entry = self._attempts.get(event.call_id)
            if entry is None:
                return
            if event.phase == "NOT_DISPATCHED":
                self._release(event, entry)
                return
            if event.phase == "CANCELLED":
                # The transport may still return, or may already have finished.
                if entry["status"] == "reserved_billing_unknown":
                    entry["status"] = "cancelled_transport_outcome_unknown"
            else:
                self._pending.pop(event.call_id, None)
                self._record_outcome(event, entry)
            self._write()

    def _reserve(self, event: ModelCallEvent) -> None:
        if event.call_id in self._attempts:
            raise ModelCallBudgetExceeded("duplicate model reservation")
        payload = event.request_payload
        max_output = (payload.get("max_completion_tokens", payload.get("max_tokens"))
                      if isinstance(payload, dict) else None)
        if type(max_output) is not int or max_output < 1:
            raise ModelCallBudgetExceeded("run budget requires a bounded output token limit")
        rates, _ = self.pricing._select_rates(self.pricing.models.get(event.model), event.started_at)
        if rates is None:
            raise ModelCallBudgetExceeded("run budget has no price for this model")
        body = json.dumps(payload, ensure_ascii=False).encode()
        # UTF-8 byte count is a conservative input-token estimate for this model family.
        reserve = (Decimal(len(body)) * Decimal(str(rates["input"]))
                   + Decimal(max_output) * Decimal(str(rates["output"]))) \
                  / Decimal(self.pricing.unit_tokens)
        if ((self.max_attempts is not None and len(self._attempts) >= self.max_attempts)
                or self._reserved + reserve > self.cap_rmb):
            raise ModelCallBudgetExceeded("run model budget exhausted before dispatch")
        self._attempts[event.call_id] = {
            "attempt": len(self._attempts) + len(self._not_dispatched) + 1,
            "client_call_id": event.call_id,
            "operation_id": event.operation_id,
            "attempt_number": event.attempt_number,
            "model": event.model,
            "payload_sha256": hashlib.sha256(body).hexdigest(),
            "request_bytes": len(body),
            "max_output_tokens": max_output,
            "reserved_rmb": float(reserve),
            "started_at": event.started_at.isoformat(),
            "status": "reserved_billing_unknown",
            "actual_bill_rmb": None,
        }
        self._reserved += reserve
        try:
            self._write()
        except OSError:
            self._reserved -= reserve
            del self._attempts[event.call_id]
            raise
        self._pending[event.call_id] = reserve

    def _release(self, event: ModelCallEvent, entry: dict) -> None:
        reserve = self._pending.get(event.call_id)
        if reserve is None:
            return
        self._not_dispatched.append({
            **entry, "status": "not_dispatched", "error_type": type(event.error).__name__,
            "released_rmb": float(reserve), "reserved_rmb": 0,
        })
        del self._attempts[event.call_id]
        self._reserved -= reserve
        try:
            self._write()
        except OSError:
            self._reserved += reserve
            self._attempts[event.call_id] = entry
            self._not_dispatched.pop()
            raise
        del self._pending[event.call_id]

    def _record_outcome(self, event: ModelCallEvent, entry: dict) -> None:
        usage = event.provider_usage
        if event.response is not None:
            entry["status"] = "response_received"
            usage = event.response.usage
        elif event.error is not None:
            entry["status"] = "failed_billing_unknown"
            entry["error_type"] = type(event.error).__name__
        # Usage can precede validation failure. This estimate belongs to the
        # original reservation and is never added to the dispatch cap again.
        if usage is not None and "usage_estimate_status" not in entry:
            bill = self.pricing.calculate(
                event.model, usage, occurred_at=datetime.fromisoformat(entry["started_at"])
            )["billing"]
            entry["usage_estimated_charge_rmb"] = bill["amount"]
            entry["usage_estimate_status"] = bill["status"]

    def _write(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        data = {"cap_rmb": float(self.cap_rmb), "max_attempts": self.max_attempts,
                "reserved_total_rmb": float(self._reserved),
                "attempts": list(self._attempts.values()),
                "not_dispatched": self._not_dispatched}
        temporary = self.path.with_suffix(".tmp")
        temporary.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
        os.replace(temporary, self.path)
