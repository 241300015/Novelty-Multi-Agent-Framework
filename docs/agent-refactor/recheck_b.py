"""Reproduce the B development audit from the six local archives, without network access.

Run from the agent-refactor root with PYTHONPATH=backend/src:. and dotenv disabled.
Only the derived counts, identifiers and digests go to stdout. No paper is embedded.
"""

import hashlib
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

from novelty_agent_framework.experiments.agent_archive import inspect_archive
from novelty_agent_framework.report_inputs import load_verified_report_inputs
from scripts.estimate_agent_smoke_cost import estimate


ROOT = Path("outputs/refactor")
GROUPS = (
    "live-b-abstract/standard/0001", "live-b-abstract/legacy/0001",
    "live-b-fb4/standard/0001", "live-b-fb4/legacy/0001",
    "live-b-fb4/standard/0002", "live-b-fb4/legacy/0002",
)


def read(path):
    return json.loads(path.read_bytes())


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check_quote(workspace, files, ref):
    """Check a structural reference against the sealed catalog and local text version."""
    entry = ref["catalog"]
    if not entry:
        return "unknown_catalog"
    name, index = entry["origin"].split("#/artifacts/")
    catalog = json.loads(files[name])
    item = catalog["artifacts"][int(index)]
    assert item["work_id"] == ref["work"] and item["artifact_id"] == ref["artifact"]
    record, = [r for r in catalog["source_records"]
               if r["source_record_id"] == item["source_record_id"] and r["work_id"] == item["work_id"]]
    if item["role"] == "abstract" and item["source_field"] == "abstract":
        raw = record["abstract"].encode()
    elif item["role"] == "extracted_text":
        base = (workspace / name).parent.resolve()
        path = (base / item["relative_path"]).resolve()
        assert base.is_relative_to(workspace.resolve()) and path.is_relative_to(base)
        raw = path.read_bytes()
    else:
        return "unsupported"
    assert sha(raw) == item["sha256"] == entry["artifact_hash"]
    if ref["artifact_hash"]:
        assert ref["artifact_hash"] == sha(raw)
    text = raw.decode("utf-8")
    loc = ref["locator"]
    start, end = loc["char_start"], loc["char_end"]
    assert type(start) is type(end) is int and 0 <= start < end <= len(text)
    return "exact" if sha(text[start:end].encode()) == ref["quote_sha256"] else "mismatch"


def report_summary(workspace, report):
    _, files = load_verified_report_inputs(workspace)
    points = report["points"]
    refs = [(path, r) for point in points.values() for path, r in point["references"].items()]
    checks = Counter(check_quote(workspace, files, r) for _, r in refs)
    quote_check = {
        "structural_paths": len(refs),
        "distinct_origins": len({r["origin"] for _, r in refs}),
        "comparison_paths": sum("/feature_comparisons/" in path for path, _ in refs),
        "checks": dict(checks),
    }
    return {
        "fb4_totals": json.loads(files["retrieval-plans.json"]).get("fb4_totals"),
        "structure": {
            "distinct_artifacts": len({(r["namespace"], r["artifact"]) for _, r in refs}),
            "failure_codes": dict(Counter(f["code"] for f in report["failures"])),
        },
        "report": {
            "gate_a": report["gate_a_passed"], "gate_b": report["gate_b_passed"],
            "source_cards": report["report_source_card_count"],
            "points": {k: {field: v[field] for field in ("review_status", "verdict", "incomplete_reason")}
                       for k, v in points.items()},
            "report_sha256": sha(files["report.json"]), "quote_check": quote_check,
        },
    }


def additions(bundle, step):
    """Recompute the difference inside the same provider batch before counting distinct keys."""
    if step["stage"] != "deepening" or not step["execution_id"]:
        assert not step["additional_keys"] and not step["additional_selected_keys"]
        return set(), set()

    def hits(stage, ident):
        row, = [e for e in bundle["search_executions"] if e["execution_id"] == ident]
        p = row["parameters"]
        assert row["source_id"] == step["source_id"] and p["stage"] == stage
        assert all(p[k] == step[k] for k in ("search_id", "base_strategy", "task_id", "novelty_point_id"))
        if stage == "deepening":
            assert p["trigger_execution_id"] == step["trigger_execution_id"]
        return p["observed_hits"]

    prior = {h["candidate_key"] for h in hits("pair", step["trigger_execution_id"])}
    deep = hits("deepening", step["execution_id"])
    added = {h["candidate_key"] for h in deep} - prior
    visible = {h["candidate_key"] for h in deep if h["selection"] == "selected"} & added
    assert added == set(step["additional_keys"]) and visible == set(step["additional_selected_keys"])
    return added, visible


