"""Synthetic dispatch to independent inventory, anonymous forms and separate AI/human panels."""
from datetime import datetime, timezone
from hashlib import sha256
import json

import pytest

from test_holdout_study import files, register
from novelty_agent_framework.experiments import holdout_study as h
from novelty_agent_framework.experiments import holdout_study_close as c


def load(path):
    return json.loads(path.read_bytes())


def dispatched(root, patch, *, failed=False):
    path, anchor = register(root)
    reg = h.read_registration(path, expected_sha256=anchor, root=root)
    cell = reg.schedule[0]
    inputs = reg.papers[cell["paper"]]
    directory = path.parent / "runs" / cell["phase"] / cell["paper"] / cell["arm"]
    directory.mkdir(parents=True)
    key = f"{anchor}:{cell['phase']}:{cell['paper']}:{cell['arm']}"
    now = datetime.now(timezone.utc).isoformat()
    launch = {**cell, "ordinal": 1, "registration_sha256": anchor, "paper_id": inputs.paper_id,
              "input_sha256": inputs.input.sha256, "material_sha256": inputs.material.sha256,
              "config_sha256": reg.arms[cell["arm"]].sha256, "budget_run_id": key, "started_at": now}
    h.save(directory / "launch.json", launch)
    receipt = {**launch, "status": "technical_block" if failed else "completed",
               "run_id": None if failed else "run-synthetic", "artifact_sha256": None,
               "retrieval_sha256": None,
               "finished_at": now, "budget": h.summary(root / reg.ledger_path, run_id=key)}
    if not failed:
        (directory / inputs.paper_id / "runtime" / receipt["run_id"]).mkdir(parents=True)
        receipt["artifact_sha256"] = h.digest("synthetic archive")
        origin = "report.json#/conclusions/0/review_evidence/0"
        comparison = "report.json#/conclusions/0/feature_comparisons/0"
        citation = {"origin": origin, "quote_sha256": sha256(b"Quoted").hexdigest(),
                    "namespace": "research_reference", "source_record_id": "record",
                    "locator": {"char_start": 0, "char_end": 6}}
        sheet = {"paper": inputs.paper_id, "run_id": receipt["run_id"], "workflow_status": "SUCCESS",
                 "artifact_sha256": receipt["artifact_sha256"], "roles": dict.fromkeys("abcde", cell["arm"]),
                 "unresolved_at_finish": 0,
                 "tasks": {"point/task/1": {"stage_status": "SUCCESS", "finish": 4, "result_status": "completed"}},
                 "report": {"gate_a_passed": True, "gate_b_passed": True, "report_source_card_count": 1,
                            "points": {"generated": {
                                "references": {comparison + "/evidence_refs/0": citation,
                                               "report.json#/conclusions/0/work/0": citation},
                                "comparisons": {comparison: {"relation": "supported"}},
                            }}}}
        report = {"limitations": ["one source"], "conclusions": [{"novelty_point_id": "generated", "summary": "Synthetic only",
                                   "feature_comparisons": [{"relation": "supported", "reason": "local match"}],
                                   "review_evidence": [{"exact_quote": "Quoted"}]}]}
        h.save(directory / "archive-inspection.json", sheet)
        receipt["trace"] = {"sent": 0, "wire_hashes_match": True}
        patch.setattr(c, "_trace", lambda *_: receipt["trace"])
        patch.setattr(c, "_meters", lambda *_: {"tasks": {}, "reasoning": {}, "tickets": {}})
        patch.setattr(c, "inspect_archive", lambda _: sheet)
        catalog = {"source_records": [{"source_record_id": "record", "external_id": "A-v1",
                                        "title": "Synthetic", "authors": ["A"], "abstract": "Quoted text",
                                        "landing_url": "https://example.invalid/source"}]}
        patch.setattr(c, "load_verified_report_inputs", lambda _: (
            {"run_id": receipt["run_id"], "paper_id": inputs.paper_id},
            {"report.json": h.encoded(report), "references/list.json": h.encoded(catalog)}))
        audit = {"phase": "offline", "operation": "search", "parameters": {"query": "a"}, "outcome": "ok",
                 "snapshot_sha256": inputs.material.sha256,
                 "physical_requests": 0, "throttled": 0, "at": now, "ids": ["a"], "sources": []}
        (directory / "retrieval.jsonl").write_text(json.dumps(audit) + "\n")
        receipt["retrieval_sha256"] = sha256((directory / "retrieval.jsonl").read_bytes()).hexdigest()
    h.save(directory / "receipt.json", receipt)
    return path, anchor, directory


