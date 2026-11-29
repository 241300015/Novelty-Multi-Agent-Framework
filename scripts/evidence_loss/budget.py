"""An independent, fail-closed budget for the evidence-loss experiment."""
from __future__ import annotations

import argparse
import contextvars
import json
import os
from contextlib import contextmanager
from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path

from backend.env import ModelCallBudgetExceeded, reset_model_call_budget, set_model_call_budget
from novelty_agent_framework.diagnostics.llm_usage import LlmPricingCatalog

from scripts.return_count import budget as journal


ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "docs/experiments/evidence-loss-repair"
PREVIOUS = ROOT / "docs/experiments/retrieval-return-count"
EXPERIMENT = "evidence-loss-repair-20261130"
ZERO = Decimal(0)
STEP = contextvars.ContextVar("evidence_loss_model_step", default=None)
TERMINAL_STEPS = ("draft", "format_repair", "quote_correction")
CAP_ENV = ("NOVELTY_EVIDENCE_LOSS_CAP_RMB", "NOVELTY_EXPERIMENT_BUDGET_RMB",
           "NOVELTY_RUN_MODEL_BUDGET_RMB")
HISTORICAL_TASKS = (
    "sketch-dbh-FB4-a16a64c18bda-r1", "sketch-dbh-FB4-a16a64c18bda-r2",
    "dev-01-A-28f070224ac2-r1", "dev-01-A-28f070224ac2-r2",
)
HISTORICAL_DRAFTS = (
    "f97810aae857464ca566e4fbd962fbdd", "dc7f59455269475ea6d609f066dbe990",
    "e4f6f764327e46be9be4c6432614f482", "4146b668e62f43f6bf7dbc42c0f84d08",
)
HISTORICAL_REVIEW = "sketch-dbh-FB4-v2-cffdf998c39a-r2-restored1"


def dec(value):
    return Decimal(str(value))


def history():
    path = PREVIOUS / "calls.jsonl"
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    exact = {item["call_id"]: item for item in rows}
    drafts = [{key: exact[call][key] for key in ("call_id", "physical_run_id",
                "request_bytes", "max_output_tokens", "reserved_charge", "usage_estimated_charge")}
              for call in HISTORICAL_DRAFTS]
    tasks = {run: journal.measures([item for item in rows if item["physical_run_id"] == run])
             for run in HISTORICAL_TASKS}
    revisions = {phase: [item for item in rows
                         if item["physical_run_id"] == HISTORICAL_REVIEW and item["phase"] == phase]
                 for phase in ("reviewer_card", "reviewer_summary")}
    return path, drafts, tasks, revisions


def existing_cap():
    sources = {key: str(dec(os.environ[key])) for key in CAP_ENV if os.environ.get(key)}
    values = [dec(value) for value in sources.values()]
    if any(not value.is_finite() or value <= 0 for value in values):
        raise ValueError("The explicit amount caps must be positive, finite RMB")
    return min(values, default=None), sources


