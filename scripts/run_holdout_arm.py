"""Check or execute one registered paper/condition. Both phases use paid Chat.

Offline selects only the frozen arXiv index. Live also requests public arXiv
metadata. Run in a dedicated process. A claimed directory is never resumed.
"""

from __future__ import annotations

import argparse
import asyncio
from collections import Counter
from contextlib import closing, contextmanager
from dataclasses import replace
from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sqlite3
import sys
import time
from unittest.mock import patch
import urllib.request

import httpx

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]

from backend.env.holdout_budget import guard_holdout_budget, minimum_reservation_usd, require_reserved, summary
from novelty_agent_framework.config import factory, load_application_config
from novelty_agent_framework.config.experiment import prepare_startup, require_preflight
from novelty_agent_framework.core.trajectory import _writer, replay
from novelty_agent_framework.experiments.agent_archive import inspect_archive
from novelty_agent_framework.experiments.agent_study import load_json
from novelty_agent_framework.experiments.holdout_study import ARMS, PAPERS, local, read_registration
from novelty_agent_framework.persistence import _atomic_write_json
from novelty_agent_framework.schemas import PaperInput


MODEL = "gpt-6-luna"
PROFILE = ROOT / "config/profiles/openai-gpt6-luna.json"
CHAT = "https://api.openai.com/v1/chat/completions"
ROLES = ("point_extractor", "search_planner", "researcher", "reviewer", "coordinator")
TERMINAL = {"completed", "failed", "cancelled", "technical_block"}
LOCAL_CONTENT = re.compile(
    r"%PDF-|data:[^,\s]*;base64,|file://|paper-input/snapshots/|"
    r"/(?:home|Users|mnt/[A-Za-z]|tmp|private/tmp)/|(?<![a-z])[a-z]:[\\/]|\\\\wsl[.$]",
    re.I,
)


class Refused(ValueError):
    """Only fixed diagnostic codes can be printed. Exceptions may include paper text."""


def check(condition, code):
    if not condition:
        raise Refused(code)


def now():
    return datetime.now(timezone.utc).isoformat()


def check_public_text(text):
    key = os.getenv("OPENAI_API_KEY")
    check(str(ROOT) not in text and not LOCAL_CONTENT.search(text) and (not key or key not in text),
          "unapproved_local_content")


def configuration(output, arm):
    check(arm in ARMS, "unknown_arm")
    overrides = {name: {"execution_mode": arm} for name in ROLES}
    # Standard generation and review turns include native reads. Reserve room
    # for the model to submit its draft even when it reads segments separately.
    overrides["point_extractor"]["harness"] = {
        "generation_calls": 16, "review_calls": 12, "reading_calls": 12,
    }
    overrides["project"] = {
        "workflow": {"max_rounds": 1, "max_concurrency": 1, "recovery_provider_order": [],
                     "metadata_verification_enabled": True, "metadata_sources": {"arxiv": {"enabled": True}}},
        "runtime_debug": {
            "enabled": True, "trajectory": "approved", "output_root": str(output),
            "archive_root": str(output / "archive"), "max_model_calls": 1200,
            "max_run_model_tokens": 20_000_000, "max_run_seconds": None,
            "max_run_provider_requests": 2048, "max_physical_provider_requests": 384,
            "provider_request_limits_by_stage": {"run_research_task": 384, "validate_evidence": 384},
        },
    }
    overrides["reviewer"].update(max_steps=28, max_tool_calls=24, max_total_read_chars=192_000)
    overrides["researcher"].update(
        harness={"max_turns": 80, "max_total_tool_calls": 64,
                 "per_tool_limits": {"database_search": 10, "reader": 48}},
        tools={
            "web_search": {"enabled": False}, "browser": {"enabled": False},
            "database_search": {
                "active_source": "arxiv", "full_text_limit_per_task": 0, "max_concurrency": 1,
                "providers": {"arxiv": {"enabled": True, "search_transport": "api"},
                              "springer": {"enabled": False}, "sciencedirect": {"enabled": False},
                              "ieee_xplore": {"enabled": False}, "null_catalog": {"enabled": False}},
            },
        },
    )
    config = load_application_config(profile_path=PROFILE, environ={}, overrides=overrides)
    profile = config.models[MODEL]
    check(profile.provider == "openai_compatible" and profile.model == MODEL
          and profile.base_url + "/chat/completions" == CHAT and profile.api_key_env == "OPENAI_API_KEY"
          and all(getattr(config, role).model.alias == MODEL and getattr(config, role).model.reasoning_effort == "none"
                  and getattr(config, role).execution_mode == arm for role in ROLES), "deployment_changed")
    # Split-file defaults may contain other aliases. Do not construct their clients or fallbacks.
    config.models = {MODEL: profile}
    db = config.researcher.tools.database_search
    check({k for k, v in db.providers.items() if v.get("enabled")} == {"arxiv"}, "unexpected_provider")
    require_preflight(config)
    return config


