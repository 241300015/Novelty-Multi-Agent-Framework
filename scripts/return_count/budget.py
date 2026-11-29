"""A durable, experiment-wide dispatch ledger for the frozen Luna matrix (RMB)."""
from __future__ import annotations

import contextvars
import gzip
import hashlib
import json
import os
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone, timedelta
from decimal import Decimal
from pathlib import Path

from backend.env import ModelCallBudgetExceeded, reset_model_call_budget, set_model_call_budget
from novelty_agent_framework.diagnostics.llm_usage import LlmPricingCatalog

ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT / "docs/experiments/retrieval-return-count"
MODEL = "gpt-6-luna"
ENDPOINT = "https://api.openai.com/v1/chat/completions"
EXPERIMENT = "retrieval-return-count-20261129"
STAGE = contextvars.ContextVar("return_count_stage", default="downstream")
ZERO = Decimal(0)
MILLION = Decimal(1_000_000)
CAP_ENV = ("NOVELTY_RETURN_COUNT_CAP_RMB", "NOVELTY_EXPERIMENT_BUDGET_RMB", "NOVELTY_RUN_MODEL_BUDGET_RMB")


def dec(number):
    return Decimal(str(number))


def read(path):
    return json.loads(path.read_text())


def atom(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + f".{os.getpid()}.tmp")
    tmp.write_bytes(data)
    os.replace(tmp, path)


