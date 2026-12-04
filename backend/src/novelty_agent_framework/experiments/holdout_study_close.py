"""Local worksheets, independent indexing and separated review panels.

Run 'collect' before any grading. A custodian accounts for every observed
reference and comparison, adds implicit claims and verifies the masked text.
Lock that independent mapping before entering citation checks or opinions.
"""
from __future__ import annotations

from collections import Counter
from contextlib import closing
from copy import deepcopy
from datetime import datetime
from decimal import Decimal, ROUND_CEILING
from difflib import unified_diff
from hashlib import sha256
import json
from pathlib import Path
import re
import sqlite3
from typing import Literal

from pydantic import Field

from backend.env.holdout_budget import summary
from ..report_inputs import load_verified_report_inputs
from .agent_archive import inspect_archive
from .agent_evaluation import _paired, _resolve, _validate_judgment, evaluate
from .agent_study import (
    ArtifactIndex, Attempt, CitationCheck, CONTRACTS, Digest, IndexedRun, Label, Record, Review, Run, Study,
    Trial, Usage, blind_id, blind_packets, digest, load_json,
)
from .holdout_study import EXTRA, ROOT, Labels, checked, local, read_registration, save


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def stamp(value):
    parsed = datetime.fromisoformat(value)
    require(parsed.utcoffset() is not None, "dispatch times need a time zone")
    return parsed


def _cost(ledger, key, receipt):
    """Keep the exact USD ledger. Round a settled run up once for integer Trial units."""
    observed = summary(ledger, run_id=key)
    require(receipt.get("budget") and receipt["budget"]["ledger_id"] == observed["ledger_id"]
            and receipt["budget"]["run"] == observed["run"] and observed["run"]["pending"] == 0,
            "terminal run budget differs from settled ledger")
    budget = observed["run"]
    result = {}
    if not any(budget[k] for k in ("pending", "unknown", "blocked")):
        with closing(sqlite3.connect(ledger.as_uri() + "?mode=ro", uri=True)) as db:
            rows = db.execute("SELECT input_tokens,output_tokens,cache_read FROM calls "
                              "WHERE run_id=? AND state='settled'", (key,)).fetchall()
        require(len(rows) == budget["settled"], "meter count mismatch")
        result["cost_micros"] = int((Decimal(budget["charged_usd"]) * 1_000_000).to_integral_value(
            rounding=ROUND_CEILING))
        for i, field in enumerate(("input_tokens", "output_tokens", "cached_input_tokens")):
            if all(type(row[i]) is int and row[i] >= 0 for row in rows):
                result[field] = sum(row[i] for row in rows)
        if rows and "input_tokens" in result:
            result["peak_input_tokens"] = max(row[0] for row in rows)
    return budget, result


def _retrieval(path, phase, material, root):
    if not path.exists():
        return {}, None, []
    from scripts.holdout_snapshot import summarize_audit
    from scripts.holdout_snapshot_sources import contents

    raw = path.read_bytes()
    rows = [load_json(line) for line in raw.splitlines()]
    require(all(row["phase"] == phase and row["snapshot_sha256"] == material.sha256 for row in rows),
            "wrong retrieval phase or snapshot")
    originals = local(root, Path(material.path)).parent if phase == "offline" else path.parent
    verified = set()
    for row in rows:
        for source in row["sources"]:
            key = (source["path"], source["sha256"])
            if source["path"] is not None and key not in verified:
                contents(originals, source)
                verified.add(key)
            elif source["path"] is None:
                require(source["sha256"] is None and source["status"] != 200, "missing original response")
    stats = summarize_audit(path)
    if phase == "live":
        del stats["fixture_misses"]
    stats["physical_requests"] = sum(r["physical_requests"] for r in rows)
    # Preserve dates, version order and identical parameter signatures for paired drift checks.
    observations = [{"at": r["at"], "operation": r["operation"],
                     "action": digest([r["operation"], r["parameters"]]),
                     "ids": r["ids"], "outcome": r["outcome"],
                     **{k: r[k] for k in ("original_ids", "snapshot_ids", "ranking_differs",
                                         "excluded", "edition_drift") if k in r},
                     "sources": [s["sha256"] for s in r["sources"]]} for r in rows]
    return stats, sha256(raw).hexdigest(), observations


def _lookup(content, path):
    name, pointer = path.split("#/", 1)
    data = load_json(content[name])
    for key in pointer.split("/"):
        data = data[int(key)] if isinstance(data, list) else data[key]
    return data