def selected_input(entry):
    # The registration identifies the approved excerpt by byte digest. Never
    # synthesize a prompt from the PDF, intake directory, annotation or protocol.
    raw = entry.input.read(ROOT)
    paper = PaperInput.model_validate(load_json(raw))
    check(paper.paper_id == entry.paper_id and re.fullmatch(r"paper-[0-9a-f]{24}", paper.paper_id),
          "paper_identity_mismatch")
    check(not any((paper.images, paper.tables, paper.equations, paper.references, paper.claimed_contributions))
          and set(paper.metadata) <= {"publication_year"}, "unapproved_input_fields")
    check_public_text(paper.model_dump_json())
    return paper, raw


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def allow_arxiv(request, phase):
    url = request.url
    keys = set(url.params)
    atom = (url.host == "export.arxiv.org" and url.path == "/api/query"
            and keys <= {"search_query", "id_list", "start", "max_results", "sortBy", "sortOrder"}
            and len(keys & {"search_query", "id_list"}) == 1 and len(url.params.multi_items()) == len(keys))
    check(phase == "live" and request.method == "GET" and not request.content
          and url.scheme == "https" and not url.userinfo and url.port is None and not url.fragment
          and request.headers.get("host") == url.host
          and "authorization" not in request.headers and "cookie" not in request.headers
          and atom, "outside_arxiv_scope")
    for value in url.params.values():
        check_public_text(value)


def allow_chat(request):
    check(request.full_url == CHAT and request.get_method() == "POST", "outside_chat_scope")
    body = json.loads(request.data)
    check(body["model"] == MODEL and body.get("reasoning_effort") == "none"
          and body.get("service_tier") == "default", "outside_chat_scope")
    check_public_text(json.dumps(body, ensure_ascii=False))


@contextmanager
def transports(phase):
    """Constrain the project's Chat and retrieval transports, retaining configured TLS."""
    opener = urllib.request.build_opener(NoRedirect())
    original = httpx.HTTPTransport.handle_request

    def chat(request, *, timeout):
        require_reserved(request, validate=allow_chat)
        return opener.open(request, timeout=timeout)

    def arxiv(transport, request):
        allow_arxiv(request, phase)
        return original(transport, request)

    async def reject_async(*args, **kwargs):
        raise Refused("unexpected_async_transport")

    with (patch.object(urllib.request, "urlopen", chat),
          patch.object(httpx.HTTPTransport, "handle_request", arxiv),
          patch.object(httpx.AsyncHTTPTransport, "handle_async_request", reject_async)):
        yield


def retrieval(phase, material, audit):
    from scripts.holdout_snapshot import HoldoutSnapshot, LiveArxiv

    path = local(ROOT, Path(material.path))
    kwargs = {"expected_sha256": material.sha256, "audit_path": audit}
    return (HoldoutSnapshot(path, **kwargs) if phase == "offline"
            else LiveArxiv(snapshot_path=path, preflight=lambda request: allow_arxiv(request, phase), **kwargs))


def directory(base, slot):
    path = base / "runs" / slot["phase"] / slot["paper"] / slot["arm"]
    check(path.resolve() == path, "aliased_run_directory")
    return path


def retrieval_digest(output):
    path = output / "retrieval.jsonl"
    return sha256(path.read_bytes()).hexdigest() if path.exists() else None


def identity(reg, digest, ordinal):
    slot = reg.schedule[ordinal - 1]
    entry = reg.papers[slot["paper"]]
    return {
        **slot, "ordinal": ordinal, "registration_sha256": digest, "paper_id": entry.paper_id,
        "input_sha256": entry.input.sha256, "material_sha256": entry.material.sha256,
        "config_sha256": reg.arms[slot["arm"]].sha256,
        "budget_run_id": f"{digest}:{slot['phase']}:{slot['paper']}:{slot['arm']}",
    }


