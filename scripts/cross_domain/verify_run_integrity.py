"""Check independent terminal and startup evidence without exporting private paths."""

from __future__ import annotations

import argparse
from collections import Counter
from pathlib import Path
import hashlib
import json
import unicodedata


DEFAULT = Path(__file__).resolve().parents[2]
COMPLETED_STATES = frozenset(
    ("completed", "budget_exhausted", "context_limited", "technical_failed", "failed", "interrupted")
)


def rows(path):
    with path.open(encoding="utf8") as file:
        return [json.loads(line) for line in file if line.strip()]


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def digest(path):
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def startup_check(physical, run_id, spec, receipt):
    startup = physical / "workflow/startup"
    manifest = startup / "manifest.json"
    if not manifest.is_file():
        if receipt["status"] == "completed":
            raise ValueError(f"Completed run missing startup manifest: {run_id}")
        return {"startup_present": False}, None
    data = read(manifest)
    files = data["snapshot_files"]
    environment = data["environment"]
    runtime_environment = {
        "python": environment.get("python"),
        "platform": environment.get("platform"),
        "packages": environment.get("installed_packages"),
    }
    environment_sha256 = hashlib.sha256(json.dumps(runtime_environment, sort_keys=True).encode("utf8")).hexdigest()
    for name, expected in files.items():
        archive_file = (startup / name).resolve()
        if not archive_file.is_relative_to(startup) or not archive_file.is_file() or digest(archive_file) != expected:
            raise ValueError(f"Invalid native startup snapshot in {run_id}")
    original = physical / "workflow/input/paper.pdf"
    if not original.is_file() or digest(original) != spec["pdf_sha256"]:
        raise ValueError(f"Original PDF differs from registration in {run_id}")
    sources = data["code"]["python_sources_sha256"]
    if sources != receipt["production_source_sha256"] or data["effective_config_sha256"] != receipt["effective_config_sha256"]:
        raise ValueError(f"Startup hashes disagree with terminal receipt in {run_id}")
    if receipt["profile_sha256"] != spec["profile_sha256"] or data["secret_values_included"] is not False:
        raise ValueError(f"Frozen configuration/secret boundary invalid in {run_id}")
    effective = read(startup / "effective-config.json")
    debug = effective["project"]["runtime_debug"]
    cap = debug.pop("max_model_calls")
    if cap != spec["max_calls"] or cap != receipt["max_calls"]:
        raise ValueError(f"Effective workflow budget disagrees with the registered run in {run_id}")
    controls = data["runtime_controls"]
    strategy = spec.get("planner_policy", "A")
    if controls["physical_model_call_limit"] != cap or receipt.get("planner_policy", "A") != strategy:
        raise ValueError(f"Startup controls disagree with recorded dispatch: {run_id}")
    declared = {k: v for k, v in spec.items() if k.startswith("planner_policy")}
    effective_policy = {k: v for k, v in controls.items() if k.startswith("planner_policy")}
    if effective_policy != declared or any(receipt.get(k) != v for k, v in declared.items()):
        raise ValueError(f"Strategy executable, prompt, or schema differs from registration: {run_id}")
    if declared:
        proof = physical / "strategy-condition.json"
        if read(proof) != {"run_id": run_id, **declared}:
            raise ValueError(f"Missing FB4 worker proof: {run_id}")
    for name in ("output_root", "archive_root"):
        debug.pop(name, None)
    effective["project"]["processing"].pop("mineru_work_root", None)
    policy_digest = hashlib.sha256(json.dumps(effective, sort_keys=True).encode("utf8")).hexdigest()
    return {
        "startup_present": True,
        "validated_snapshot_files": len(files),
        "snapshot_sha256": digest(manifest),
        "source_sha256": sources,
        "prompt_sha256": receipt["prompt_fingerprints_sha256"],
        "profile_as_executed_sha256": receipt["profile_sha256"],
        "repository_status_dirty": data["code"]["dirty"],
        "environment_sha256": environment_sha256,
        "actual_model_call_cap": cap,
        "planner_policy": strategy,
        "strategy_controls": effective_policy,
        "normalized_policy_sha256_ignoring_budget": policy_digest,
    }, runtime_environment