def _report_view(sheet, content):
    """Allowlist public judgment text for private screening. Never export it without confirmation."""
    report = load_json(content["report.json"])
    points, citations, comparisons = [], {}, {}
    catalog = {}
    for namespace, path in (("research_reference", "references/list.json"),
                            ("subject_reference", "subject_references/list.json")):
        if path in content:
            for record in load_json(content[path])["source_records"]:
                catalog[namespace, record["source_record_id"]] = record
    for conclusion in report["conclusions"]:
        point = conclusion["novelty_point_id"]
        sources = sheet["report"]["points"][point]
        visible = {k: conclusion.get(k) for k in ("summary", "verdict", "verdict_reason", "review_status")}
        visible["comparisons"], visible["quotations"] = {}, {}
        points.append(visible)
        for path, row in sources["references"].items():
            key = f"Q{len(citations)+1}"
            origin = _lookup(content, row["origin"])
            text = origin.get("exact_quote", origin.get("quote"))
            require(sha256(text.encode()).hexdigest() == row["quote_sha256"], "quotation digest mismatch")
            record_id = row.get("source_record_id") or (row.get("catalog") or {}).get("source_record_id")
            record = catalog.get((row.get("namespace"), record_id), {})
            source = {k: record.get(k) for k in (
                "external_id", "title", "authors", "publication_year", "landing_url", "abstract",
            )}
            citations[key] = {"path": path, **row, "public_material": {
                "quote": text, "locator": row.get("locator"), "source": source,
                "availability": "provided" if (source["external_id"] and source["abstract"]
                                                and row.get("locator")) else None,
                "note": None,
            }}
            visible["quotations"][key] = text
        for path, row in sources["comparisons"].items():
            key = f"C{len(comparisons)+1}"
            item = _lookup(content, path)
            comparisons[key] = {"path": path, **row}
            visible["comparisons"][key] = {
                "relation": item["relation"], "reason": item["reason"],
                "quotations": [k for k, ref in citations.items()
                               if ref["path"].startswith(path + "/evidence_refs/")],
            }
    return {"points": points, "limitations": report.get("limitations", [])}, citations, comparisons


def _trace(run, receipt, ledger):
    from scripts.run_holdout_arm import trace_coverage

    return trace_coverage(run, receipt, ledger)


def _archive(output, receipt, ledger):
    paper = receipt["paper_id"]
    runtime = output / paper / "runtime"
    matches = sorted(p.name for p in runtime.glob("run-*"))
    run = receipt["run_id"]
    require(matches == ([run] if run else []), "workflow identity differs from dispatch")
    path = output / "archive-inspection.json"
    if not path.exists():
        require(receipt["status"] != "completed" and receipt.get("artifact_sha256") is None,
                "missing claimed archive inspection")
        return None, None, {}, {}
    require(run is not None, "unexpected archive")
    trace = _trace(runtime / run, receipt, ledger)
    require(trace == receipt.get("trace"), "archive trace differs from launch receipt")
    if receipt["status"] == "completed":
        require(trace["wire_hashes_match"], "model dispatch differs from the budget ledger")
    sheet = inspect_archive(runtime / run)
    require(load_json(path.read_bytes()) == sheet and sheet["artifact_sha256"] == receipt["artifact_sha256"]
            and sheet["paper"] == paper and sheet["run_id"] == run and len(sheet["roles"]) == 5
            and set(sheet["roles"].values()) == {receipt["arm"]}, "archive differs from dispatch")
    report = sheet["report"]
    if receipt["status"] == "completed":
        require(sheet["workflow_status"] == "SUCCESS" and report and report["gate_a_passed"]
                and report["gate_b_passed"], "unverified completion")
    if not report:
        return sheet, None, {}, {}
    index, content = load_verified_report_inputs(output / paper)
    require(index["run_id"] == run and index["paper_id"] == paper, "wrong report inputs")
    return sheet, *_report_view(sheet, content)


def _allocate(events, tickets, tasks, reasoning):
    """Allocate using immutable request IDs and owning stage IDs, never wall-clock overlap."""
    by_seq = {e["seq"]: e for e in events}
    owners = {e["request_id"]: e.get("stage_id") for e in events if e["kind"] == "model.request"}
    require(tickets.keys() <= owners.keys(), "charged request without an observed owner")
    result = {}
    for name, task in tasks.items():
        start = by_seq[task["start"]]
        stage = start["stage_id"]
        ids = [key for key in tickets if owners[key] == stage]
        usage = {"physical_requests": len(ids)}
        if task["finish"]:
            usage["elapsed_ms"] = by_seq[task["finish"]]["elapsed_ms"] - start["elapsed_ms"]
        reads = [e.get("read_chars") for e in events
                 if e.get("stage_id") == stage and e["kind"] == "loop.finish"]
        if len(reads) == 1 and type(reads[0]) is int and reads[0] >= 0:
            usage["read_chars"] = reads[0]
        if all(tickets[key]["state"] == "settled" for key in ids):
            for field in ("input_tokens", "output_tokens", "cached_input_tokens"):
                if all(tickets[key][field] is not None for key in ids):
                    usage[field] = sum(tickets[key][field] for key in ids)
            if ids and "input_tokens" in usage:
                usage["peak_input_tokens"] = max(tickets[key]["input_tokens"] for key in ids)
            # Round task subsets down so a sum of suballocations never exceeds
            # the once-rounded report charge. Preserve exact amounts separately.
            usage["cost_micros"] = sum(tickets[key]["nano"] for key in ids) // 1000
            if all(key in reasoning for key in ids):
                usage["reasoning_tokens"] = sum(reasoning[key] for key in ids)
        result[name] = {"request_ids": ids, "usage": usage}
    return result