def check_order(base, reg, digest, ordinal):
    for n, slot in enumerate(reg.schedule, 1):
        path = directory(base, slot)
        if n >= ordinal:
            check(not path.exists(), "slot_already_claimed_or_out_of_order")
            continue
        check((path / "receipt.json").is_file(), "previous_slot_unfinished")
        launch = load_json((path / "launch.json").read_bytes())
        receipt = load_json((path / "receipt.json").read_bytes())
        expected = identity(reg, digest, n)
        check(receipt.get("status") in TERMINAL and all(launch.get(k) == v for k, v in expected.items())
              and all(receipt.get(k) == v for k, v in launch.items())
              and "retrieval_sha256" in receipt and receipt["retrieval_sha256"] == retrieval_digest(path)
              and (receipt.get("budget") or {}).get("ledger_id") == reg.ledger_id, "previous_receipt_mismatch")


def trace_coverage(run, receipt, ledger):
    """Match every dispatched request to its reservation without copying any public or private body."""
    with closing(sqlite3.connect(ledger.as_uri() + "?mode=ro", uri=True)) as db:
        charged = dict(db.execute("SELECT call_id,wire_sha256 FROM calls WHERE run_id=? AND state!='not_dispatched'",
                                  (receipt["budget_run_id"],)))
    bodies, sent, returned, gaps = {}, set(), set(), Counter()
    tools = Counter()
    for event in replay(run, run_id=run.name, paper_id=receipt["paper_id"]):
        key, kind = event.get("request_id"), event["kind"]
        if kind in {"model.request", "model.response_parsed", "tool.request", "tool.finished"} and not event["replayable"]:
            gaps[kind] += 1
        if kind == "model.request":
            bodies[key] = event["payload_sha256"]
        elif kind == "model.transport_invoked":
            sent.add(key)
        elif kind == "model.not_dispatched":
            sent.discard(key)
        elif kind == "model.response_parsed":
            returned.add(key)
        elif kind in ("tool.request", "tool.finished"):
            tools[kind] += 1
    return {"sent": len(sent), "missing_parsed_replies": len(sent - returned), "payload_gaps": dict(gaps),
            "tool_events": dict(tools), "wire_hashes_match": {key: bodies.get(key) for key in sent} == charged}


@contextmanager
def stable_run(output, receipt, *, wait_seconds=300):
    """A late transport may settle its ticket before appending its last event."""
    runs = list((output / receipt["paper_id"] / "runtime").glob("run-*"))
    if not runs:
        yield None
        return
    run, = runs
    receipt["run_id"] = run.name
    deadline = time.monotonic() + wait_seconds
    while True:
        try:
            lease = _writer(run, fresh=False)
            break
        except BlockingIOError:
            if time.monotonic() >= deadline:
                raise Refused("runtime_writer_pending") from None
            time.sleep(0.25)
    with lease:
        yield run


def inspect_result(run, output, receipt, ledger):
    if run is None:
        return False
    receipt["trace"] = trace_coverage(run, receipt, ledger)
    sheet = inspect_archive(run)
    check(sheet["paper"] == receipt["paper_id"] and sheet["roles"] == dict.fromkeys(ROLES, receipt["arm"]),
          "archive_identity_mismatch")
    _atomic_write_json(output / "archive-inspection.json", sheet)
    receipt["artifact_sha256"] = sheet["artifact_sha256"]
    report = sheet["report"] or {}
    return (receipt["trace"]["wire_hashes_match"] and sheet["workflow_status"] == "SUCCESS"
            and report.get("gate_a_passed") is True
            and report.get("gate_b_passed") is True)