def curated(root, patch):
    path, anchor, _ = dispatched(root, patch)
    reg, observed = c.collect(path, anchor, root=root)
    mapping = c.draft_mapping(observed)
    row = mapping["run-synthetic"]
    row.update(screened=True, inventory_note="Checked the entire synthetic report.",
               citations={"Q1": {"adopted": True, "reason": "feature"},
                          "Q2": {"adopted": False, "reason": "duplicate work index"}},
               comparisons={"C1": {"claims": ["R1"], "reason": "aligned by mechanism"}},
               claims={"R1": {"text": "first relation", "point": "P", "feature": "F", "basis": "C1",
                              "quotations": ["Q1"]},
                       "R2": {"text": "extra relation", "point": "P", "feature": h.EXTRA, "basis": "narrative",
                              "quotations": []}})
    return reg, observed, mapping


def ballot(folder, panel, seat, approve):
    data = load(folder / panel / seat / "blank.json")
    vote, = data["reviews"]
    vote.update(rationale="Synthetic opinion only", source_refs=["quotation Q1"])
    vote["matches"] = {"R1": {"point": "P", "feature": "F"} if approve else "none", "R2": "none"}
    vote["points"] = {"P": {"approved": {"R1": approve, "R2": False}, "flags": []},
                      h.EXTRA: {"approved": {}, "flags": []}}
    return data


def test_index_then_independent_panels_and_retained_disagreement(files, monkeypatch):
    reg, observed, mapping = curated(files, monkeypatch)
    assert c.draft_mapping(observed, mapping) == mapping
    assert len(observed["unstarted"]) == 15
    folder = files / "locked"
    sha = c.lock(reg, observed, mapping, folder)
    packets = load(folder / "ai/a/packets.json")
    assert packets == load(folder / "human/a/packets.json")
    assert "Quoted" in str(packets) and "run-synthetic" not in str(packets)
    blind = packets[0]["blind_id"]
    assert set(load(folder / "artifact-index.json")["runs"]["run-synthetic"]["adopted_citations"]) == {"Q1"}
    checks = load(folder / "checks-blank.json")
    citation = checks["runs"]["run-synthetic"]["citations"]["Q1"]
    citation.update(exact=True, version=True, locator=True, chain=True, basis="synthetic")
    path = folder / "lock.json"
    a, b = ballot(folder, "ai", "a", True), ballot(folder, "ai", "b", False)
    first = c.score(path, sha, checks, [a, b], "ai", files / "one")
    assert first["audit"][0]["review"] == "disputed"
    judge = load(files / "one/disputes-blank.json")
    assert judge["reviews"][0]["blind_id"] == blind
    judge["reviews"][0].update(points=a["reviews"][0]["points"], matches=a["reviews"][0]["matches"],
                                source_refs=["Q1"], rationale="adjudicated")
    final = c.score(path, sha, checks, [a, b, judge], "ai", files / "two")
    assert final["decision"] == "remain_trial" and "ai_panel_not_human_review" in final["limitations"]
    point = final["audit"][0]["points"]["P"]
    assert point["precision"] == 0.5 and point["coverage"] == 1.0
    assert len(load(files / "two/ballots.json")) == 3
    with pytest.raises(ValueError, match="panels"):
        c.score(path, sha, checks, [a], "human", files / "wrong")
    human = c.score(path, sha, checks, [], "human", files / "human")
    assert human["audit"][0]["review"] == "missing_reviews"
    citation["exact"] = False
    assert c.score(path, sha, checks, [], "ai", files / "bad")["decision"] == "stop_and_repair"
    checks["runs"]["run-synthetic"]["citations"].clear()
    with pytest.raises(ValueError, match="every adopted"):
        c.score(path, sha, checks, [], "ai", files / "missing")
    with (folder / "artifact-index.json").open("ab") as stream:
        stream.write(b" ")
    with pytest.raises(ValueError, match="digest"):
        c.score(path, sha, checks, [], "ai", files / "changed")


@pytest.mark.parametrize("fault", ["citation", "task", "comparison", "mapping", "screen", "leak",
                                   "wrong_source", "drop_claim", "drop_limit", "group_path"])