def _meters(output, receipt, ledger, sheet):
    if not sheet or not receipt["trace"]["wire_hashes_match"]:
        return {}
    from ..core.trajectory import replay

    runtime = output / receipt["paper_id"] / "runtime" / receipt["run_id"]
    with closing(sqlite3.connect(ledger.as_uri() + "?mode=ro", uri=True)) as db:
        columns = ("state", "input_tokens", "output_tokens", "cached_input_tokens", "nano")
        tickets = {row[0]: dict(zip(columns, row[1:], strict=True)) for row in db.execute(
            "SELECT call_id,state,input_tokens,output_tokens,cache_read,usd_12h_nano FROM calls "
            "WHERE run_id=? AND state!='not_dispatched' ORDER BY started,call_id", (receipt["budget_run_id"],))}
    require(len(tickets) == receipt["trace"]["sent"], "model dispatch totals disagree")
    events = []
    for event in replay(runtime, run_id=receipt["run_id"], paper_id=receipt["paper_id"]):
        if event["kind"] not in {"model.request", "stage.started", "stage.finished", "loop.finish"}:
            continue
        row = {k: event.get(k) for k in ("seq", "kind", "stage_id", "request_id", "elapsed_ms")}
        if event["kind"] == "loop.finish" and isinstance(event.get("payload"), dict):
            row["read_chars"] = event["payload"].get("read_chars")
        events.append(row)
    reasoning, records = {}, {}
    for path in sorted((runtime / "llm_calls").glob("*.json")):
        raw = path.read_bytes()
        item = load_json(raw)
        key = item.get("client_call_id")
        if key not in tickets:
            continue
        require(key not in records and item.get("run_id") == receipt["run_id"], "ambiguous call metadata")
        records[key] = sha256(raw).hexdigest()
        usage = item.get("provider_usage") or {}
        count = (usage.get("completion_tokens_details") or {}).get("reasoning_tokens")
        ticket = tickets[key]
        if (ticket["state"] == "settled" and type(count) is int and 0 <= count <= ticket["output_tokens"]
                and usage.get("completion_tokens") == ticket["output_tokens"]
                and usage.get("prompt_tokens") == ticket["input_tokens"]):
            reasoning[key] = count
    return {"tasks": _allocate(events, tickets, sheet["tasks"], reasoning), "tickets": tickets,
            "reasoning": reasoning, "call_record_hashes": records}


def _entry(root, directory, registration, anchor, ordinal):
    cell = registration.schedule[ordinal - 1]
    inputs = registration.papers[cell["paper"]]
    output = directory / "runs" / cell["phase"] / cell["paper"] / cell["arm"]
    require(output.resolve() == output, "aliased output directory")
    if not output.exists():
        return None
    if not (output / "receipt.json").is_file():
        return {"pending": True, **cell}
    receipt_raw = (output / "receipt.json").read_bytes()
    receipt = load_json(receipt_raw)
    launch = load_json((output / "launch.json").read_bytes())
    key = f"{anchor}:{cell['phase']}:{cell['paper']}:{cell['arm']}"
    binding = {**cell, "ordinal": ordinal, "registration_sha256": anchor, "paper_id": inputs.paper_id,
               "input_sha256": inputs.input.sha256, "material_sha256": inputs.material.sha256,
               "config_sha256": registration.study.configs[cell["arm"]], "budget_run_id": key}
    require(all(launch.get(k) == v for k, v in binding.items())
            and all(receipt.get(k) == v for k, v in launch.items()), "wrong dispatch receipt")
    start, end = stamp(receipt["started_at"]), stamp(receipt["finished_at"])
    require(start <= end, "negative elapsed time")
    ledger = local(root, Path(registration.ledger_path))
    budget, usage = _cost(ledger, key, receipt)
    usage["elapsed_ms"] = int((end - start).total_seconds() * 1000)
    stats, audit_sha, observations = _retrieval(output / "retrieval.jsonl", cell["phase"], inputs.material, root)
    require("retrieval_sha256" in receipt and receipt["retrieval_sha256"] == audit_sha,
            "retrieval audit differs from receipt")
    retrieval_requests = stats.pop("physical_requests", None)
    misses = receipt.get("fixture_misses")
    if misses is not None:
        require(stats.get("fixture_misses", misses) == misses, "fixture miss counts disagree")
        stats["fixture_misses"] = misses
    sheet, draft, citations, comparisons = _archive(output, receipt, ledger)
    meters = _meters(output, receipt, ledger, sheet)
    if sheet and receipt["trace"]["wire_hashes_match"]:
        usage["physical_requests"] = receipt["trace"]["sent"]
        if meters["reasoning"].keys() == meters["tickets"].keys():
            usage["reasoning_tokens"] = sum(meters["reasoning"].values())
    # An entry failure still has an observed launch. Its dispatch identity is
    # explicit and distinct from an actual workflow run ID, which may be absent.
    identifier = receipt["run_id"] or "launch:" + key
    reason = receipt.get("reason") or receipt.get("error_type") or receipt.get("inspection_error_type")
    report = sheet["report"] if sheet else None
    actual_material = (digest([inputs.material.sha256, audit_sha])
                       if cell["phase"] == "live" and audit_sha else inputs.material.sha256)
    run = Run(**cell, run_id=identifier, status=receipt["status"],
              reason=(reason or "See launch receipt") if receipt["status"] != "completed" else None,
              usage=Usage(**usage), **stats, input_sha256=inputs.input.sha256,
              material_sha256=actual_material, config_sha256=binding["config_sha256"],
              artifact_sha256=digest([sha256(receipt_raw).hexdigest(), audit_sha, sheet]),
              cards=report["report_source_card_count"] if report else None,
              unresolved_writes=sheet["unresolved_at_finish"] if sheet else None)
    return {"run": run.model_dump(mode="json"), "receipt": receipt, "budget": budget,
            "archive": sheet, "draft": draft, "citations": citations, "comparisons": comparisons,
            "retrieval_physical_requests": retrieval_requests, "meters": meters,
            "observations": observations, "labels": load_json(inputs.labels.read(root))}