def route_handoff(physical):
    counts = Counter()
    routing = Counter()
    route_fields = ("level", "expression", "description", "verify_on_read")
    for path in physical.glob("workflow/*/runtime/*/stages/*_research_card/input.json"):
        context = read(path).get("route_context", {})
        scope = context.get("scope")
        scope = scope if scope in ("work_bound", "task_reference") else "missing_or_unexpected"
        count = len(context.get("routes", []))
        counts[scope] += 1
        routing[count] += 1
        for route in context.get("routes", []):
            counts["route_rows"] += 1
            if all(route.get(field) for field in route_fields):
                counts["route_rows_all_context_fields_present"] += 1
    return {"per_card_context": dict(counts), "routes_per_card_distribution": dict(routing)}


def normalize_title(title):
    folded = unicodedata.normalize("NFKC", title).casefold()
    return " ".join("".join(char if char.isalnum() else " " for char in folded).split())


def target_identity_facts(physical, independent):
    path = next(iter(sorted(physical.glob("workflow/*/runtime/*/stages/*_run_research_task/input.json"))), None)
    if path is None:
        return None
    identity = read(path).get("target_identity")
    if not isinstance(identity, dict):
        return {"identity_present": False}
    actual, expected = identity.get("title"), independent.get("target_title")
    return {
        "identity_present": True,
        "title_present": bool(actual),
        "identifier_count": len(identity.get("identifiers", [])),
        "author_count": len(identity.get("authors", [])),
        "alternate_title_count": len(identity.get("alternate_titles", [])),
        "normalized_title_matches_evaluator": normalize_title(actual) == normalize_title(expected)
        if isinstance(actual, str) and isinstance(expected, str) and actual.strip() and expected.strip() else None,
    }


