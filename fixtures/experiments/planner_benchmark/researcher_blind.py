"""Blind a completed paired Researcher replay and verify its evidence against frozen text."""
import argparse
from collections import Counter
import hashlib
import json
import os
from pathlib import Path
from secrets import SystemRandom
from string import ascii_uppercase
from tempfile import TemporaryDirectory


ROOT = Path(__file__).resolve().parents[3]
WORKFLOWS = ROOT / "outputs/planner_benchmark/workflow"
ARCHIVES = {"dev-01": "20261124T035128490497Z-dev-01", "dev-02": "20261124T035102564616Z-dev-02"}


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def select(value, *names):
    return {name: value[name] for name in names if name in value}


def candidates_for(archive, references, sources_dir):
    """Only the records selected for this task can contribute readable materials."""
    discovery, = [b for b in archive["research_bundles"] if b["search_executions"]]
    catalog = load(references / "list.json")
    candidates = []
    source_texts = {}
    for record in discovery["source_records"]:
        rid, wid = record["source_record_id"], record["work_id"]
        item = select(record, "source_record_id", "work_id", "title", "publication_year", "identifiers",
                      "external_id", "landing_url")
        item["sources"] = []
        for artifact in catalog["artifacts"]:
            if (artifact["source_record_id"], artifact["work_id"]) != (rid, wid):
                continue
            if artifact["role"] not in {"abstract", "extracted_text"}:
                continue
            material = (references / artifact["relative_path"]).resolve(strict=True)
            if not material.is_relative_to(references.resolve()):
                raise ValueError("Material path outside the frozen reference store")
            data = material.read_bytes()
            digest = sha(data)
            if digest != artifact["sha256"] or len(data) != artifact["byte_size"]:
                raise ValueError(f"Frozen source integrity check failed: {artifact['artifact_id']}")
            target = sources_dir / f"{digest}.txt"
            if not target.exists():
                target.write_bytes(data)
            elif sha(target.read_bytes()) != digest:
                raise ValueError(f"Invalid existing blinded source: {target.name}")
            aid = artifact["artifact_id"]
            source_texts[aid] = (wid, data.decode("utf-8"))
            item["sources"].append({**select(artifact, "artifact_id", "role", "content_extent", "version_label"),
                                    "path": f"sources/{target.name}", "sha256": digest})
        if not any(a["role"] == "abstract" for a in item["sources"]):
            raise ValueError(f"Missing frozen abstract for {rid}")
        candidates.append(item)
    return candidates, source_texts


def check_slice(row, texts, start, end, quote):
    source = texts.get(row["artifact_id"])
    if source is None or source[0] != row["work_id"]:
        return False
    text = source[1]
    return (type(start) is int and type(end) is int and 0 <= start < end <= len(text)
            and text[start:end] == quote)


def public_actions(actions, works):
    """Separate pre-dispatch decisions from dispatched calls, without option labels."""
    safe = []
    for action in actions:
        args = action["arguments"]
        if action["tool"] == "database_search" and args.get("full_text_source_record_ids"):
            ids = list(args["full_text_source_record_ids"])
            safe.append({"tool": "request_full_text", "source_record_ids": ids, "work_ids": [works[r] for r in ids],
                         **select(action, "succeeded", "artifact_ids")})
        elif action["tool"] == "reader":
            safe.append({"tool": "reader", **select(args, "artifact_id", "char_start", "max_chars"),
                         **select(action, "succeeded")})
        elif action["tool"] in {"_stop", "_skip"}:
            safe.append({"tool": action["tool"]})
    return safe