def collect(registration, anchor, *, root=ROOT):
    registration = local(root, registration)
    reg = read_registration(registration, expected_sha256=anchor, root=root)
    directory = registration.parent
    rows, pending, missing = {}, [], []
    last = stamp(reg.frozen_at)
    changes = {}
    for i, pin in enumerate(reg.closing_source):
        old = checked(directory / f"closing-source-{i}.txt", pin.sha256).decode()
        now = local(root, Path(pin.path)).read_text(encoding="utf-8")
        if old != now:
            changes[pin.path] = list(unified_diff(old.splitlines(), now.splitlines(), lineterm=""))
    for ordinal, cell in enumerate(reg.schedule, 1):
        row = _entry(root, directory, reg, anchor, ordinal)
        if row is None:
            missing.append(cell)
        elif row.get("pending"):
            pending.append(cell)
        else:
            receipt = row["receipt"]
            require(not missing and not pending and stamp(receipt["started_at"]) >= last,
                    "dispatch order or timing differs from registration")
            last = stamp(receipt["finished_at"])
            key = row["run"]["run_id"]
            require(key not in rows, "duplicate run ID")
            rows[key] = row
    return reg, {"registration_sha256": anchor, "closing_changes": changes, "rows": rows,
                 "pending": pending, "unstarted": missing, "balance": summary(root / reg.ledger_path)}

def draft_mapping(observations, previous=None):
    """Regenerate incremental worksheets without overwriting prior decisions."""
    output = {}
    previous = previous or {}
    require(previous.keys() <= observations["rows"].keys(), "earlier dispatch disappeared")
    for key, row in observations["rows"].items():
        if key in previous:
            require(previous[key]["basis_sha256"] == digest(row), "earlier source changed")
            output[key] = previous[key]
            continue
        sheet = row["archive"]
        tasks = {}
        for name, task in (sheet or {}).get("tasks", {}).items():
            status = task["result_status"]
            usage = row["meters"].get("tasks", {}).get(name, {}).get("usage", {})
            tasks[name] = {"status": status, "reason": None, "usage": usage.copy()}
        output[key] = {
            "basis_sha256": digest(row), "screened": False, "tasks": tasks,
            "output_status": "report" if row["draft"] else "unknown",
            "citations": {q: {"adopted": None, "reason": None} for q in row["citations"]},
            "materials": {q: deepcopy(entry["public_material"]) for q, entry in row["citations"].items()},
            "other_citations": {},
            "comparisons": {c: {"claims": [], "reason": None} for c in row["comparisons"]},
            "claims": {},
            "packet_text": json.dumps(row["draft"], ensure_ascii=False, indent=2) if row["draft"] else None,
            "inventory_note": None, "drift_note": None,
        }
    return output


class Adoption(Record):
    adopted: bool
    reason: Label


class OtherCitation(Record):
    locator: Label
    reason: Label


class Comparison(Record):
    claims: list[Label]
    reason: Label


class Claim(Record):
    point: Label
    feature: Label
    text: Label
    basis: Label
    quotations: list[Label]


class PublicMaterial(Record):
    quote: Label
    locator: dict | str | None
    source: dict
    availability: Literal["provided", "unavailable"]
    note: Label | None


class Mapping(Record):
    basis_sha256: Digest
    screened: Literal[True]
    output_status: Literal["report", "verified_empty", "unknown"]
    tasks: dict[Label, Attempt]
    citations: dict[Label, Adoption]
    materials: dict[Label, PublicMaterial]
    other_citations: dict[Label, OtherCitation]
    comparisons: dict[Label, Comparison]
    claims: dict[Label, Claim]
    packet_text: Label | None
    inventory_note: Label
    drift_note: Label | None