def verify(root, allow_partial, *, docs=None, expected_matrix=None):
    docs = docs or root / "docs/experiments/cross-domain-generalization"
    expected_matrix = expected_matrix or {"P1": 17, "P2": 10, "P3": 17}
    expected_runs = sum(expected_matrix.values())
    plan = rows(docs / "assignments.jsonl")
    public_runs = rows(docs / "runs.jsonl")
    registered = {row["run_id"]: row for row in plan}
    adjustment = docs / "budget-adjustments.jsonl"
    raised = rows(adjustment) if adjustment.is_file() else []
    supplemental = docs / "budget-recovery-assignments.jsonl"
    additional = rows(supplemental) if supplemental.is_file() else []
    extra_runs = docs / "budget-recovery-runs.jsonl"
    extra_receipts = rows(extra_runs) if extra_runs.is_file() else []
    identities = {item["sample_id"]: item for item in read(docs / "evaluator-target-identities.json")["samples"]}
    if (len(registered) != expected_runs or {r["run_id"] for r in public_runs} != registered.keys()
            or len(public_runs) != expected_runs):
        raise ValueError("Run register and public dispositions disagree")
    if Counter(row["phase"] for row in plan) != expected_matrix:
        raise ValueError("Unexpected phase registration")
    amendments = {row["run_id"]: row for row in raised}
    supplements = {row["run_id"]: row for row in additional}
    if (not amendments.keys() <= registered.keys() or supplements.keys() & registered.keys()
            or {row["run_id"] for row in extra_receipts} != supplements.keys()):
        raise ValueError("Unexpected budget amendments or supplemental recovery records")
    strategy_index = docs / "strategy-adjustments.jsonl"
    strategies = {row["run_id"]: row for row in rows(strategy_index)} if strategy_index.is_file() else {}
    for run_id, row in strategies.items():
        if (row.get("planner_policy") != "FB4" or run_id not in amendments
                or any(row.get(k) != value for k, value in amendments[run_id].items())):
            raise ValueError(f"Strategy amendment changes a prior allocation: {run_id}")
    if strategies:
        transition = read(docs / "strategy-transition.json")
        if (transition["amendments_sha256"] != digest(strategy_index)
                or transition["new_conditions"] != len(strategies)
                or set(transition["assigned_at_switch"]) | strategies.keys() != registered.keys() | supplements.keys()
                or set(transition["assigned_at_switch"]) & strategies.keys()):
            raise ValueError("Strategy amendments do not match the recorded cutover inventory")
    original = registered.copy()
    registered.update(amendments)
    registered.update(strategies)
    registered.update(supplements)
    disposition = Counter()
    actual_caps = Counter()
    policy_hashes = Counter()
    strategy_counts = Counter()
    source_digests = Counter()
    prompt_digests = Counter()
    environments = {}
    http = Counter()
    details = []
    for record in public_runs + extra_receipts:
        run_id = record["run_id"]
        spec = registered[run_id]
        physical = root / spec["run_private_root"]
        state = record["status"]
        nominal = run_id in original
        disposition[(nominal, state)] += 1
        scoped = {"run_id": run_id, "phase": spec["phase"], "status": state, "nominal": nominal}
        scoped["registered_planner_policy"] = spec.get("planner_policy", "A")
        if not nominal:
            scoped["recovery_of"] = spec["recovery_of"]
        receipt_path = physical / "terminal.json"
        if receipt_path.is_file():
            receipt = read(receipt_path)
            if receipt["run_id"] != run_id or receipt["status"] != state or state not in COMPLETED_STATES:
                raise ValueError(f"Native and public dispositions disagree in {run_id}")
            strategy_counts[(spec["phase"], receipt.get("planner_policy", "A"))] += 1
            facts, environment = startup_check(physical, run_id, spec, receipt)
            scoped.update(facts)
            scoped["card_route_context"] = route_handoff(physical)
            scoped["subject_identity_input"] = target_identity_facts(physical, identities.get(spec["sample_id"], {}))
            if environment:
                environments[scoped["environment_sha256"]] = environment
            if scoped["startup_present"]:
                source_digests[scoped["source_sha256"]] += 1
                prompt_digests[scoped["prompt_sha256"]] += 1
                actual_caps[(nominal, scoped["actual_model_call_cap"])] += 1
                policy_hashes[(spec["model_family"], scoped["normalized_policy_sha256_ignoring_budget"])] += 1
        elif state in COMPLETED_STATES or (not allow_partial and state != "blocked_model"):
            raise ValueError(f"No terminal receipt or explicit model unavailability in {run_id}")
        requests = physical / "provider-http.jsonl"
        if requests.is_file():
            for request in rows(requests):
                source = request["source_id"]
                operation = request["operation"]
                if source == "springer" or (operation == "discovery_search" and source != "arxiv"):
                    raise ValueError(f"Out-of-scope Provider operation in {run_id}")
                http[(source, operation, str(request["status_code"]))] += 1
        details.append(scoped)
    return {
        "registered_nominal_runs": len(plan), "registered_budget_recoveries": len(additional),
        "states": {f"{'nominal' if nominal else 'supplemental'}/{state}": count
                   for (nominal, state), count in disposition.items()},
        "actual_cap_counts": {f"{'nominal' if nominal else 'supplemental'}/{cap}": count
                              for (nominal, cap), count in actual_caps.items()},
        "executed_planner_policy_counts": {f"{phase}/{policy}": n
                                           for (phase, policy), n in strategy_counts.items()},
        "normalized_model_policy_fingerprints": {f"{family}/{digest}": count
                                                  for (family, digest), count in policy_hashes.items()},
        "source_fingerprints": dict(source_digests), "prompt_fingerprints": dict(prompt_digests),
        "runtime_environments": environments,
        "provider_http": [{"provider": p, "operation": o, "http_status": s, "count": n}
                          for (p, o, s), n in sorted(http.items())],
        "runs": details,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=DEFAULT)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--allow-partial", action="store_true")
    args = parser.parse_args()
    report = verify(args.root.resolve(), args.allow_partial)
    result = json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if args.output is None:
        print(result, end="")
    else:
        args.output.write_text(result, encoding="utf8")


if __name__ == "__main__":
    main()