def blind_result(result, choices, actions, candidates, texts):
    """Expose only factual tool actions, manuscript text and the Researcher's scientific output."""
    works = {c["source_record_id"]: c["work_id"] for c in candidates}
    receipts = {}
    reads = []
    for raw in result.get("read_results", []):
        read = select(raw, "read_id", "work_id", "artifact_id", "role", "char_start", "char_end", "has_more")
        read["exact"] = check_slice(raw, texts, raw["char_start"], raw["char_end"], raw["text"])
        receipts[raw["read_id"]] = read
        reads.append(read)

    evidence = []
    for raw in result.get("evidence", []):
        loc = raw.get("locator") or {}
        start, end = loc.get("char_start"), loc.get("char_end")
        rid = (raw.get("provenance") or {}).get("read_id")
        read = receipts.get(rid)
        exact = check_slice(raw, texts, start, end, raw["quote"])
        bound = bool(exact and read and read["exact"] and read["artifact_id"] == raw["artifact_id"]
                     and read["work_id"] == raw["work_id"] and read["char_start"] <= start < end <= read["char_end"])
        evidence.append({**select(raw, "evidence_id", "work_id", "artifact_id", "quote", "interpretation"),
                         "char_start": start, "char_end": end, "read_id": rid, "exact": exact,
                         "in_recorded_read": bound})

    decisions = public_actions(choices, works)
    dispatched = public_actions(actions, works)
    cards = [select(card, "card_id", "document_title", "main_contribution", "overlaps", "differences",
                    "evidence_ids", "cited_by_paper", "possible_baseline", "relevance", "confidence")
             for card in result.get("evidence_cards", [])]
    audit = [select(row, "work_id", "source_record_id", "status", "artifact_ids", "read_ids", "card_ids")
             for row in result.get("candidate_audit", [])]
    counts = Counter(read["role"] for read in reads)
    acquired = {artifact["work_id"] for bundle in result.get("research_bundles", [])
                if not bundle["search_executions"] for artifact in bundle["artifacts"]
                if artifact["role"] == "extracted_text"}
    issues = [select(item, "code", "execution_status", "conclusion_effect")
              for item in result.get("execution_failures", [])]
    diagnostics = {
        "empty_draft_submitted": any(w.startswith("no evidence:") for w in result.get("warnings", [])),
        "initial_card_rejection_codes": dict(Counter(r["code"] for r in result.get("card_build_rejections", []))),
        "correction_rejection_codes": dict(Counter(r["code"] for r in result.get("card_correction_rejections", []))),
        "correction_failure_code": (result.get("card_correction_failure") or {}).get("code"),
        "harness_diagnostic_codes": dict(Counter(r["code"] for r in result.get("harness_diagnostics", []))),
    }
    metrics = {"selected_full_text_works": sorted({w for row in decisions for w in row.get("work_ids", [])}),
               "dispatched_full_text_works": sorted({w for row in dispatched for w in row.get("work_ids", [])}),
               "acquired_full_text_works": sorted(acquired),
               "read_full_text_works": sorted({r["work_id"] for r in reads if r["role"] == "extracted_text"}),
               "read_abstract_works": sorted({r["work_id"] for r in reads if r["role"] == "abstract"}),
               "read_chars": sum(read["char_end"] - read["char_start"] for read in reads),
               "read_segments": dict(counts), "cards": len(cards), "evidence": len(evidence),
               "exact_evidence": sum(e["exact"] for e in evidence),
               "evidence_in_recorded_reads": sum(e["in_recorded_read"] for e in evidence)}
    return {"status": result["status"], "choices": decisions, "actions": dispatched, "reads": reads, "candidate_audit": audit,
            "cards": cards, "evidence": evidence, "execution_issues": issues, "finalization": diagnostics,
            "metrics": metrics}


def scheduled_arms(orders, task_index):
    arms = []
    for model, tasks in orders.items():
        for condition in tasks[task_index]:
            # The original two-condition replay recorded Boolean switches.
            if isinstance(condition, bool):
                condition = "routes" if condition else "control"
            arms.append(f"{model}-{condition}")
    if not arms or len(arms) > len(ascii_uppercase) or len(set(arms)) != len(arms):
        raise ValueError("Expected distinct scheduled runs, with at most 26 responses per task")
    return arms