def task_summary(workspace, sheet):
    tasks, steps, logical = [], [], Counter()
    keys = {"additional_keys": [], "additional_selected_keys": []}
    for key, receipt in sheet["tasks"].items():
        point, task, number = key.split("/")
        path = workspace / "research-runs" / point / task / f"attempt-{number}.json"
        if not path.exists():
            assert not sheet["report"]
            tasks.append({"attempt": key, "status": None})
            continue
        raw = path.read_bytes()
        data = json.loads(raw)
        assert data["task_id"] == task and data["novelty_point_id"] == point
        if sheet["report"]:
            assert receipt["matches_stage_result"] is True
        tasks.append({
            "attempt": key, "status": data["status"], "cards": len(data["evidence_cards"]),
            "result_sha256": sha(raw), "sealed": sheet["report"] is not None,
            "stage_match": receipt["matches_stage_result"],
        })
        logical.update(e["status"] for e in data["search_executions"])
        for bundle in data["research_bundles"]:
            for step in bundle.get("route_decisions", []):
                if step["stage"] not in ("pair", "deepening"):
                    continue
                added, visible = additions(bundle, step)
                keys["additional_keys"].extend((step["source_id"], k) for k in added)
                keys["additional_selected_keys"].extend((step["source_id"], k) for k in visible)
                fields = ("novelty_point_id", "task_id", "base_strategy", "stage", "expression",
                          "status", "hit_count", "execution_id", "trigger_execution_id")
                steps.append({
                    **{k: step[k] for k in fields},
                    "additional": len(step["additional_keys"]),
                    "additional_in_window": len(step["additional_selected_keys"]),
                })
    for step in steps:
        if step["stage"] != "deepening":
            continue
        parent, = [p for p in steps if p["execution_id"] and p["execution_id"] == step["trigger_execution_id"]]
        assert parent["stage"] == "pair"
        assert all(parent[k] == step[k] for k in ("base_strategy", "novelty_point_id", "task_id"))
        if step["status"] in ("positive", "empty"):
            assert parent["status"] == "positive" and parent["hit_count"] > 0
        if parent["status"] == "empty":
            assert step["status"] == "not_triggered" and step["execution_id"] is None
    counts = {k: {"route_occurrences": len(v), "distinct_in_run": len(set(v))} for k, v in keys.items()}
    return {"tasks": tasks, "logical_query_status": dict(logical), "three_group_steps": steps,
            "recomputed_fb4_totals": counts if steps else None}


def audit(group):
    folder = ROOT / group
    outer = read(folder / "run.json")
    run, = folder.glob("*/runtime/run-*")
    workspace = run.parents[1]
    sheet = inspect_archive(run)
    assert len(sheet["roles"]) == 5 and set(sheet["roles"].values()) == {Path(group).parent.name}
    assert sheet["status"] == outer["status"] and outer["status"] in {"SUCCESS", "FAILED", "INTERRUPTED"}
    events = [json.loads(line) for line in (run / "events.jsonl").read_text().splitlines()]
    cost = estimate([folder], metadata=True)["selected"]
    refused = {e["request_id"] for e in events if e["kind"] == "model.not_dispatched"}
    assert cost["calls"] == sum(e["kind"] == "model.transport_invoked" and e["request_id"] not in refused
                                for e in events)
    assert not cost["missing"]
    settings = read(folder / "startup/manifest.json")
    config = settings["effective_config"]
    assert not settings["secret_values_included"]
    assert {config[role]["model"]["alias"] for role in sheet["roles"]} == {"gpt-6-luna"}
    compression = {role: config[role]["standard"]["compression"]["enabled"] for role in sheet["roles"]}
    compress_events = sum(e["kind"].startswith("compress.") for e in events)
    assert all(value is False for value in compression.values()) and compress_events == 0
    endpoint = urlparse(config["models"]["gpt-6-luna"]["base_url"])
    assert (endpoint.scheme, endpoint.hostname) == ("https", "api.openai.com")
    paper = read(workspace / "paper-input/others/paper.json")
    assert paper["full_text"] == paper["abstract"] + "\n\n" + paper["english_abstract"]
    assert set(paper["metadata"]) == {"input_scope"}
    assert {k for k, v in paper.items() if v} <= {
        "paper_id", "title", "abstract", "english_abstract", "full_text", "keywords_zh", "keywords_en", "metadata",
    }
    limits = config["project"]["runtime_debug"]
    assert not limits["enabled"] and limits["trajectory"] == "metadata"
    assert outer["paper_sha256"] == read(ROOT / "live-b-abstract/plan.json")["input_sha256"]
    http = [e for e in events if e["kind"] == "provider.http_finished"]
    reserved = [e for e in events if e["kind"] == "provider.reserved"]
    assert all(e["actor"] == "arxiv" for e in reserved)
    charged = Counter(e["metrics"]["dispatch_index"] for e in reserved)
    assert charged == Counter(e["metrics"]["dispatch_index"] for e in http)
    assert len(charged) == len(reserved)
    assert cost["calls"] <= limits["max_model_calls"] and len(reserved) <= limits["max_run_provider_requests"]
    if limits.get("max_run_model_tokens") is not None:
        assert cost["input"] + cost["output"] <= limits["max_run_model_tokens"]
    result = {
        "group": group, "run_id": run.name, "status": sheet["status"], "workflow_status": sheet["workflow_status"],
        "started_utc": outer["started_at"], "seconds": outer["duration"], "git_head_at_launch": outer["git_commit"],
        "python_sources_sha256": settings["code"]["python_sources_sha256"],
        "startup_manifest_sha256": sheet["hashes"]["startup_manifest"],
        "input_sha256": outer["paper_sha256"], "config_sha256": sheet["effective_config_sha256"],
        "event_head": sheet["hashes"]["event_head"],
        "limits": {k: limits[k] for k in ("max_model_calls", "max_run_model_tokens", "max_run_provider_requests",
                                         "provider_request_limits_by_stage")},
        "roles": sheet["roles"], "usage": cost,
        "history_compression_enabled": compression, "compress_events": compress_events,
        "peak_measured_input_tokens": max(
            (e["metrics"]["input_tokens"] for e in events
             if e["kind"] == "model.response" and e["metrics"].get("input_tokens") is not None),
            default=None,
        ),
        "provider_reserved": len(reserved), "provider_http_finished": len(http),
        "http_status": dict(Counter(str(e["metrics"].get("http_status")) for e in http)),
        "denials": dict(Counter(e["code"] for e in events if e["kind"] in ("provider.denied", "model.denied"))),
        "unresolved_at_finish": sheet["unresolved_at_finish"], "events_after_finish": sheet["events_after_finish"],
        **task_summary(workspace, sheet), "report": None,
    }
    if sheet["report"]:
        assert not sheet["unresolved_at_finish"] and not sheet["events_after_finish"]
        result.update(report_summary(workspace, sheet["report"]))
        if result["fb4_totals"] is not None:
            assert result["fb4_totals"] == result["recomputed_fb4_totals"]
    return result


