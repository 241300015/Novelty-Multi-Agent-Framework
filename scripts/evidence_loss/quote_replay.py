"""Reproduce the archived DistDGL constructor failures and audit old Reviewer recovery."""
from __future__ import annotations

import argparse
import gzip
import hashlib
import json
from pathlib import Path
import sys

REPO = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(REPO), str(REPO / "backend" / "src")]

from novelty_agent_framework.agents.reviewer_checkpoint import digest as checkpoint_digest
from novelty_agent_framework.persistence import ReferenceStore, reference_store_for_artifact_namespace
from novelty_agent_framework.schemas import ReferenceReadResult, ResearchFinishDraft, TaskResearchRequest
from novelty_agent_framework.tools.evidence_card_builder import (
    EvidenceCardBuilder, _find_quote_span, normalize_quote_whitespace,
)


BASE = "470da7c40117eaaa17e020bfbd9619af1c29b834"
ARCHIVE_DIR = Path("docs/experiments/retrieval-return-count")
OUTPUT_DIR = REPO / "docs/experiments/evidence-loss-repair/quote-regressions"
DISTDGL = "dsgnn-FB4-715efbddda52-r2"
K8 = "sketch-dbh-FB4-f215e6fb6642-r1"
K16 = "sketch-dbh-FB4-v2-cffdf998c39a-r2-restored1"
WSTREAM_CALL = "4703876032be4299b092890e5b858397"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def sha(value):
    return hashlib.sha256(value.encode() if isinstance(value, str) else value).hexdigest()


def outcome(builder, draft, scope, receipts):
    result = builder.build(draft, scope=scope, read_results=receipts)
    return result, dict(
        accepted=[card.card_id for card in result.evidence_cards],
        rejected=[{"card_index": item.card_index, "code": item.code.value}
                  for item in result.rejections],
    )


def read_provenance(scope, receipts, store_root):
    records = {}
    for receipt in receipts:
        store = reference_store_for_artifact_namespace(receipt.namespace, output_root=store_root)
        artifact, _, original = store.verify_artifact_file(scope.subject_paper_id, receipt.artifact_id)
        if not (artifact.work_id == receipt.work_id and
                receipt.sha256 == sha(original) and
                original.decode()[receipt.char_start:receipt.char_end] == receipt.text):
            raise ValueError("Stored artifact identity, digest or coordinate mismatch")
        records[receipt.read_id] = dict(
            work_id=receipt.work_id, artifact_id=receipt.artifact_id, sha256=sha(original),
            scope=[receipt.char_start, receipt.char_end], read_sha256=sha(receipt.text),
            type=receipt.role.value,
        )
    return records