def _new_protocol(price, cap, sources):
    when = datetime.now(timezone.utc)
    source, drafts, tasks, reviews = history()
    terminal_bytes = 65_536
    terminal_output = 4_096
    if max(row["request_bytes"] for row in drafts) > terminal_bytes or any(
            row["max_output_tokens"] != terminal_output for row in drafts):
        raise ValueError("Archived terminal requests disagree with the frozen envelope")
    slot, _ = journal.reservation(terminal_bytes, terminal_output, price, when)
    terminal = slot * 36
    task = max(dec(cost["reserved_charge"]) for cost in tasks.values()) * 8 * dec("1.50")
    reviewer_max = max(dec(row["reserved_charge"]) for row in reviews["reviewer_card"])
    summary_max = max(dec(row["reserved_charge"]) for row in reviews["reviewer_summary"])
    recovery = (7 * reviewer_max + 6 * summary_max) * dec("1.25")
    ceiling = terminal + task + recovery
    return {
        "experiment_id":EXPERIMENT, "base_commit":"470da7c40117eaaa17e020bfbd9619af1c29b834",
        "currency":"RMB", "usd_to_rmb":7.2, "paid_api":"OpenAI Chat Completions",
        "endpoint":journal.ENDPOINT, "model":journal.MODEL, "requested_service_tier":"default",
        "reasoning_effort":"none", "fallback":False, "automatic_transport_retries":False,
        "fee_source":"https://developers.openai.com/api/docs/models/gpt-6-luna",
        "fee_checked_date":"2026-11-30", "pricing_hash":journal.sha(price.source_path.read_bytes()),
        "prices_rmb_per_million":price.models[journal.MODEL],
        "historical_calls":str(source.relative_to(ROOT)),
        "historical_calls_sha256":journal.sha(source.read_bytes()),
        "historical_terminal_samples":drafts, "historical_full_task_samples":tasks,
        "historical_costs_charged_to_this_experiment":False,
        "user_cap":str(cap) if cap is not None else "absent", "user_cap_sources":sources,
        "engineering_reservation_cap_rmb":str(ceiling),
        "active_reservation_cap":str(min(cap,ceiling) if cap is not None else ceiling),
        "reservation_rule":"UTF-8 wire bytes at the worst applicable input/cache-write rate plus maximum output tokens. Price long context above 272000. Reservations are cumulative and remain on failed or unknown-usage requests. Usage estimates and actual bills are distinct.",
        "transport_stop_rule":"Stop new dispatch after two consecutive comparable transport failures. Close an interrupted terminal unit without a format or quote call. No automatic retry or fallback.",
        "stages":{
            "terminal":{"physical_runs":12,"calls_per_run":3,"physical_calls":36,"logical_calls":36,
                        "steps":list(TERMINAL_STEPS),"calls_per_step":12,
                        "max_request_bytes":terminal_bytes,"max_output_tokens":terminal_output,
                        "reservation_cap_rmb":str(terminal),
                        "estimate_known_rmb_upper_reference":str(36*max(dec(a["usage_estimated_charge"]) for a in drafts)),
                        "basis":"36 maximum-size sends; envelope covers the largest historical final request, restored route metadata, and bounded draft/correction context."},
            "task":{"physical_runs":8,"calls_per_run":320,"physical_calls":8*320,
                    "max_request_bytes":1_050_000,"max_output_tokens":8_192,
                    "reservation_cap_rmb":str(task),
                    "estimate_known_rmb_upper_reference":str(max(dec(a["known_charge"]) for a in tasks.values())*8*dec("1.50")),
                    "basis":"8 fixed tasks times the largest previous same-task reservation times 1.50. All task calls share the existing amount cap. No task begins without a positive, complete terminal decision."},
            "reviewer_recovery":{"physical_runs":1,"calls_per_run":13,"physical_calls":13,
                    "reviewer_calls_remaining":7,"reviewer_read_characters_remaining":56_000,
                    "point_summary_calls_maximum":6,"max_request_bytes":1_050_000,"max_output_tokens":8_192,
                    "reservation_cap_rmb":str(recovery),"prior_unknown_call_id":"4703876032be4299b092890e5b858397",
                    "prior_unknown_reservation_rmb":"0.0823788",
                    "basis":"(7 remaining card calls × maximum observed same-run card reserve + 6 necessary point-summary calls × observed maximum summary reserve) × 1.25. Requires the original checkpoint and same-code budget remainder."},
        },
        "evaluation":{"transport":"local human-style agent audit","billed_calls":0},
    }


def initialize(directory=DEFAULT):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    if journal.private(directory).resolve() != (directory/".budget-runtime").resolve():
        raise ValueError("The evidence-loss experiment needs its own independent private journal")
    price = LlmPricingCatalog.load()
    cap, sources = existing_cap()
    path = directory / "budget_protocol.json"
    if not path.exists():
        journal.save(path, _new_protocol(price, cap, sources))
    protocol = journal.read(path)
    if protocol["experiment_id"] != EXPERIMENT or protocol["pricing_hash"] != journal.sha(price.source_path.read_bytes()):
        raise ValueError("Experiment identity or pricing table changed after freeze")
    if cap is not None and cap < dec(protocol["active_reservation_cap"]):
        protocol.update(user_cap=str(cap),user_cap_sources=sources,active_reservation_cap=str(cap))
        journal.save(path, protocol)
    if not (directory/"calls.jsonl").exists():
        journal.export(directory)
    return protocol


@contextmanager
def model_step(name):
    if name not in TERMINAL_STEPS:
        raise ValueError("Unknown terminal replay step")
    token = STEP.set(name)
    try:
        yield
    finally:
        STEP.reset(token)