def explicit_guidance_cues(request, response, arms):
    """Flag scientific prose that explicitly identifies a model, arm or exact planner instruction."""
    prose = [select(c, "main_contribution", "overlaps", "differences") for c in response["cards"]]
    prose.extend(e.get("interpretation") for e in response["evidence"])
    text = json.dumps(prose, ensure_ascii=False).casefold()
    tokens = ["qwen", "gpt-6-luna", "verify_on_read", "route_hits", "reading_guidance", *arms]
    flags = [t for t in tokens if t.casefold() in text]
    for route in request["search_plan"]["strategies"]:
        for name in ("purpose", "verify_on_read"):
            value = route.get(name)
            if value and len(value) > 20 and value.casefold() in text:
                flags.append(f"verbatim_{name}")
    return sorted(set(flags))


def freeze_task(run, case, base, arms, hub, folder, sources):
    """Publish the packet and its private label assignment together, once per task."""
    point = base["novelty_point_id"]
    candidates, texts = candidates_for(base, hub / case / "references", sources)
    responses, arm_by_label, visible_cues = {}, {}, {}
    common_scope = None
    SystemRandom().shuffle(arms)
    for label, arm in zip(ascii_uppercase, arms):
        trial = run / "private" / arm / case / point
        request = load(trial / "request.json")
        result = load(trial / "result.json")
        task = select(request["research_task"], "task_id", "novelty_point_id", "language", "description", "task_type")
        novelty_point = select(request["novelty_point"], "point_id", "claim", "technical_features")
        if (novelty_point["point_id"], task["task_id"]) != (point, base["task_id"]):
            raise ValueError("Frozen request belongs to a different novelty point or task")
        if (result["novelty_point_id"], result["task_id"]) != (point, base["task_id"]):
            raise ValueError("Result belongs to a different novelty point or task")
        scope = {"case": case, "task": task, "novelty_point": novelty_point}
        if common_scope is not None and scope != common_scope:
            raise ValueError("Task or novelty point differs between paired conditions")
        common_scope = scope
        responses[label] = blind_result(result, load(trial / "choices.json"), load(trial / "actions.json"),
                                        candidates, texts)
        cues = explicit_guidance_cues(request, responses[label], arms)
        if cues:
            visible_cues[label] = cues
        arm_by_label[label] = arm
    with TemporaryDirectory(dir=folder.parent) as temp:
        staging = Path(temp) / "task"
        staging.mkdir()
        packet = staging / "packet.json"
        save(packet, {**common_scope, "candidates": candidates, "responses": responses})
        save(staging / "key.json", {"case": case, "point": point, "arm_by_label": arm_by_label,
                                   "reported_guidance_cues": visible_cues,
                                   "packet_sha256": sha(packet.read_bytes())})
        staging.rename(folder)