def execute_one(registration, registration_sha256, *, phase, paper, arm, execute=False):
    anchor = local(ROOT, Path(registration))
    reg = read_registration(anchor, expected_sha256=registration_sha256, root=ROOT)
    slot = {"phase": phase, "paper": paper, "arm": arm, "repeat": 1}
    check(slot in reg.schedule, "not_registered")
    ordinal = reg.schedule.index(slot) + 1
    launch = identity(reg, registration_sha256, ordinal)
    output = directory(anchor.parent, slot)
    ledger = local(ROOT, Path(reg.ledger_path))
    entry = reg.papers[paper]
    target, raw = selected_input(entry)
    config = configuration(output, arm)
    run_key = launch["budget_run_id"]
    if execute:
        check_order(anchor.parent, reg, registration_sha256, ordinal)
    balance = summary(ledger, run_id=run_key)
    check(balance["ledger_id"] == reg.ledger_id, "ledger_mismatch")
    first = minimum_reservation_usd(config.point_extractor.model.max_tokens)
    if not execute:
        return {**launch, "status": "preflight", "output": output.relative_to(ROOT).as_posix(),
                "available_usd": balance["available_usd"], "first_reservation_usd": first}
    check(not balance["pending"] and not balance["blocked"] and Decimal(balance["available_usd"]) >= Decimal(first),
          "budget_unavailable")
    check(not any(balance["run"][k] for k in ("pending", "unknown", "settled", "blocked", "not_dispatched")),
          "slot_already_metered")
    # Exclusive creation is also the cross-process claim. An interrupted launch
    # without a receipt remains visible and cannot be rerun or silently skipped.
    output.mkdir(parents=True, exist_ok=False)
    launch["hide_input_paths"] = True
    launch["started_at"] = now()
    _atomic_write_json(output / "launch.json", launch)
    receipt = {**launch, "status": "technical_block", "error_type": None, "run_id": None,
               "artifact_sha256": None, "fixture_misses": None, "budget": None}
    completed = False
    try:
        with transports(phase), guard_holdout_budget(ledger, run_id=run_key, ledger_id=reg.ledger_id):
            prepare_startup(config, output_root=output, entrypoint="paper_input",
                            input_contents={"paper-input.json": raw}, runtime_controls=launch)
            with retrieval(phase, entry.material, output / "retrieval.jsonl") as source:
                try:
                    graph = factory.build_standard_full_workflow(
                        config, output_root=output, source_registry=source.registry())
                    graph.point_extractor.harness_config = replace(
                        graph.point_extractor.harness_config, hide_input_paths=launch["hide_input_paths"])
                    validator = source.validator()
                    check(validator is not None, "missing_independent_validator")
                    graph.services = replace(graph.services, validator=validator)
                    graph.validator = validator
                    receipt["status"] = "failed"
                    graph.run(target)
                    completed = True
                finally:
                    if phase == "offline":
                        receipt["fixture_misses"] = source.fixture_misses
    except (KeyboardInterrupt, asyncio.CancelledError) as exc:
        receipt.update(status="cancelled", error_type=type(exc).__name__)
    except Exception as exc:
        receipt["error_type"] = type(exc).__name__
        if isinstance(exc, Refused):
            receipt["reason"] = str(exc)
    finally:
        try:
            with stable_run(output, receipt) as run:
                receipt["budget_started_at"] = now()
                receipt["budget"] = summary(ledger, run_id=run_key)
                receipt["budget_finished_at"] = now()
                check(receipt["budget"]["ledger_id"] == reg.ledger_id, "ledger_mismatch")
                check(not receipt["budget"]["run"]["pending"], "budget_writer_pending")
                try:
                    verified = inspect_result(run, output, receipt, ledger)
                    if completed and verified and not receipt["error_type"] and not receipt["budget"]["blocked"]:
                        receipt["status"] = "completed"
                except Exception as exc:
                    receipt["inspection_error_type"] = type(exc).__name__
                receipt["retrieval_sha256"] = retrieval_digest(output)
                receipt["finished_at"] = now()
                _atomic_write_json(output / "receipt.json", receipt)
        except Exception as exc:
            receipt.update(status="pending", inspection_error_type=type(exc).__name__)
            if isinstance(exc, Refused):
                receipt["reason"] = str(exc)
            _atomic_write_json(output / "pending.json", receipt)
    return receipt


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registration", type=Path, required=True)
    parser.add_argument("--registration-sha256", required=True)
    parser.add_argument("--phase", choices=("offline", "live"), required=True)
    parser.add_argument("--paper", choices=PAPERS, required=True)
    parser.add_argument("--arm", choices=ARMS, required=True)
    parser.add_argument("--execute", action="store_true",
                        help="Claim one scheduled slot and use paid GPT. Live also queries arXiv.")
    args = parser.parse_args(argv)
    os.umask(0o077)
    try:
        check(local(ROOT, args.registration).is_relative_to(ROOT / "outputs/refactor"), "outside_private_outputs")
        result = execute_one(**vars(args))
    except Exception as exc:
        parser.error(str(exc) if isinstance(exc, Refused) else type(exc).__name__)
    print(json.dumps(result, ensure_ascii=False))
    return int(result["status"] not in ("preflight", "completed"))


if __name__ == "__main__":
    raise SystemExit(main())