def authorize_tasks(directory, gate_artifact_path):
    """Bind the paid continuation to a completed, positive prospective gate."""
    directory = Path(directory)
    path = Path(gate_artifact_path)
    decision = journal.read(path)
    protocol = initialize(directory)
    drafts = [row for row in journal.load_rows(directory) if row["stage"] == "terminal"
              and row["phase"] == "draft" and row["transport_invoked"]]
    if (decision.get("proceed") is not True or len(drafts) != 12
            or any(row["status"] != "response_received" for row in drafts)):
        raise ValueError("Task expansion requires a positive adjudication of the completed terminal matrix")
    proof = {"gate_name":path.name,"gate_sha256":journal.sha(path.read_bytes()),"proceed":True,
             "terminal_draft_run_ids":sorted({row["physical_run_id"] for row in drafts}),
             "physical_tasks":protocol["stages"]["task"]["physical_runs"]}
    marker = directory/"task-authorization.json"
    if marker.exists() and journal.read(marker) != proof:
        raise ValueError("Task expansion was already bound to a different terminal decision")
    journal.save(marker, proof)


def _network_failure(row):
    if row["status"] != "failed" or not row["transport_invoked"]:
        return None
    reason = row["stop_reason"]
    if reason in {"model.transport", "ModelTransportTimeout", "model.timeout", "TimeoutError"}:
        return "transport"
    status = row.get("http_status")
    if reason == "http_status" and status in {401, 402, 403, 408, 429, 500, 502, 503, 504}:
        return f"http:{status}"
    return None