def _screen(text, run):
    # A backstop for clear leaks. A custodian must review prose, style and anchors.
    if isinstance(text, dict):
        for key, value in text.items():
            _screen(key, run)
            _screen(value, run)
        return
    if isinstance(text, list):
        for item in text:
            _screen(item, run)
        return
    if not isinstance(text, str):
        return
    if text.strip().startswith(("{", "[")):
        try:
            nested = json.loads(text)
        except ValueError:
            pass
        else:
            _screen(nested, run)
    if (re.search(r"(?im)(?:execution_mode|arm|phase|组别|模式)\W*(legacy|standard|offline|live)\b"
                  r"|^\s*(?:legacy|standard|offline|live)\s*$|gpt-6(?:-luna)?"
                  r"|[/\\](?:legacy|standard|offline|live)(?:[/\\]|$)|/(?:tmp|home|mnt|Users)/"
                  r"|(?:run|paper)-[0-9a-f]{16,}|(?:outputs|runtime|runs)[/\\]|\b[a-z]:[/\\]", text)
            or any(value in text for value in (run.run_id, run.config_sha256, run.artifact_sha256))):
        raise ValueError("masked packet contains an assignment or internal identifier")


def _map(row, supplied):
    mapping = Mapping.model_validate(supplied)
    require(mapping.basis_sha256 == digest(row), "mapping belongs to another inspection")
    sheet = row["archive"]
    run = Run.model_validate(row["run"])
    tasks = (sheet or {}).get("tasks", {})
    require(mapping.tasks.keys() == tasks.keys(), "account for every launched task")
    for name, entry in tasks.items():
        for field, amount in row["meters"].get("tasks", {}).get(name, {}).get("usage", {}).items():
            require(getattr(mapping.tasks[name].usage, field) == amount, "task usage differs from observed charges")
        if entry["result_status"]:
            require(mapping.tasks[name].status == entry["result_status"], "task status differs from archive")
        if mapping.tasks[name].status == "completed":
            require(entry["stage_status"] == "SUCCESS" and entry["finish"] is not None, "unverified task success")
    run.tasks = mapping.tasks if sheet else None
    run.drift_note = mapping.drift_note
    require(mapping.citations.keys() == row["citations"].keys(), "account for every citation position")
    require(mapping.comparisons.keys() == row["comparisons"].keys(), "account for every comparison")
    require(not mapping.citations.keys() & mapping.other_citations.keys(), "duplicate citation position")
    require(mapping.materials.keys() == mapping.citations.keys() | mapping.other_citations.keys(),
            "supply a screened source entry for every quotation")
    for key, material in mapping.materials.items():
        require(re.fullmatch(r"Q[1-9][0-9]*", key), "use neutral quotation IDs")
        if key in row["citations"]:
            ref = row["citations"][key]
            require(sha256(material.quote.encode()).hexdigest() == ref["quote_sha256"],
                    "masked quotation differs from original")
            original = ref["public_material"]
            require((not original["locator"] or material.locator == original["locator"])
                    and all(not v or material.source.get(k) == v for k, v in original["source"].items()),
                    "source metadata differs from sealed original")
            if original["source"] != material.source or original["locator"] != material.locator:
                require(material.note, "document the source of additional metadata")
        if material.availability == "provided":
            require(material.locator and material.source.get("external_id") and material.source.get("abstract"),
                    "identify the exact source and supply its original context")
        else:
            require(material.note, "explain why the source is unavailable")
    adopted = {q: json.dumps({k: v for k, v in row["citations"][q].items() if k != "public_material"},
                             sort_keys=True, ensure_ascii=False)
               for q, d in mapping.citations.items() if d.adopted}
    adopted.update({q: d.locator for q, d in mapping.other_citations.items()})
    if not row["draft"]:
        require(mapping.output_status != "report" and not mapping.packet_text and not mapping.claims
                and not adopted, "no sealed report to assess")
        if mapping.output_status == "verified_empty":
            run.cards, run.citation_checks = 0, {}
        return run, None, "no_verified_report_inventory"
    require(mapping.output_status == "report" and mapping.packet_text, "confirm the masked report excerpt")
    targets = Labels.model_validate(row["labels"]).targets()
    relations = {point: {} for point in targets}
    for c, claim in mapping.claims.items():
        require(re.fullmatch(r"R[1-9][0-9]*", c), "use neutral claim aliases R1, R2, ...")
        require(claim.point in targets and (claim.feature == EXTRA or claim.feature in targets[claim.point]),
                "use a frozen target or the explicit unmatched label")
        require(set(claim.quotations) <= mapping.materials.keys(), "unknown claim quotation")
        relations[claim.point][c] = claim.feature
    for name, comparison in mapping.comparisons.items():
        require(set(comparison.claims) <= mapping.claims.keys()
                and len(set(comparison.claims)) == len(comparison.claims), "unknown or repeated relation")
        if row["comparisons"][name]["relation"] in {"supported", "partially_supported"}:
            require(comparison.claims, "retain each claimed support relation, including unmatched ones")
    # Each distinct occurrence survives even when two obligations refer to the same quote.
    # Screen the wording without silently dropping comparisons or counterevidence.
    public = load_json(mapping.packet_text.encode())
    require(isinstance(public, dict) and isinstance(public.get("points"), list)
            and len(public["points"]) == len(row["draft"]["points"]), "retain all report points")
    require(public.get("limitations") == row["draft"]["limitations"], "retain recorded report limitations")
    for original, presented in zip(row["draft"]["points"], public["points"], strict=True):
        require(presented.get("summary") and presented.get("verdict") == original["verdict"]
                and presented.get("verdict_reason") == original["verdict_reason"]
                and presented.get("review_status") == original["review_status"]
                and presented.get("quotations") == original["quotations"]
                and presented.get("comparisons", {}).keys() == original["comparisons"].keys(),
                "retain report judgments, comparisons and quotations")
        for key, item in original["comparisons"].items():
            displayed = presented["comparisons"][key]
            require(displayed.get("relation") == item["relation"] and displayed.get("reason")
                    and displayed.get("quotations") == item["quotations"], "changed comparison")
    packet = {"reference_points": row["labels"]["points"], "unmatched": EXTRA,
              "report": public,
              "materials": {q: m.model_dump() for q, m in mapping.materials.items()},
              "relations": {k: {"text": c.text, "quotations": c.quotations} for k, c in mapping.claims.items()}}
    _screen(packet, run)
    run.packet = json.dumps(packet, ensure_ascii=False, sort_keys=True)
    run.claims = relations
    run.citation_checks = {q: CitationCheck(source_ref=loc, exact=None, version=None, locator=None, chain=None)
                           for q, loc in adopted.items()}
    indexed = IndexedRun(phase=run.phase, paper=run.paper, repeat=run.repeat, arm=run.arm,
                         artifact_sha256=run.artifact_sha256, status=run.status, cards=run.cards,
                         adopted_citations=adopted, started_tasks={k: t.status for k, t in mapping.tasks.items()},
                         support_relations=relations)
    # Claims without any traceable citation still belong in the descriptive record.
    # The existing release index refuses them. Never manufacture a reference.
    gap = "claim_without_adopted_citation" if mapping.claims and not adopted else None
    if adopted and not run.cards:
        gap = "citation_without_report_card"
    return run, indexed, gap


