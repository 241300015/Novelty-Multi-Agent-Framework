"""Check that evaluation keeps actual reads, evidence binding, and study completion distinct."""
import json

from scripts.formal_revalidation.evaluate import evaluate_claims, historical_data
from scripts.formal_revalidation.receipts import Receipts, sha


def test_bound_quote_requires_stored_version_and_actual_read_window(tmp_path):
    path = tmp_path / "references"
    path.mkdir()
    body = "A public version includes the method in its abstract."
    artifact = {"artifact_id": "abstract", "role": "abstract", "work_id": "work",
                "source_record_id": "edition", "sha256": sha(body)}
    manifest = {
        "works": [{"work_id": "work", "identifiers": [{"namespace": "arxiv", "value": "2010.05337"}]}],
        "source_records": [{"work_id": "work", "source_record_id": "edition", "external_id": "2010.05337v1",
                            "abstract": body}],
        "artifacts": [artifact],
    }
    (path / "list.json").write_text(json.dumps(manifest))
    material = {"2010.05337": {"version": "v1", "abstract": body, "abstract_date": "2020-10-11"}}
    reads = Receipts(tmp_path, material=material, cutoff="2023-04-07")
    left, right = 2, 16
    reads.index([{"read_id": "observed", "work_id": "work", "artifact_id": "abstract",
                  "char_start": 0, "char_end": 30, "sha256": artifact["sha256"], "text": body[:30]}])
    evidence = {"evidence_id": "ev", "work_id": "work", "artifact_id": "abstract",
                "quote": body[left:right], "provenance": {"source_record_id": "edition", "read_id": "observed"},
                "locator": {"char_start": left, "char_end": right}}
    assert reads.anchor(evidence)["verified"]
    assert not reads.anchor({**evidence, "locator": {"char_start": 30, "char_end": 31}})["verified"]
    assert not reads.anchor({**evidence, "provenance": {"source_record_id": "latest", "read_id": "observed"}})["verified"]
    reads.cutoff = "2019-01-01"
    late = reads.anchor(evidence)
    assert late["locator_verified"] and not late["verified"] and late["date_state"] == "post_cutoff"


def test_incomplete_pipeline_does_not_publish_a_verified_zero():
    run = {"physical_run_id": "pending", "phase": "P2"}
    protocol = {"frozen_case_features": {}}
    _, blocked = evaluate_claims(run, [], [], {}, False, {}, protocol, {}, {}, {})
    assert blocked["verified_adopted_work_ids"] is None
    _, complete = evaluate_claims(run, [], [], {}, True, {"reviewer": "complete"}, protocol, {}, {}, {})
    assert complete["verified_adopted_work_ids"] == []


def test_frozen_evidence_event_counts_remain_separate():
    rows = historical_data("failure-chains.jsonl", diagnosis=True, lines=True)
    assert len([row for row in rows if row["event_source"] == "no_successful_card"]) == 35
    assert len([row for row in rows if row["event_source"] == "identity_audit"]) == 7