def test_missing_or_unsafe_custodian_rows_are_refused(files, monkeypatch, fault):
    reg, observed, mapping = curated(files, monkeypatch)
    row = mapping["run-synthetic"]
    if fault == "citation":
        del row["citations"]["Q2"]
    elif fault == "task":
        row["tasks"] = {}
    elif fault == "comparison":
        row["comparisons"] = {}
    elif fault == "mapping":
        row["basis_sha256"] = "a" * 64
    elif fault == "screen":
        row["screened"] = False
    elif fault == "leak":
        row["claims"]["R1"]["text"] = "legacy"
    elif fault == "group_path":
        row["claims"]["R1"]["text"] = "/tmp/standard/report.json"
    elif fault == "wrong_source":
        row["materials"]["Q1"]["source"]["external_id"] = "another-version"
    elif fault == "drop_claim":
        row["comparisons"]["C1"]["claims"] = []
    elif fault == "drop_limit":
        row["packet_text"] = json.dumps({**json.loads(row["packet_text"]), "limitations": []})
    with pytest.raises(ValueError):
        c.lock(reg, observed, mapping, files / "bad")


def test_early_failure_keeps_unknown_inventory_and_pending_blocks_lock(files, monkeypatch):
    path, anchor, directory = dispatched(files, monkeypatch, failed=True)
    reg, observed = c.collect(path, anchor, root=files)
    mapping = c.draft_mapping(observed)
    key, = mapping
    assert key.startswith("launch:")
    mapping[key].update(screened=True, inventory_note="no workflow archive")
    folder = files / "locked"
    sha = c.lock(reg, observed, mapping, folder)
    checks = load(folder / "checks-blank.json")
    result = c.score(folder / "lock.json", sha, checks, [], "ai", files / "score")
    assert key in result["index_gaps"] and len(result["missing_cells"]) == 15
    assert result["audit"][0]["status"] == "technical_block"
    assert result["audit"][0]["citation_checks"] is None
    assert load(folder / "ai/a/packets.json") == []
    (directory / "receipt.json").rename(directory / "unfinished")
    reg, pending = c.collect(path, anchor, root=files)
    assert len(pending["pending"]) == 1
    with pytest.raises(ValueError, match="unfinished"):
        c.lock(reg, pending, {}, files / "premature")


def test_reviewers_can_approve_without_matching_the_custodians_feature(files, monkeypatch):
    reg, observed, mapping = curated(files, monkeypatch)
    folder = files / "locked"
    sha = c.lock(reg, observed, mapping, folder)
    packet, = load(folder / "ai/a/packets.json")
    assert packet["claims"]["P"] == ["R1", "R2"]
    assert "A-v1" in packet["packet"]
    checks = load(folder / "checks-blank.json")
    a, b = ballot(folder, "ai", "a", True), ballot(folder, "ai", "b", True)
    b["reviews"][0]["matches"]["R1"] = "none"
    first = c.score(folder / "lock.json", sha, checks, [a, b], "ai", files / "first")
    assert first["audit"][0]["review"] == "disputed"
    judge = load(files / "first/disputes-blank.json")
    judge["reviews"][0].update(points=b["reviews"][0]["points"], matches=b["reviews"][0]["matches"],
                                source_refs=["Q1"], rationale="No corresponding prelabel")
    result = c.score(folder / "lock.json", sha, checks, [a, b, judge], "ai", files / "resolved")
    point = result["audit"][0]["points"]["P"]
    assert point["precision"] == 0.5 and point["coverage"] == 0


@pytest.mark.parametrize("status,paired", [("verified_empty", 1), ("unknown", 0)])
def test_verified_empty_only_enters_secondary_coverage(files, monkeypatch, status, paired):
    reg, observed, mapping = curated(files, monkeypatch)
    first = observed["rows"]["run-synthetic"]
    other = {**first, "run": {**first["run"], "arm": "legacy", "run_id": "launch:failed",
                              "config_sha256": reg.study.configs["legacy"],
                              "artifact_sha256": h.digest("failed"), "status": "failed",
                              "reason": "cancelled before synthesis", "cards": None},
             "archive": None, "draft": None, "citations": {}, "comparisons": {}}
    observed["rows"]["launch:failed"] = other
    mapping = c.draft_mapping(observed, mapping)
    mapping["launch:failed"].update(screened=True, inventory_note="Checked cancellation", output_status=status)
    folder = files / "locked"
    sha = c.lock(reg, observed, mapping, folder)
    result = c.score(folder / "lock.json", sha, load(folder / "checks-blank.json"),
                     [ballot(folder, "ai", seat, True) for seat in ("a", "b")], "ai", files / "score")
    group = result["phases"]["offline"]["holdout"]
    key = first["run"]["paper"]
    assert group["by_paper"][key]["coverage"]["delta"] is None
    extra = group["coverage_including_verified_empty"]
    assert extra["interval"]["papers"] == paired
    assert extra["by_paper"][key]["delta"] == (1 if paired else None)


