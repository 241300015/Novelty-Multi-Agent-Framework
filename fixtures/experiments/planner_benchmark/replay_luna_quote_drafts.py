"""Rebuild four archived Luna ViT NP-1 drafts and audit their citation coordinates offline."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]

from novelty_agent_framework.core.integrity_gates import validate_card_integrity
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import ResearchFinishDraft, TaskResearchRequest, TaskResearchResult
from novelty_agent_framework.tools.evidence_card_builder import EvidenceCardBuilder


ARCHIVE = ROOT / "outputs/planner_benchmark/researcher-ab/20261124-budget-route-fields"
ARMS = ("control", "plan-only", "no-rank", "routes")


def replay(folder):
    request = TaskResearchRequest.model_validate_json((folder / "request.json").read_bytes())
    previous = TaskResearchResult.model_validate_json((folder / "result.json").read_bytes())
    wire = (folder / "calls/22.request.json").read_bytes()
    repair = json.loads(wire)
    assert repair["model"] == "gpt-6-luna" and previous.belongs_to(request)
    payload = json.loads(repair["messages"][-1]["content"])
    assert payload["reader_results"] == [r.model_dump(mode="json") for r in previous.read_results]
    rejected, = payload["rejected_cards"]
    original, = previous.card_build_rejections
    assert rejected["error"] == original.reason and rejected["error_code"] == original.code.value
    draft = ResearchFinishDraft.model_validate({"cards": [rejected["card"]]})
    store = ReferenceStore(folder)
    builder = EvidenceCardBuilder(store)
    materials = {}
    for read in previous.read_results:
        if read.artifact_id not in materials:
            artifact, _, raw = store.verify_artifact_file(request.subject_paper_id, read.artifact_id)
            materials[read.artifact_id] = artifact, raw.decode("utf-8")
        artifact, source = materials[read.artifact_id]
        assert artifact.work_id == read.work_id and source[read.char_start:read.char_end] == read.text

    def build(cards):
        return builder.build(ResearchFinishDraft(cards=cards), scope=request, read_results=previous.read_results)

    compiled = build(draft.cards)
    checked = validate_card_integrity(compiled.evidence_cards, evidence=compiled.evidence,
                                      tasks=[request.research_task], novelty_points=[request.novelty_point],
                                      paper_id=request.subject_paper_id, reference_store=store)
    assert not checked.rejected, checked.audit()
    card, = draft.cards
    quotes = []
    for quote in card.quotes:
        # Isolating each quote explains a rejected card without changing its score.
        single = build([card.model_copy(update={"quotes": [quote]})])
        if single.rejections:
            quotes.append({"submitted": quote.quote, "rejection": single.rejections[0].code.value})
            continue
        item, = single.evidence
        source = materials[item.artifact_id][1]
        start, end = item.locator.char_start, item.locator.char_end
        raw_quote = source[start:end]
        read, = (r for r in previous.read_results if r.read_id == item.provenance["read_id"])
        assert read.artifact_id == item.artifact_id and read.char_start <= start < end <= read.char_end
        assert single.evidence_cards[0].sources[0].quote == item.quote
        quotes.append({"submitted": quote.quote, "raw": raw_quote, "stored_exact": item.quote == raw_quote,
                       "work_id": item.work_id, "artifact_id": item.artifact_id, "span": [start, end]})
    return {"correction_request_sha256": hashlib.sha256(wire).hexdigest(), "verified_reads": len(previous.read_results),
            "archived_initial_rejection": original.code.value, "compiled_cards": len(compiled.evidence_cards),
            "passed_validator": len(checked.accepted), "rejections": [r.code.value for r in compiled.rejections],
            "quotes": quotes}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, default=ARCHIVE)
    parser.add_argument("--check", action="store_true", help="check the four original drafts after the repair")
    args = parser.parse_args()
    results = {arm: replay(args.run / "private" / f"luna-{arm}" / "dev-01/NP-1") for arm in ARMS}
    print(json.dumps(results, ensure_ascii=False, indent=2))
    if args.check:
        for arm, row in results.items():
            # In these two arms the first submitted quote blends two passages.
            mixed_words = arm in ("control", "plan-only")
            assert row["compiled_cards"] == row["passed_validator"] == int(not mixed_words)
            assert ["rejection" in item for item in row["quotes"]] == [mixed_words, False, False]
            for item in row["quotes"]:
                if "-\n" in item.get("raw", ""):
                    assert item["stored_exact"], item