def write_packets(run, hub, workflow_root=WORKFLOWS, *, ready_only=False):
    private = run / "private"
    blind = run / "blind"
    key_path = private / "blind-key.json"
    if key_path.exists():
        raise FileExistsError("This run already has a complete blinding key")
    orders = load(private / "orders.json")
    tasks = [(case, task_file) for case, name in ARCHIVES.items()
             for task_file in sorted((workflow_root / name / "runs/0001" / case).glob("research-runs/*/T-1/attempt-1.json"))]
    if len(tasks) != 4 or any(len(order) != len(tasks) for order in orders.values()):
        raise ValueError("Run schedule disagrees with the four expected tasks")
    ready = []
    for index, (case, path) in enumerate(tasks):
        base = load(path)
        point = base["novelty_point_id"]
        arms = scheduled_arms(orders, index)
        pending = [arm for arm in arms
                   if any(not (private / arm / case / point / filename).is_file()
                          for filename in ("result.json", "request.json", "choices.json", "actions.json"))]
        if pending:
            if ready_only:
                continue
            raise FileNotFoundError(f"Missing results for {case}/{point}: {pending}")
        ready.append((case, base, arms))
    if not ready:
        return blind
    frozen = private / "blind-tasks"
    key = {}
    with TemporaryDirectory(dir=run) as temp:
        staged_blind = Path(temp) / "blind"
        sources = staged_blind / "sources"
        sources.mkdir(parents=True)
        staged_tasks = Path(temp) / "tasks"
        staged_tasks.mkdir()
        for case, base, arms in ready:
            point = base["novelty_point_id"]
            stem = f"task-{case}-{point}"
            folder = frozen / stem
            public = blind / f"{stem}.json"
            if not folder.exists():
                folder = staged_tasks / stem
                freeze_task(run, case, base, arms, hub, folder, sources)
            elif not public.exists():
                candidates_for(base, hub / case / "references", sources)
            entry = load(folder / "key.json")
            if set(entry["arm_by_label"].values()) != set(arms):
                raise ValueError(f"Run schedule changed for already frozen {case}/{point}")
            packet = public if public.exists() else folder / "packet.json"
            if sha(packet.read_bytes()) != entry["packet_sha256"]:
                raise ValueError("Blind packet differs from its frozen hash")
            if not public.exists():
                os.link(packet, staged_blind / public.name)
            key[public.name] = entry
        # All selected material and trial files have been checked before publication.
        frozen.mkdir(exist_ok=True)
        for directory in staged_tasks.iterdir():
            directory.rename(frozen / directory.name)
        if not blind.exists():
            staged_blind.rename(blind)
        else:
            for source in sources.iterdir():
                if not (blind / "sources" / source.name).exists():
                    source.rename(blind / "sources" / source.name)
            for packet in staged_blind.glob("*.json"):
                packet.rename(blind / packet.name)
        if len(key) == len(tasks):
            index_file = Path(temp) / "blind-key.json"
            save(index_file, key)
            index_file.rename(key_path)
    return blind


def nonexact_evidence(response, source_paths):
    differences = []
    reads = {r["read_id"]: r for r in response["reads"]}
    for evidence in response["evidence"]:
        if evidence["exact"]:
            continue
        start, end = evidence["char_start"], evidence["char_end"]
        path = source_paths.get(evidence["artifact_id"])
        original = ""
        if path and start is not None and end is not None:
            original = path.read_bytes().decode("utf-8")[start:end]
        quoted = evidence["quote"]
        if " ".join(original.split()) == " ".join(quoted.split()):
            difference = "whitespace"
        elif original.replace("\u2019", "'") == quoted.replace("\u2019", "'"):
            difference = "apostrophe"
        else:
            difference = "other"
        read = reads.get(evidence["read_id"])
        in_range = bool(read and read["exact"] and read["artifact_id"] == evidence["artifact_id"]
                        and read["work_id"] == evidence["work_id"] and start is not None and end is not None
                        and read["char_start"] <= start < end <= read["char_end"])
        differences.append({"evidence_id": evidence["evidence_id"], "difference": difference,
                            "coordinates_within_verified_read": in_range})
    return differences