def save(path, value):
    atom(path, (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def existing_cap():
    supplied = {key: os.environ[key] for key in CAP_ENV if os.getenv(key)}
    if any(not dec(value).is_finite() or dec(value) <= 0 for value in supplied.values()):
        raise ValueError("Cap must be a positive finite amount in RMB")
    return min(map(dec, supplied.values()), default=None), supplied


def private(directory):
    return (Path(os.environ["NOVELTY_RETURN_COUNT_LEDGER_DIR"]) if os.getenv("NOVELTY_RETURN_COUNT_LEDGER_DIR")
            else ROOT / "outputs/return-count-budget" if directory.resolve() == DEFAULT
            else directory / ".budget-runtime")


def db(directory):
    folder = private(directory)
    folder.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(folder / "calls.sqlite3", timeout=60)
    con.execute("CREATE TABLE IF NOT EXISTS calls(id TEXT PRIMARY KEY, run TEXT, reserve TEXT, value TEXT NOT NULL)")
    # The published per-attempt file restores the same billable history on a fresh checkout.
    published = directory / "calls.jsonl"
    if con.execute("SELECT COUNT(*) FROM calls").fetchone()[0] == 0 and published.exists():
        for line in published.read_text().splitlines():
            row = json.loads(line)
            put(con, row)
        con.commit()
    return con


def put(con, row):
    con.execute("INSERT OR REPLACE INTO calls VALUES(?,?,?,?)", (row["call_id"], row["physical_run_id"],
                str(row["reserved_charge"]), json.dumps(row, ensure_ascii=False)))


def load_rows(directory):
    with db(directory) as con:
        return [json.loads(value) for value, in con.execute("SELECT value FROM calls ORDER BY rowid")]


def export(directory):
    # Serialize snapshot+rename together with any late result in another transport thread.
    with db(directory) as con:
        con.execute("BEGIN IMMEDIATE")
        data = "".join(value + "\n" for (value,) in con.execute(
            "SELECT value FROM calls ORDER BY json_extract(value,'$.started_at'),id"))
        atom(directory / "calls.jsonl", data.encode())


def reservation(bytes_count, max_output, pricing, when):
    rates, tier = pricing._select_rates(pricing.models.get(MODEL), when, input_tokens=bytes_count)
    return ((dec(bytes_count) * max(dec(rates["input"]), dec(rates["cache_write_input"]))
             + dec(max_output) * dec(rates["output"])) / MILLION), tier


def initialize(directory=DEFAULT):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    price = LlmPricingCatalog.load()
    cap, sources = existing_cap()
    path = directory / "budget_protocol.json"
    pricing_hash = sha(price.source_path.read_bytes())
    if path.exists():
        protocol = read(path)
        if protocol["pricing_hash"] != pricing_hash:
            raise ValueError("Pricing changed after protocol freeze")
        if cap is not None and dec(protocol["active_reservation_cap"]) > cap:
            protocol["active_reservation_cap"] = str(cap)
            protocol["user_cap"] = str(cap)
            protocol["user_cap_sources"] = sources
            save(path, protocol)
        return protocol
    # Practical pilot envelope, not either the model context size or a cost forecast.
    slot, _ = reservation(98_304, 8192, price, datetime.now(timezone.utc))
    pilot_cap = 6 * 64 * slot
    protocol = dict(experiment_id=EXPERIMENT, currency="RMB", usd_to_rmb=7.2,
        user_cap=str(cap) if cap is not None else "absent", user_cap_sources=sources,
        phase="pilot", pilot_reservation_cap=str(pilot_cap),
        active_reservation_cap=str(min(cap,pilot_cap) if cap is not None else pilot_cap),
        max_request_bytes=1_050_000, max_output_tokens=8192,
        max_attempts_per_run=min(320,int(os.environ.get("NOVELTY_RUN_MODEL_MAX_ATTEMPTS","320")))
        if os.environ.get("NOVELTY_RUN_MODEL_MAX_ATTEMPTS","").lower() != "none" else 320,
        pilot_cost_basis={"pilot_runs":6,"aggregate_slots_per_run":64,"reference_request_bytes":98304,
            "reference_output_limit":8192,"previous_researcher_only_calls":309,"previous_runs":14,
            "rationale":"64 slots is about 3x 22.1 previous Researcher calls. Each 96 KiB serialized request and full Reviewer output allowance funds an aggregate stopping threshold; actual reservations use each request's bytes and output limit. Slots are transferable across pilot cells."},
        reservation_rule="UTF-8 request bytes at worst applicable input/cache-write rate plus bounded output. Long pricing tier applies above 272000 bytes for reservations and 272000 measured input tokens for usage. No released reservations (including failures).",
        calibration_rule="after six completed pilot runs, compute 1.25*(all incurred + maximum complete pilot run * remaining physical runs), separately for usage estimate and conservative reserve. Unknown usage uses full reservation in forecast. Compare both to existing user cap before advancing.",
        fee_source="https://developers.openai.com/api/docs/models/gpt-6-luna",checked_at="2026-11-29",
        pricing_hash=pricing_hash,paid_api="OpenAI Chat Completions",requested_service_tier="default",
        prices_usd_per_million={"default":{"input":0.10,"read":0.01,"write":0.125,"output":0.50},
            "long":{"input":0.20,"read":0.02,"write":0.25,"output":0.75}},
        calibration=None,seed={"sent":False,"field_reported":False},
        ceilings={"context_count":"no official preflight tokenizer; verify input at provider usage; conservative UTF-8 byte fence applies before dispatch",
        "candidates":[8,16],"researcher_turns":[48,100],"researcher_tools":[30,65],
        "researcher_db":[4,17],"researcher_reader":[26,48],"researcher_read_chars":[192000,384000],
        "researcher_reason":"one discovery plus at most 16 separate full-text acquisitions, 16 abstracts + 32 full-text reads, same profile for every K. Baseline visible cap 8 cannot test K=16.",
        "reviewer_steps":[14,14],"reviewer_tools":[12,12],"reviewer_chars":[96000,96000],
        "reviewer_timeout_seconds":240,"point_summary_timeout_seconds":180,"point_summary_calls":6,
        "point_summary_rechecks":2,"point_summary_recheck_chars":32000,
        "runtime_model_calls":[210,320],"runtime_reason":"validated Luna profile 320 across all roles, one research round",
        "physical_provider_requests":[48,96],"per_stage_provider_limits":{"run_research_task":16,"validate_evidence":40},
        "context_window_tokens":1050000,"researcher_max_output_tokens":4096,"reviewer_max_output_tokens":8192})
    if protocol["max_attempts_per_run"] <= 0:
        raise ValueError("Invalid model attempt limit")
    save(path, protocol)
    export(directory)
    return protocol


@contextmanager
def phase(label):
    token = STAGE.set(label)
    try:
        yield
    finally:
        STAGE.reset(token)


def rawfile(directory, call_id, kind, obj):
    if not call_id or any(c not in "0123456789abcdef-_" for c in call_id):
        raise ValueError("Malformed call identifier")
    data = json.dumps(obj, ensure_ascii=False, separators=(",",":")).encode()
    rel = f"raw/{call_id}.{kind}.json.gz"
    # Only API body fields; no auth headers, environment, or HTTP client config.
    path = private(directory) / rel
    atom(path, gzip.compress(data, mtime=0))
    return {"path":rel,"uncompressed_sha256":sha(data)}


def reported(raw, *keys):
    for key in keys:
        value = raw.get(key)
        if type(value) is int and value >= 0:
            return value
    return None


def account(row, usage, price, when):
    if not usage: return
    data = dict(usage)
    token_in = data.get("prompt_tokens_details") or data.get("input_tokens_details") or {}
    token_out = data.get("completion_tokens_details") or data.get("output_tokens_details") or {}
    row.update(raw_usage=data,usage_available=True,
        input_tokens=reported(data,"prompt_tokens","input_tokens"),
        output_tokens=reported(data,"completion_tokens","output_tokens"),
        cached_input_tokens=reported(token_in,"cached_tokens"),cache_write_input_tokens=reported(token_in,"cache_write_tokens"),
        reasoning_tokens=reported(token_out,"reasoning_tokens"))
    breakdown = row["input_tokens"] is not None and row["output_tokens"] is not None
    row["usage_completeness"] = ("incomplete_token_totals" if not breakdown else
        "token_totals_only_or_missing_details" if any(row[key] is None for key in
            ("cached_input_tokens","cache_write_input_tokens","reasoning_tokens")) else "complete")
    bill = price.calculate(MODEL, data, occurred_at=when)["billing"]
    if row["service_tier"] in (None,"default","standard"):
        row.update(rate_name=bill["rate_name"],usage_estimated_charge=bill["amount"])
    else:
        row.update(rate_name="unexpected_service_tier",usage_estimated_charge=None)


class Ledger:
    def __init__(self, directory, run, nominal_cells, repeat):
        self.directory, self.run, self.cells, self.repeat = directory,run,list(nominal_cells),repeat
        self.protocol = initialize(directory)
        self.price = LlmPricingCatalog.load()

    def __call__(self, e):
        if e.phase not in {"START","COMPLETE","CANCELLED","TRANSPORT_INVOKED","RESPONSE_PARSED","RESPONSE_HEADERS"}:return
        blocked = None
        with db(self.directory) as con:
            con.execute("BEGIN IMMEDIATE")
            old = con.execute("SELECT value FROM calls WHERE id=?",(e.call_id,)).fetchone()
            row = json.loads(old[0]) if old else None
            if e.phase == "START" or (e.phase == "CANCELLED" and row is None):
                if row is not None:
                    raise ModelCallBudgetExceeded("call identifier already used")
                p = e.request_payload or {}
                body = json.dumps(p,ensure_ascii=False).encode()
                limit = p.get("max_completion_tokens",p.get("max_tokens"))
                endpoint = (e.request_options or {}).get("endpoint")
                if e.phase == "CANCELLED":
                    blocked = "cancelled_before_dispatch"
                elif (e.model != MODEL or endpoint != ENDPOINT or p.get("service_tier") != "default"
                        or p.get("reasoning_effort") != "none"):
                    blocked = "unexpected_model_endpoint_or_runtime_parameters"
                elif type(limit) != int or not 0 < limit <= self.protocol["max_output_tokens"]:
                    blocked = "unbounded_or_unexpected_output_limit"
                elif len(body)>self.protocol["max_request_bytes"]:
                    blocked = "request_byte_limit"
                amount, tier = (ZERO,None) if blocked else reservation(len(body),limit,self.price,e.started_at)
                previous = list(con.execute("SELECT run,reserve FROM calls"))
                reserved = sum((dec(n) for _,n in previous),ZERO)
                count = sum(run==self.run and dec(n)>0 for run,n in previous)
                if not blocked and count >= self.protocol["max_attempts_per_run"]: blocked="run_model_attempt_cap"
                if not blocked and reserved+amount > dec(self.protocol["active_reservation_cap"]): blocked="experiment_reservation_cap"
                row = dict(experiment_id=EXPERIMENT,physical_run_id=self.run,nominal_cell_ids=self.cells,
                    planner_rep=1,downstream_repeat=self.repeat,phase=STAGE.get(),call_id=e.call_id,
                    retry_of=None,request_hash=sha(body),request_bytes=len(body),api="chat.completions",
                    model=e.model,response_model=None,requested_service_tier=p.get("service_tier"),
                    service_tier=None,response_id=None,provider_request_id=None,
                    started_at=e.started_at.isoformat(),ended_at=None,
                    transport_invoked=False,status="not_dispatched" if blocked else "reserved",
                    stop_reason=blocked,reserved_charge=float(ZERO if blocked else amount),reserved_rate_name=tier,
                    usage_estimated_charge=None,actual_bill=None,currency="RMB",usage_available=False,
                    input_tokens=None,output_tokens=None,cached_input_tokens=None,cache_write_input_tokens=None,
                    reasoning_tokens=None,usage_completeness="unreported",raw_usage=None,rate_name=None,
                    pricing_hash=self.protocol["pricing_hash"],max_output_tokens=limit,
                    request_archive=rawfile(self.directory,e.call_id,"request",p),response_archive=None)
                previous_call = con.execute(
                    "SELECT value FROM calls WHERE run=? AND json_extract(value,'$.phase')=? "
                    "ORDER BY rowid DESC LIMIT 1", (self.run, STAGE.get())).fetchone()
                if previous_call:
                    prior = json.loads(previous_call[0])
                    if prior["transport_invoked"] and prior["status"] in {"cancelled","failed"} and prior["request_hash"] == row["request_hash"]:
                        row.update(retry_of=prior["call_id"],retry_basis="same phase and exact payload after transport failure")
                if blocked:row["ended_at"]=row["started_at"]
            elif row is None:
                return
            elif e.phase=="TRANSPORT_INVOKED":
                row.update(transport_invoked=True,status="dispatched_usage_unknown")
            elif e.phase=="RESPONSE_HEADERS":
                row["provider_request_id"]=e.details.get("provider_request_id")
            elif e.phase=="RESPONSE_PARSED":
                row.update(response_id=e.details.get("response_id"),response_model=e.details.get("response_model"),
                    service_tier=e.details.get("service_tier"))
                if e.provider_response is not None:
                    row["response_archive"] = rawfile(self.directory,e.call_id,"response",e.provider_response)
                account(row,e.provider_usage,self.price,e.started_at)
            else:
                when=e.started_at + timedelta(milliseconds=e.duration_ms)
                row["ended_at"]=when.isoformat()
                if e.phase=="CANCELLED":
                    row["cancelled_at"]=when.isoformat()
                    if not row.get("completion_seen"):
                        row.update(status="cancelled" if row["transport_invoked"] else "not_dispatched",
                                   stop_reason="cancelled")
                else:
                    row["completion_seen"]=True
                    if e.response is not None:
                        raw=e.response.raw
                        row.update(response_model=raw.get("model",row["response_model"]),service_tier=raw.get("service_tier",row["service_tier"]),
                            status="late_response" if row.get("cancelled_at") else "response_received",
                            stop_reason=(raw.get("choices") or [{}])[0].get("finish_reason"),
                            response_id=raw.get("id",row["response_id"]),
                            response_archive=row["response_archive"] or rawfile(self.directory,e.call_id,"response",raw))
                        account(row,e.response.usage,self.price,e.started_at)
                    elif e.error is not None:
                        row.update(status="failed" if row["transport_invoked"] else "not_dispatched",
                            stop_reason=getattr(e.error,"failure_reason",None) or type(e.error).__name__)
                        row["http_status"]=getattr(getattr(e.error,"__cause__",None),"code",None)
            put(con,row)
        if blocked and e.phase == "START":
            raise ModelCallBudgetExceeded(blocked)
        # Any late lifecycle update must also reach the publication snapshot after the parent returns.
        if e.phase in {"COMPLETE","CANCELLED"}:export(self.directory)


@contextmanager
def run_budget(directory, physical_run_id, nominal_cell_ids, downstream_repeat):
    directory=Path(directory)
    guard=Ledger(directory,physical_run_id,nominal_cell_ids,downstream_repeat)
    token=set_model_call_budget(guard)
    try:
        yield guard
    finally:
        reset_model_call_budget(token)
        export(directory)


def measures(rows):
    dispatched=[row for row in rows if row["transport_invoked"]]
    unknown=[row for row in dispatched if row["usage_estimated_charge"] is None]
    return dict(attempts=len(rows),dispatched=len(dispatched),
        not_dispatched=sum(r["status"]=="not_dispatched" for r in rows),
        unknown_charge_calls=len(unknown),known_charge=float(sum((dec(r["usage_estimated_charge"]) for r in dispatched if r["usage_estimated_charge"] is not None),ZERO)),
        unknown_charge_reserve=float(sum((dec(r["reserved_charge"]) for r in unknown),ZERO)),
        reserved_charge=float(sum((dec(r["reserved_charge"]) for r in rows),ZERO)))


def totals(directory=DEFAULT):
    directory=Path(directory)
    protocol=initialize(directory)
    export(directory)
    out=measures(load_rows(directory))
    out["remaining_cap"]=float(dec(protocol["active_reservation_cap"])-dec(out["reserved_charge"]))
    return out


def calibrate(directory,pilot_ids,remaining_runs):
    directory=Path(directory)
    protocol=initialize(directory)
    if protocol.get("calibration"):
        return protocol["calibration"]
    ids=list(pilot_ids)
    if len(ids)!=6 or len(set(ids))!=6 or type(remaining_runs)!=int or remaining_runs<0:
        raise ValueError("Six completed pilot IDs and an exact remaining-run count are required")
    rows=load_rows(directory)
    by_run={key:measures([r for r in rows if r["physical_run_id"]==key]) for key in ids}
    if not all(m["dispatched"] for m in by_run.values()):
        raise ValueError("Pilot IDs must all have dispatched physical calls")
    prior=measures(rows)
    f_reserve=(dec(prior["reserved_charge"])+max(dec(m["reserved_charge"]) for m in by_run.values())*remaining_runs)*dec("1.25")
    f_usage=(dec(prior["known_charge"])+dec(prior["unknown_charge_reserve"])+max(
            dec(m["known_charge"])+dec(m["unknown_charge_reserve"]) for m in by_run.values())*remaining_runs)*dec("1.25")
    cap=None if protocol["user_cap"]=="absent" else dec(protocol["user_cap"])
    go=cap is None or max(f_usage,f_reserve)<=cap
    protocol["calibration"]=dict(pilot=by_run,prior_actual=prior,remaining_runs=remaining_runs,margin=1.25,
        predicted_total_usage_rmb=str(f_usage),predicted_total_reservations_rmb=str(f_reserve),can_continue=go)
    cell_file=directory/"cells.jsonl"
    if cell_file.exists():
        physical_k={}
        for line in cell_file.read_text().splitlines():
            cell=json.loads(line)
            physical_k.setdefault(cell["physical_run_id"],set()).add(cell["requested_K"])
        references={}
        for k in (4,8,16):
            at_k=[m for run,m in by_run.items() if k in physical_k.get(run,set())]
            if at_k:
                refs={"complete_pilot_runs":len(at_k),
                      "max_charge_including_unknown_reserve":max(m["known_charge"]+m["unknown_charge_reserve"] for m in at_k),
                      "max_reservation":max(m["reserved_charge"] for m in at_k)}
                references[str(k)]=refs
        protocol["calibration"]["per_k_observed_run_maxima_rmb"]=references
    protocol["active_reservation_cap"]=str(f_reserve if cap is None else min(cap,f_reserve))
    protocol["phase"]="main" if go else "stopped_budget"
    save(directory/"budget_protocol.json",protocol)
    return protocol["calibration"]