def check_other_points(folder):
    """Locate two follow-up leads without reassigning the original task's evidence."""
    run, = folder.glob("*/runtime/run-*")
    workspace = run.parents[1]
    _, files = load_verified_report_inputs(workspace)
    catalog = json.loads(files["references/list.json"])
    digest = "78da0f4f9da4c5142909e849dfbd977f39fdbe68e88ba025f175ee73d402efc4"
    item, = [a for a in catalog["artifacts"] if a["sha256"] == digest]
    path = (workspace / "references" / item["relative_path"]).resolve()
    assert path.is_relative_to(workspace.resolve() / "references")
    raw = path.read_bytes()
    assert sha(raw) == digest
    text = raw.decode("utf-8")
    reads = {}
    assert {p for p in files if p.startswith("research-runs/")} == {
        f"research-runs/NP-{n}/T-1/attempt-1.json" for n in (1, 2, 3)
    }
    for number in (1, 2, 3):
        task = json.loads(files[f"research-runs/NP-{number}/T-1/attempt-1.json"])
        spans = [r for r in task["read_results"]
                 if r["namespace"] == "research_reference" and r["artifact_id"] == item["artifact_id"]]
        for r in spans:
            assert r["work_id"] == item["work_id"] and r["sha256"] == digest
            assert text[r["char_start"]:r["char_end"]] == r["text"]
        reads[f"NP-{number}"] = [(r["char_start"], r["char_end"]) for r in spans]
    assert not reads["NP-2"] and not reads["NP-3"]
    for start, end, term in ((6920, 7180, "similarity statistics"), (22340, 22750, "blocksparse")):
        assert term in text[start:end]
        assert any(a <= start < end <= b for a, b in reads["NP-1"])
    return {"artifact_sha256": digest, "task_reads": reads, "lead_offsets": [[6920, 7180], [22340, 22750]]}