def distdgl(archive):
    root = archive / ARCHIVE_DIR
    raw = root / "raw" / DISTDGL
    store_root = archive / "outputs/return-count-stores" / DISTDGL
    builder = EvidenceCardBuilder(ReferenceStore(store_root))
    source = read(raw / "research-result.json")
    scope = TaskResearchRequest.model_validate(read(raw / "task-request.json"))
    drafts = [ResearchFinishDraft.model_validate(d) for d in read(raw / "card-drafts.json")]
    receipts = [ReferenceReadResult.model_validate(r) for r in source["read_results"]]
    inputs = [raw / filename for filename in ("task-request.json", "research-result.json", "card-drafts.json")]
    proven = read_provenance(scope, receipts, store_root)

    bad_quote = drafts[0].cards[0].quotes[0].quote
    assert len(drafts) == 2 and bad_quote.startswith("DistDGL ")
    assert bad_quote == drafts[1].cards[0].quotes[0].quote
    original_folded = "It " + bad_quote.removeprefix("DistDGL ")
    matching_receipts = [r for r in receipts if original_folded in normalize_quote_whitespace(r.text)]
    matches = [(r, _find_quote_span(original_folded, r.text)) for r in matching_receipts]
    assert len(matches) == 1
    receipt, (offset, end) = matches[0]
    original = receipt.text[offset:end]
    assert normalize_quote_whitespace(receipt.text).count(original_folded) == 1
    assert normalize_quote_whitespace(original) == original_folded
    assert all(normalize_quote_whitespace(bad_quote) not in normalize_quote_whitespace(r.text)
               for r in receipts)
    absolute_start = receipt.char_start + offset
    absolute_end = absolute_start + len(original)
    materials = read(root / "materials/index.json")["works"]["2010.05337"]
    assert materials["version"] == "v1" and materials["body_date"] <= "2023-04-07"

    results = []
    for index, draft in enumerate(drafts):
        name = ("initial", "correction")[index]
        _, baseline = outcome(builder, draft, scope, receipts)
        assert baseline["rejected"] == [{"card_index": 0, "code": "builder.quote.unmatched"}]
        expected = source["card_build_rejections" if index == 0 else "card_correction_rejections"]
        assert expected[0]["code"] == baseline["rejected"][0]["code"]
        expected_cards = [item["card_id"] for item in source["evidence_cards"]] if index == 0 else []
        assert baseline["accepted"] == expected_cards

        card = draft.cards[0]
        unchanged_quotes = card.model_copy(update={"quotes": card.quotes[1:]})
        clean = draft.model_copy(update={"cards": [unchanged_quotes]})
        _, rest_result = outcome(builder, clean, scope, receipts)
        assert len(rest_result["accepted"]) == 1 and not rest_result["rejected"]

        exact_quote = card.quotes[0].model_copy(update={"quote": original})
        exact_card = card.model_copy(update={"quotes": [exact_quote, *card.quotes[1:]]})
        test_draft = draft.model_copy(update={"cards": [exact_card]})
        control, positive = outcome(builder, test_draft, scope, receipts)
        assert len(positive["accepted"]) == 1 and not positive["rejected"]
        ev = next(ev for ev in control.evidence if ev.quote == original)
        assert ev.work_id == receipt.work_id and ev.artifact_id == receipt.artifact_id
        assert ev.provenance["read_id"] == receipt.read_id
        assert ev.locator and (ev.locator.char_start, ev.locator.char_end) == (absolute_start, absolute_end)
        assert receipt.text[ev.locator.char_start - receipt.char_start:
                            ev.locator.char_end - receipt.char_start] == original

        reflowed_quote = exact_quote.model_copy(update={"quote": original_folded})
        reflowed_card = exact_card.model_copy(update={"quotes": [reflowed_quote, *card.quotes[1:]]})
        reflowed_draft = test_draft.model_copy(update={"cards": [reflowed_card]})
        reflowed, reflowed_result = outcome(builder, reflowed_draft, scope, receipts)
        aligned = next(ev for ev in reflowed.evidence if ev.quote == original_folded)
        assert aligned.locator == ev.locator and aligned.provenance["read_id"] == receipt.read_id
        assert reflowed_result == positive

        unread_receipts = [r if r.read_id != receipt.read_id else
                           r.model_copy(update={"text": r.text[:offset], "char_end": absolute_start})
                           for r in receipts]
        _, unread = outcome(builder, test_draft, scope, unread_receipts)
        assert not unread["accepted"] and unread["rejected"]
        results.append(dict(phase=name, actual=baseline,
                            quote_count=len(card.quotes), unchanged_other_quotes=rest_result,
                            exact_sentence_positive_control=positive,
                            reflowed_sentence_same_coordinate_control=reflowed_result,
                            unread_sentence_negative_control=unread))

    return dict(source_git_commit=BASE, case_id="dsgnn", physical_run_id=DISTDGL,
                downstream_repeat=2, arxiv_id="2010.05337", version=materials["version"],
                source_date=materials["body_date"], last_day="2023-04-07",
                body_sha256=materials["sha256"],
                fixture_hashes={str(p.relative_to(archive)):sha(p.read_bytes()) for p in inputs},
                parsed_and_read_artifacts=proven,
                failed_quote=dict(sha256=sha(bad_quote), characters=len(bad_quote), prefix="DistDGL follows",
                                  preceded_by_subject_substitution=True),
                source_sentence=dict(sha256=sha(original), characters=len(original), prefix="It follows",
                                     read_id=receipt.read_id, artifact_id=receipt.artifact_id,
                                     char_start=absolute_start, char_end=absolute_end),
                replay=results, diagnosis="model_changed_original_pronominal_subject",
                same_read_slice_as_persisted_artifact=True, production_patch=None, model_dispatches=0)