def _blank_forms(study, trial, reviewer, role):
    forms = blind_packets(study, trial, reviewer, forms=True)
    return [{**r, "role": role, "rationale": None,
             "matches": {claim: None for point in r["points"].values() for claim in point["approved"]}}
            for r in forms]


def _form(study, trial, panel, seat):
    reviewer = panel + "-" + seat
    packets = blind_packets(study, trial, reviewer)
    for packet in packets:
        # Do not reveal the custodian's proposed feature match to either reviewer.
        packet["claims"] = {p: list(claims) for p, claims in packet["claims"].items()}
    return packets, {"panel": panel, "reviewer": reviewer,
                     "reviews": _blank_forms(study, trial, reviewer, "review")}


def _scoring_source():
    package = Path(__file__).parent
    paths = [package / (name + ".py") for name in
             ("agent_study", "agent_evaluation", "holdout_study", "holdout_study_close")]
    paths.append(ROOT / "scripts/holdout_study_close.py")
    return {p.relative_to(ROOT).as_posix(): sha256(p.read_bytes()).hexdigest() for p in paths}


def lock(reg, observations, mapping, destination):
    """Independently enumerate from actual archives and adoption decisions before grades."""
    require(not observations["pending"], "unfinished launches must be resolved before locking")
    require(mapping.keys() == observations["rows"].keys(), "include all started cells")
    runs, indexes, gaps = [], {}, {}
    for key, row in observations["rows"].items():
        run, indexed, gap = _map(row, mapping[key])
        # Validate nested values after filling manually curated fields.
        run = Run.model_validate(run.model_dump(mode="json"))
        runs.append(run)
        if indexed is not None:
            indexes[key] = indexed
        if gap:
            gaps[key] = gap
    trial = Trial(study_sha256=reg.study_sha256, contracts=dict.fromkeys(CONTRACTS, "unknown"), runs=runs)
    trial.check(reg.study)
    index = ArtifactIndex(study_sha256=reg.study_sha256, runs=indexes)
    if not gaps:
        index.check(trial)
    destination.mkdir(parents=True, exist_ok=False)
    hashes = {}
    for name, value in (("study", reg.study), ("observations", observations), ("mapping", mapping),
                        ("trial-template", trial), ("partial-index" if gaps else "artifact-index", index)):
        hashes[name] = save(destination / f"{name}.json", value)
    # Grades are entered separately from the locked denominator and blind material.
    fields = {"violations", "pairing_errors", "illegal_replays", "correct_restores",
              "refusals", "repairs", "circuit_breaks"}
    checks = {
        "contracts": trial.contracts, "contract_evidence_sha256": None,
        "runs": {r.run_id: {**r.model_dump(mode="json", include=fields),
                            "citations": {q: {"exact": None, "version": None, "locator": None, "chain": None,
                                              "basis": None} for q in (r.citation_checks or {})}} for r in runs},
    }
    save(destination / "checks-blank.json", checks)
    for panel in ("ai", "human"):
        for seat in ("a", "b"):
            packets, form = _form(reg.study, trial, panel, seat)
            folder = destination / panel / seat
            folder.mkdir(parents=True)
            hashes[f"{panel}/{seat}/packets"] = save(folder / "packets.json", packets)
            hashes[f"{panel}/{seat}/blank"] = save(folder / "blank.json", form)
    return save(destination / "lock.json", {
        "registration_sha256": observations["registration_sha256"], "files": hashes, "index_gaps": gaps,
        "scoring_source": _scoring_source(),
    })