def replay_window(folder):
    """Recompile NP-3 and replay archived identities and order, with no remote services."""
    import asyncio
    from novelty_agent_framework.ports import SearchHit
    from novelty_agent_framework.schemas import DatabaseSearchArguments, TaskResearchRequest
    from novelty_agent_framework.tools.database_search import RetrievalSource, StructuredSourceRetrievalTool
    from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
    from novelty_agent_framework.tools.database_search.tool import DatabaseSearchTool
    from novelty_agent_framework.workflows.standard_research import _database

    run, = folder.glob("*/runtime/run-*")
    workspace = run.parents[1]
    _, files = load_verified_report_inputs(workspace)
    plan, = [p for p in json.loads(files["retrieval-plans.json"])["novelty_point_plans"]
             if p["novelty_point_id"] == "NP-3"]
    point, = [p for p in json.loads(files["novelty-points.json"])["novelty_points"]
              if p["point_id"] == "NP-3"]
    task, = plan["research_tasks"]
    search, = plan["search_plans"]
    scope = TaskResearchRequest(subject_paper_id=workspace.name, run_id=run.name, novelty_point=point,
                                research_task=task, search_plan=search)
    original = json.loads(files["research-runs/NP-3/T-1/attempt-1.json"])
    batches = [b for b in original["research_bundles"] if b["search_executions"]]
    assert len(batches) == 2
    old = batches[0]["search_executions"]

    def signature(rows):
        return [(r["query"], r["parameters"]["limit"],
                 [(h["candidate_key"], h["rank"], h["selection"] == "selected")
                  for h in r["parameters"]["observed_hits"]]) for r in rows]

    def retained(bundle):
        ids = {r["source_record_id"]: r["external_id"] for r in bundle["source_records"]}
        return list(ids.values()), [
            [(r["rank"], ids[r["source_record_id"]]) for r in e["results"]]
            for e in bundle["search_executions"]
        ]

    assert signature(old) == signature(batches[1]["search_executions"])
    assert retained(batches[0]) == retained(batches[1])
    by_id = {s["external_id"]: s for s in batches[0]["source_records"]}
    pending = iter(old)

    class Captured:
        source_id = "arxiv"

        def search(self, query, *, limit):
            row = next(pending)
            assert query == row["query"] and limit == row["parameters"]["limit"]
            hits = []
            for h in row["parameters"]["observed_hits"]:
                external = h["candidate_key"].removeprefix("source:arxiv:")
                record = by_id.get(external, {})
                # No title was retained for discarded hits. Use an explicit placeholder.
                hits.append(SearchHit(source_id="arxiv", document_id=h["document_id"],
                                      external_id=external, title=record.get("title") or f"Placeholder {external}"))
            return hits

    class MemoryStore:
        def merge_manifest(self, paper, **data):
            assert paper == scope.subject_paper_id and not data["artifacts"]
            self.ids = [r.external_id for r in data["source_records"]]

    store = MemoryStore()
    source = RetrievalSource(source_id="arxiv", query_adapter=ArxivQueryAdapter(), search_tool=Captured())
    retrieval = StructuredSourceRetrievalTool(source=source, reference_store=store, full_text_limit=0,
                                              candidate_limit=8, per_query_limit=8)
    tool = _database(DatabaseSearchTool({"arxiv": retrieval}, store), scope)
    obs = asyncio.run(tool.ainvoke(DatabaseSearchArguments(source_id="arxiv"), scope=scope))
    assert next(pending, None) is None and obs.succeeded
    new = obs.payload["search_executions"]
    assert signature(old) == signature(new)
    assert retained(batches[0]) == retained(obs.payload["research_bundle"])
    assert store.ids == retained(batches[0])[0]
    assert not obs.payload["execution_issues"]
    view = tool.project_model_context(obs)
    assert view["retrieval_status"] == "HAS_RESULTS"
    assert [r["status"] for r in new] == ["succeeded"] * 3
    return {"scope": "NP-3 query, limit, candidate identity, order and inclusion only. "
                     "No model rerun, original report unchanged.",
            "historical_batches": len(batches),
            "original_first_batch_status": [r["status"] for r in old],
            "replay": [{k: r[k] for k in ("strategy_id", "status", "observed_hit_count",
                                        "returned_records", "outside_window_count")}
                       for r in view["route_outcomes"]]}


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so the archive checks are active")
    rows = [audit(group) for group in GROUPS]
    assert all(len({r[key] for r in rows}) == len(rows) for key in ("run_id", "event_head"))
    assert rows[-1]["python_sources_sha256"] == rows[-2]["python_sources_sha256"]
    total = estimate([ROOT / g for g in GROUPS], metadata=True)["selected"]
    assert total["calls"] == sum(r["usage"]["calls"] for r in rows)
    result = {
        "kind": "development",
        "scope": ("B bilingual abstracts, live retrieval, one round, metadata journals. "
                  "Text list price scenarios, account bill unknown. Failed runs are provisional. "
                  "Structural quote checks do not assess adoption or semantic support."),
        "approved_total_usd": 20, "runs": rows, "B_selected_total": total,
        "other_point_leads": check_other_points(ROOT / "live-b-fb4/standard/0002"),
        "offline_window_replay": replay_window(ROOT / "live-b-fb4/standard/0002"),
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