def reviewer(archive):
    root = archive / ARCHIVE_DIR
    stores = archive / "outputs/return-count-stores"
    out = {}
    for run, card, arxiv_id, code, used, characters in [
        (K8, "card_ccde62c3a893e16bfc434cd1", "2212.05009", "harness.budget_exhausted", 14, 88000),
        (K16, "card_4b1bbec98f510aee317f15f1", "1902.01543", "model.transport", 7, 40000),
    ]:
        review_path = root / "raw" / run / "reviewer.json"
        report = read(review_path)
        row = next(row for row in report["review_card_results"] if row["card_id"] == card)
        review = row["review"]
        failure = next(event for event in review["execution_issues"] if event["code"] == code)
        state = review["harness_state"]
        reader = review["reader_observations"]
        assert sum(r["char_end"] - r["char_start"] for r in reader) == characters
        assert state["model_calls_used"] == used and state["model_call_limit"] == 14
        checkpoints = sorted((stores / run).rglob("checkpoint.json"))
        assert len(checkpoints) == 1
        checkpoint_path = checkpoints[0]
        assert "reviewer-checkpoints" in checkpoint_path.parts
        checkpoint = read(checkpoint_path)
        declared_sha = checkpoint.pop("content_sha256")
        assert checkpoint_digest(checkpoint) == declared_sha
        assert next(entry for entry in checkpoint["card_results"] if entry["card_id"] == card) == row
        prior = read(checkpoint_path.parent / "initial/result.json")
        assert prior["status"] == "failed" and prior["durable"] and prior["partial_card_results"] == checkpoint["card_results"]
        assert failure["event_id"] in {event["event_id"] for event in prior["execution_issues"]}
        out[run] = dict(arxiv_id=arxiv_id, card_id=card, code=code, stage=state["stage"],
                        model_calls_used=used, model_call_limit=state["model_call_limit"],
                        read_chars=characters, remaining_read_chars=state["remaining_read_chars"],
                        remaining_tool_calls=state["remaining_tool_calls"], retry=failure["retry"],
                        read_ids=[r["read_id"] for r in reader],
                        archived_summary_checkpoint=dict(id=checkpoint["checkpoint_id"], sha256=declared_sha,
                                                         status=prior["status"], immutable_single_card_status=review["status"]),
                        card_harness_checkpoint_available=False, archive_reviewer_sha256=sha(review_path.read_bytes()),
                        eligible_to_resume=False)

    calls = [json.loads(line) for line in (root / "calls.jsonl").read_text(encoding="utf-8").splitlines()]
    call = next(row for row in calls if row["call_id"] == WSTREAM_CALL)
    assert call["physical_run_id"] == K16 and call["phase"] == "reviewer_card"
    assert call["transport_invoked"] and call["status"] == "failed" and not call["usage_available"]
    assert call["usage_estimated_charge"] is None and not call.get("response_archive")
    request = archive / "outputs/return-count-budget" / call["request_archive"]["path"]
    assert sha(gzip.decompress(request.read_bytes())) == call["request_archive"]["uncompressed_sha256"]
    out[K16]["failed_dispatch"] = {key: call[key] for key in
        ("call_id", "request_hash", "transport_invoked", "status", "usage_available",
         "usage_estimated_charge", "reserved_charge")}
    out[K16]["failed_dispatch"]["request_archive_sha256"] = call["request_archive"]["uncompressed_sha256"]
    return dict(source_git_commit=BASE, reviewer_cases=out, new_dispatches=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive-root", type=Path, default=REPO.parent / "retrieval-return-count")
    parser.add_argument("--out", type=Path, default=OUTPUT_DIR)
    args = parser.parse_args()
    findings = {"distdgl.json": distdgl(args.archive_root), "reviewer-recovery.json": reviewer(args.archive_root)}
    args.out.mkdir(parents=True, exist_ok=True)
    for name, value in findings.items():
        (args.out / name).write_text(json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n",
                                     encoding="utf-8")
    print("Reproduced both historical DistDGL failures, validated exact/read-scope controls and two Reviewer checkpoints.")


if __name__ == "__main__":
    main()