class EvidenceLossLedger(journal.Ledger):
    """Reuse completion/late usage reconciliation. Reserve against our own stage at START."""

    def __init__(self, directory, run, nominal_cells, repeat, stage):
        self.directory, self.run, self.cells = Path(directory), run, list(nominal_cells)
        self.repeat, self.stage = repeat, stage
        self.protocol = initialize(self.directory)
        self.price = LlmPricingCatalog.load()
        self.limits = self.protocol["stages"][stage]
        if stage == "task" and not (self.directory/"task-authorization.json").exists():
            raise ValueError("No positive terminal adjudication recorded for paid task replay")
        if stage == "reviewer_recovery":
            marker = self.directory/"recovery-authorization.json"
            if not marker.is_file() or journal.read(marker).get("exact_checkpoint_verified") is not True:
                raise ValueError("Old Reviewer recovery needs the original, verified checkpoint")

    def _blocking_reason(self, e, payload, body, output, step, previous):
        if e.phase == "CANCELLED":
            return "cancelled_before_dispatch"
        if (e.model != journal.MODEL or (e.request_options or {}).get("endpoint") != journal.ENDPOINT
                or payload.get("model") != journal.MODEL or payload.get("service_tier") != "default"
                or payload.get("reasoning_effort") != "none" or payload.get("stream") is True or "n" in payload):
            return "unexpected_model_endpoint_or_runtime_parameters"
        if type(output) is not int or not 0 < output <= self.limits["max_output_tokens"]:
            return "invalid_output_limit"
        if len(body) > self.limits["max_request_bytes"]:
            return "request_byte_limit"
        stage_calls = [row for row in previous if row["stage"] == self.stage]
        run_calls = [row for row in stage_calls if row["physical_run_id"] == self.run]
        sent = [row for row in previous if row["transport_invoked"]]
        if len(sent) >= 2:
            failures = [_network_failure(row) for row in sent[-2:]]
            if failures[0] is not None and failures[0] == failures[1]:
                return "consecutive_transport_failure_stop"
        if len(run_calls) >= self.limits["calls_per_run"]:
            return "per_run_call_cap"
        if len(stage_calls) >= self.limits["physical_calls"]:
            return "stage_call_cap"
        if len({row["physical_run_id"] for row in stage_calls} | {self.run}) > self.limits["physical_runs"]:
            return "stage_run_cap"
        if self.stage == "terminal":
            recent = [row["phase"] for row in run_calls]
            if (step not in TERMINAL_STEPS or step in recent or
                    (step != "draft" and "draft" not in recent) or
                    (step == "format_repair" and "quote_correction" in recent) or
                    any(_network_failure(row) for row in run_calls)):
                return "terminal_step_order_or_repeat"
            if sum(row["phase"] == step for row in stage_calls) >= self.limits["calls_per_step"]:
                return "terminal_step_cap"
        if self.stage == "reviewer_recovery":
            maximum = self.limits["reviewer_calls_remaining"] if step == "reviewer_card" else self.limits["point_summary_calls_maximum"]
            if step not in {"reviewer_card","reviewer_summary"} or sum(row["phase"] == step for row in stage_calls) >= maximum:
                return "recovery_phase_cap"
        return None

    def __call__(self, e):
        if e.phase not in {"START","CANCELLED"}:
            return super().__call__(e)
        with journal.db(self.directory) as con:
            con.execute("BEGIN IMMEDIATE")
            found = con.execute("SELECT value FROM calls WHERE id=?", (e.call_id,)).fetchone()
            if found:
                if e.phase == "START":
                    raise ModelCallBudgetExceeded("call identifier already present")
            else:
                entries = [json.loads(data) for (data,) in con.execute("SELECT value FROM calls ORDER BY rowid")]
                if any(row["experiment_id"] != EXPERIMENT for row in entries):
                    raise ValueError("Budget journal includes an unrelated experiment")
                previous = [row for row in entries if dec(row["reserved_charge"]) > ZERO]
                p = e.request_payload or {}
                b = json.dumps(p, ensure_ascii=False).encode()
                limit = p.get("max_completion_tokens", p.get("max_tokens"))
                step = STEP.get() if self.stage == "terminal" else journal.STAGE.get()
                blocked = self._blocking_reason(e,p,b,limit,step,previous)
                amount, tier = (ZERO,None) if blocked else journal.reservation(len(b),limit,self.price,e.started_at)
                used = sum((dec(row["reserved_charge"]) for row in previous),ZERO)
                stage_used = sum((dec(row["reserved_charge"]) for row in previous if row["stage"] == self.stage),ZERO)
                if not blocked and used + amount > dec(self.protocol["active_reservation_cap"]):
                    blocked = "experiment_reservation_cap"
                if not blocked and stage_used + amount > dec(self.limits["reservation_cap_rmb"]):
                    blocked = "stage_reservation_cap"
                timestamp = e.started_at.isoformat()
                row = dict(experiment_id=EXPERIMENT,stage=self.stage,physical_run_id=self.run,
                    nominal_cell_ids=self.cells,planner_rep=1,downstream_repeat=self.repeat,phase=step,call_id=e.call_id,
                    retry_of=None,request_hash=journal.sha(b),request_bytes=len(b),api="chat.completions",model=e.model,
                    response_model=None,requested_service_tier=p.get("service_tier"),service_tier=None,response_id=None,
                    provider_request_id=None,started_at=timestamp,ended_at=timestamp if blocked else None,
                    transport_invoked=False,status="not_dispatched" if blocked else "reserved",stop_reason=blocked,
                    reserved_charge=float(ZERO if blocked else amount),reserved_rate_name=tier,
                    usage_estimated_charge=None,actual_bill=None,currency="RMB",usage_available=False,
                    input_tokens=None,output_tokens=None,cached_input_tokens=None,cache_write_input_tokens=None,
                    reasoning_tokens=None,usage_completeness="unreported",raw_usage=None,rate_name=None,
                    pricing_hash=self.protocol["pricing_hash"],max_output_tokens=limit,
                    request_archive=journal.rawfile(self.directory,e.call_id,"request",p),response_archive=None)
                journal.put(con,row)
        if found:
            return super().__call__(e)
        if blocked or e.phase == "CANCELLED":
            journal.export(self.directory)
        if blocked and e.phase == "START":
            raise ModelCallBudgetExceeded(blocked)


@contextmanager
def run_budget(directory, physical_run_id, nominal_cell_ids, downstream_repeat, *, stage="terminal"):
    guard = EvidenceLossLedger(directory,physical_run_id,nominal_cell_ids,downstream_repeat,stage)
    token = set_model_call_budget(guard)
    try:
        yield guard
    finally:
        reset_model_call_budget(token)
        journal.export(guard.directory)


def totals(directory=DEFAULT):
    directory = Path(directory)
    protocol = initialize(directory)
    journal.export(directory)
    rows = journal.load_rows(directory)
    result = journal.measures(rows)
    result.update(remaining_cap=float(dec(protocol["active_reservation_cap"])-dec(result["reserved_charge"])),
                  by_stage={stage:journal.measures([row for row in rows if row["stage"]==stage])
                            for stage in protocol["stages"]})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=("freeze","totals"))
    parser.add_argument("--directory", type=Path, default=DEFAULT)
    args = parser.parse_args()
    data = initialize(args.directory) if args.command == "freeze" else totals(args.directory)
    print(json.dumps(data,ensure_ascii=False,indent=2))