def test_missing_retrieval_log_or_changed_request_trace_refused(files, monkeypatch):
    path, anchor, directory = dispatched(files, monkeypatch)
    monkeypatch.setattr(c, "_trace", lambda *_: {"sent": 1, "wire_hashes_match": False})
    with pytest.raises(ValueError, match="trace"):
        c.collect(path, anchor, root=files)
    (directory / "retrieval.jsonl").rename(directory / "moved")
    with pytest.raises(ValueError, match="retrieval audit"):
        c.collect(path, anchor, root=files)


def test_task_accounting_joins_stage_and_request_keeps_unknowns_and_avoids_double_billing():
    tasks = {"p/t/1": {"start": 1, "finish": 6}, "q/t/1": {"start": 2, "finish": None}}
    events = [{"seq": 1, "kind": "stage.started", "stage_id": "A", "elapsed_ms": 50},
              {"seq": 2, "kind": "stage.started", "stage_id": "B", "elapsed_ms": 75},
              {"seq": 3, "kind": "model.request", "stage_id": "B", "request_id": "b"},
              {"seq": 4, "kind": "model.request", "stage_id": "A", "request_id": "a"},
              {"seq": 5, "kind": "loop.finish", "stage_id": "A", "read_chars": 17},
              {"seq": 6, "kind": "stage.finished", "stage_id": "A", "elapsed_ms": 150}]
    tickets = {"a": {"state": "settled", "input_tokens": 12, "output_tokens": 4,
                     "cached_input_tokens": 2, "nano": 2901}, "b": {"state": "unknown"}}
    actual = c._allocate(events, tickets, tasks, {"a": 3})
    assert actual["p/t/1"]["usage"] == {
        "elapsed_ms": 100, "read_chars": 17, "physical_requests": 1, "cost_micros": 2,
        "input_tokens": 12, "peak_input_tokens": 12, "output_tokens": 4,
        "cached_input_tokens": 2, "reasoning_tokens": 3,
    }
    assert actual["q/t/1"] == {"request_ids": ["b"], "usage": {"physical_requests": 1}}
    with pytest.raises(ValueError, match="owner"):
        c._allocate(events, {**tickets, "orphan": tickets["a"]}, tasks, {})


def test_actual_synthetic_graph_keeps_every_original_occurrence_and_allocates_parallel_tasks(
    tmp_path, monkeypatch, request,
):
    import sqlite3
    from contextlib import closing
    from test_agent_archive import archive
    from novelty_agent_framework.core.trajectory import replay

    run = archive(tmp_path, monkeypatch, request)
    sheet = c.inspect_archive(run)
    workspace = run.parents[1]
    _, content = c.load_verified_report_inputs(workspace)
    draft, quotes, comparisons = c._report_view(sheet, content)
    assert len(draft["points"]) == len(comparisons) == 2
    assert len(quotes) == 6
    for q in quotes.values():
        material = q["public_material"]
        assert material["source"]["external_id"] and material["quote"] in material["source"]["abstract"]
    ids = [e["request_id"] for e in replay(run, run_id=run.name, paper_id=workspace.name)
           if e["kind"] == "model.transport_invoked"]
    # The synthetic graph has no paid transport. Attribute explicitly simulated
    # tickets to the actual fixture request IDs and verify ownership by stage.
    ledger = tmp_path / "synthetic.sqlite"
    with closing(sqlite3.connect(ledger)) as db, db:
        db.execute("CREATE TABLE calls(call_id,run_id,state,input_tokens,output_tokens,cache_read,usd_12h_nano,started)")
        db.executemany("INSERT INTO calls VALUES (?,'synthetic','settled',10,2,0,1000,?)",
                       [(key, i) for i, key in enumerate(ids)])
    receipt = {"trace": {"wire_hashes_match": True, "sent": len(ids)}, "paper_id": workspace.name,
               "run_id": run.name, "budget_run_id": "synthetic"}
    meters = c._meters(workspace.parent, receipt, ledger, sheet)
    assert len(meters["tasks"]) == 2
    for task in meters["tasks"].values():
        assert task["usage"]["physical_requests"] == 4
        assert task["usage"]["read_chars"] > 0
    a, b = meters["tasks"].values()
    assert not set(a["request_ids"]) & set(b["request_ids"])