def _grades(study, template, checks):
    require(set(checks) == {"contracts", "contract_evidence_sha256", "runs"}, "unknown check fields")
    require(checks["runs"].keys() == {r.run_id for r in template.runs}, "grade every dispatch")
    rows = []
    for run in template.runs:
        fields = dict(checks["runs"][run.run_id])
        citations = fields.pop("citations")
        require(set(fields) == {"violations", "pairing_errors", "illegal_replays", "correct_restores",
                                "refusals", "repairs", "circuit_breaks"}, "unexpected or missing review checks")
        require(citations.keys() == (run.citation_checks or {}).keys(), "grade every adopted occurrence")
        data = run.model_dump(mode="json")
        for key, grade in citations.items():
            require(set(grade) == {"exact", "version", "locator", "chain", "basis"}, "wrong citation fields")
            if any(value is not None for key2, value in grade.items() if key2 != "basis"):
                require(isinstance(grade["basis"], str) and grade["basis"].strip(), "cite the original check")
            data["citation_checks"][key].update({k: v for k, v in grade.items() if k != "basis"})
        rows.append(Run.model_validate({**data, **fields}))
    trial = Trial(study_sha256=template.study_sha256, runs=rows, contracts=checks["contracts"],
                  contract_evidence_sha256=checks["contract_evidence_sha256"])
    trial.check(study)
    return trial


class Match(Record):
    point: Label
    feature: Label


class Vote(Review):
    rationale: Label
    matches: dict[Label, Match | Literal["none"]]


class Ballot(Record):
    panel: Literal["ai", "human"]
    reviewer: Label
    reviews: list[Vote]


def _panel_result(run, targets, opinions):
    """Resolve confirmation and target attribution independently, preserving both votes."""
    for vote in opinions:
        _validate_judgment(run, vote)
        approved = {k: value for verdict in vote.points.values() for k, value in verdict.approved.items()}
        require(vote.matches.keys() == approved.keys(), "match every relation, including rejected ones")
        for key, choice in vote.matches.items():
            if choice != "none":
                require(approved[key] and choice.point in targets and choice.feature in targets[choice.point],
                        "a hit needs both an approved relation and a frozen feature")
    left_right = [v for v in opinions if v.role == "review"]
    judges = [v for v in opinions if v.role == "adjudication"]
    require(len(judges) <= 1, "one adjudication per report")
    status, points = _resolve(left_right)
    if len(left_right) < 2:
        require(not judges, "both reviews must precede adjudication")
        return status, {}
    a, b = left_right
    if points is not None and a.matches == b.matches:
        require(not judges, "do not replace reviewer agreement")
        final = a
    else:
        if not judges:
            return "disputed", {}
        final, = judges
        if points is None:
            # Reuse the original rule against reversing an agreed approval or flag.
            _resolve(opinions)
        else:
            require(final.points == points, "do not replace agreed approvals or flags")
        for key, choice in a.matches.items():
            require(choice != b.matches[key] or final.matches[key] == choice,
                    "do not replace an agreed feature match")
        status = "adjudicated"
    rows = {}
    for point, verdict in final.points.items():
        approved = sum(verdict.approved.values())
        claims = len(verdict.approved)
        hits = sorted({m.feature for m in final.matches.values() if m != "none" and m.point == point})
        supportable = len(targets[point])
        rows[point] = {"approved": approved, "claimed": claims, "precision": approved / claims if claims else None,
                       "covered": hits, "supportable": supportable,
                       "coverage": len(hits) / supportable if supportable else None, "flags": verdict.flags}
    return status, rows