def record_run(run, hub, destination):
    """Publish compact trial accounting separately from the evaluator's packets."""
    if destination.exists():
        raise FileExistsError(destination)
    private = run / "private"
    labels = load(private / "blind-key.json")
    record = {"schema_version": 1, "experiment": run.name,
              "frozen_materials_sha256": sha((hub / "freeze.json").read_bytes()),
              "source_files_manifest_sha256": sha((private / "source-file-hashes.json").read_bytes()),
              "initial_projections_sha256": sha((private / "input-audit.json").read_bytes()),
              "metric_definitions": {
                  "selected_full_text_works": "Distinct works chosen before a tool dispatch budget check.",
                  "dispatched_full_text_works": "Distinct works for which acquisition actually executed.",
                  "read_full_text_works": "Distinct works with a recorded extracted_text read.",
                  "exact_evidence": "Unaltered quote matches the named work and artifact slice.",
                  "evidence_in_recorded_reads": "Exact quote also lies within its named and verified Reader receipt.",
                  "nonexact_evidence": "Character differences and read-range checks reported independently of semantics.",
                  "reported_tokens": "Sum of available per-call usage receipts. Missing usage has unknown cost.",
              },
              "model_arm_orders": load(private / "orders.json"), "models": {}, "tasks": []}
    if (private / "replay-config.json").exists():
        record["replay_config_sha256"] = sha((private / "replay-config.json").read_bytes())
    for filename, key in labels.items():
        packet_file = run / "blind" / filename
        if sha(packet_file.read_bytes()) != key["packet_sha256"]:
            raise ValueError("Blind packet hash changed before archival")
        packet = load(packet_file)
        source_paths = {a["artifact_id"]: packet_file.parent / a["path"]
                        for candidate in packet["candidates"] for a in candidate["sources"]}
        case, point = key["case"], key["point"]
        task = {**select(key, "case", "point", "packet_sha256", "reported_guidance_cues"),
                "packet": filename, "trials": []}
        task["candidates"] = [{**select(c, "work_id", "external_id", "title"),
                               "sources": [select(a, "artifact_id", "role", "sha256") for a in c["sources"]]}
                              for c in packet["candidates"]]
        for label, arm in key["arm_by_label"].items():
            stage = private / arm / case / point
            stats = load(stage / "metrics.json")
            if "fields" in stats:
                conditions = record.setdefault("conditions", {})
                if conditions.setdefault(stats["condition"], stats["fields"]) != stats["fields"]:
                    raise ValueError("A named visibility condition changed between trials")
            calls = load(stage / "calls.json") if stats["calls"] else []
            if len(calls) != stats["calls"]:
                raise ValueError("Incomplete call accounting")
            model = arm.split("-")[0]
            if calls:
                first = load(stage / "calls/01.request.json")
                config = {"model": stats["model"], "configuration": stats["configuration"],
                          "model_request_options": select(first, "temperature", "max_tokens", "max_completion_tokens",
                                                          "top_p", "reasoning_effort", "enable_thinking")}
                if record["models"].setdefault(model, config) != config:
                    raise ValueError("Trial configuration changed across tasks or conditions")
            tokens = {}
            for name in ("prompt_tokens", "completion_tokens", "total_tokens"):
                values = [call["usage"][name] for call in calls if isinstance((call.get("usage") or {}).get(name), int)]
                if values:
                    tokens[name] = sum(values)
            response = packet["responses"][label]
            receipts = {r["read_id"]: r for r in response["reads"]}
            citations = [{**select(e, "evidence_id", "work_id", "artifact_id", "read_id", "char_start", "char_end",
                                   "quote", "exact", "in_recorded_read"),
                          "read_bounds": select(receipts.get(e["read_id"], {}), "char_start", "char_end")}
                         for e in response["evidence"]]
            task["trials"].append({"arm": arm, "label": label, "status": response["status"],
                                   **select(stats, "condition", "started_utc", "seconds", "calls", "unhandled_error"),
                                   "returned_models": sorted({c["returned_model"] for c in calls if c.get("returned_model")}),
                                   "failed_calls": sum("error" in c for c in calls), "reported_tokens": tokens,
                                   "calls_without_total_tokens": sum((c.get("usage") or {}).get("total_tokens") is None
                                                                     for c in calls),
                                   "execution_issues": response["execution_issues"], "finalization": response["finalization"],
                                   "nonexact_evidence": nonexact_evidence(response, source_paths),
                                   "card_citations": [select(c, "card_id", "document_title", "evidence_ids")
                                                      for c in response["cards"]],
                                   "citations": citations,
                                   **response["metrics"]})
        task["first_wire_audit"] = {model: load(private / f"{model}-wire-audit.json")[f"{case}/{point}"]
                                    for model in ("qwen", "luna")}
        record["tasks"].append(task)
    save(destination, record)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, required=True)
    parser.add_argument("--hub", type=Path, required=True)
    parser.add_argument("--record", type=Path, help="After blinding, write a technical record to this new file")
    parser.add_argument("--publish-ready", action="store_true", help="Publish each fully completed task using persistent labels")
    options = parser.parse_args()
    if options.record:
        record_run(options.run, options.hub, options.record)
    else:
        print(write_packets(options.run, options.hub, ready_only=options.publish_ready))