def _assess(study, trial, result, mapping, opinions, limits):
    by_blind = {blind_id(study, run): (run, []) for run in trial.runs}
    for opinion in opinions:
        require(opinion.blind_id in by_blind, "unknown or changed masked report")
        by_blind[opinion.blind_id][1].append(opinion)
    primary, sensitivity, flags = {}, {}, {}
    limits.discard("incomplete_review")
    for audit in result["audit"]:
        run, votes = by_blind[audit["blind_id"]]
        targets = study.papers[run.paper].targets
        status, points = _panel_result(run, targets, votes)
        output_status = mapping[run.run_id]["output_status"]
        if run.packet and not points:
            limits.add("incomplete_review")
        if not run.packet:
            status = "no_report"
        approved = sum(x["approved"] for x in points.values()) if points else None
        claims = sum(map(len, run.claims.values())) if run.packet else None
        audit.update(review=status, output_status=output_status, points=points,
                     opinions=[v.model_dump(mode="json") for v in votes],
                     all_relations={"approved": approved, "claimed": claims,
                                    "precision": approved / claims if points and claims else None})
        primary[run.run_id] = sensitivity[run.run_id] = points
        if output_status == "verified_empty":
            # Only the secondary analysis assigns zero coverage to verified nonproduction.
            sensitivity[run.run_id] = {p: {"precision": None, "coverage": 0 if ids else None}
                                       for p, ids in targets.items()}
        issues = flags.setdefault((run.phase, run.arm), Counter())
        for row in points.values():
            issues.update(row["flags"])
    for phase, summary_row in result["phases"].items():
        holdout = summary_row["holdout"]
        paired = _paired(study, phase, "holdout", trial.runs, primary, result["draws"])
        holdout.update(paired)
        extra = _paired(study, phase, "holdout", trial.runs, sensitivity, result["draws"])
        holdout["coverage_including_verified_empty"] = {
            "by_paper": {k: row["coverage"] for k, row in extra["by_paper"].items()},
            "interval": extra["intervals"]["coverage"],
        }
        for arm, data in summary_row["arms"].items():
            data["flagged_points"] = dict(flags.get((phase, arm), {}))
        for metric, row in paired["intervals"].items():
            reason = f"{phase}.{metric}.lower_bound_not_established"
            if row["papers"] != len(paired["by_paper"]) or row["ci95"] is None or row["ci95"][0] < 0:
                limits.add(reason)
            else:
                limits.discard(reason)


def score(path, expected_sha256, checks, ballots, panel, destination):
    """Keep independent ballots separate, retain disputes and never imply a release."""
    require(panel in {"ai", "human"}, "select one review panel")
    anchor = load_json(checked(path, expected_sha256))
    frozen = {name: checked(path.parent / f"{name}.json", sha) for name, sha in anchor["files"].items()}
    study = Study.model_validate(load_json(frozen["study"]))
    trial = _grades(study, Trial.model_validate(load_json(frozen["trial-template"])), checks)
    raw_index = frozen.get("artifact-index")
    opinions, seen = [], set()
    for data in ballots:
        ballot = Ballot.model_validate(data)
        name = ballot.reviewer
        require(ballot.panel == panel and name in {panel + "-" + suffix for suffix in ("a", "b", "judge")}
                and name not in seen, "do not mix review panels or duplicate seats")
        seen.add(name)
        role = "adjudication" if name == panel + "-judge" else "review"
        for vote in ballot.reviews:
            require(vote.reviewer == name and vote.role == role, "ballot identity differs from vote")
            opinions.append(vote)
    # Compute execution/citation checks with the existing evaluator. The paired
    # quality analysis below uses independent match votes, including no match.
    result = evaluate(study, trial, [], artifact_index=raw_index,
                      index_sha256=anchor["files"].get("artifact-index"))
    limits = set(result["limitations"]) | {"limited_holdout_trial_only"}
    _assess(study, trial, result, load_json(frozen["mapping"]), opinions, limits)
    sources = _scoring_source()
    if sources != anchor["scoring_source"]:
        limits.add("scoring_source_changed_since_inventory")
    if panel == "ai":
        limits.add("ai_panel_not_human_review")
    if anchor["index_gaps"]:
        limits.add("incomplete_independent_inventory")
    if result["decision"] != "stop_and_repair":
        result["decision"] = "remain_trial"
    result.update(panel=panel, limitations=sorted(limits), lock_sha256=expected_sha256,
                  scoring_source=sources, locked_scoring_source=anchor["scoring_source"],
                  reviews_sha256=digest([v.model_dump(mode="json") for v in opinions]),
                  index_gaps=anchor["index_gaps"], ballot_sha256=[digest(b) for b in ballots],
                  checks_sha256=digest(checks))
    disputed = {row["blind_id"] for row in result["audit"] if row["review"] == "disputed"}
    judge = panel + "-judge"
    forms = _blank_forms(study, trial, judge, "adjudication")
    adjudicate = {"panel": panel, "reviewer": judge, "reviews": [
        item for item in forms if item["blind_id"] in disputed
    ]}
    destination.mkdir(parents=True, exist_ok=False)
    save(destination / "trial.json", trial)
    save(destination / "checks.json", checks)
    save(destination / "ballots.json", ballots)
    save(destination / "disputes-blank.json", adjudicate)
    save(destination / "assessment.json", result)
    return result
