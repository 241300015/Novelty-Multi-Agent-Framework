"""Package four independent single-card reviews for assessment before unblinding."""

import hashlib
import json
from pathlib import Path
from secrets import SystemRandom
from tempfile import TemporaryDirectory

from novelty_agent_framework.persistence import ReferenceStore, reference_store_for_artifact_namespace
from novelty_agent_framework.schemas import ArtifactNamespace, NoveltyPointReviewRequest
from novelty_agent_framework.tools.reader import ReviewerReaderTool
from novelty_agent_framework.tools.reference_reader import ReferenceArtifactReaderTool


def _fields(item, *names):
    return {name: item[name] for name in names if name in item}


def _json(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _public_review(result):
    if result is None:
        return {"status": "unavailable"}
    public = _fields(result, "status", "support_status", "support_reason", "incomplete_reason")
    public["feature_comparisons"] = [
        _fields(row, "feature_id", "work_id", "relation", "basis_type", "source_context", "reason", "evidence_refs")
        for row in result.get("feature_comparisons", [])
    ]
    public["highly_relevant_works"] = [
        _fields(row, "work_id", "evidence_ids", "relevance_reason")
        for row in result.get("highly_relevant_works", [])
    ]
    public["review_evidence"] = [
        _fields(row, "evidence_id", "work_id", "artifact_id", "char_start", "char_end", "exact_quote")
        for row in result.get("review_evidence", [])
    ]
    if result.get("supplement_request"):
        public["supplement_request"] = _fields(result["supplement_request"], "reason", "missing_aspects", "suggested_focus")
    return public


def _public_sources(request, store_root, reader, folder):
    sources = []
    for item in reader.material_catalog(request):
        if not item["readable"]:
            continue
        namespace = ArtifactNamespace(item["namespace"])
        store = reference_store_for_artifact_namespace(namespace, output_root=store_root)
        artifact, _, raw = store.verify_artifact_file(request.subject_paper_id, item["artifact_id"])
        # Use the content digest as a filename, so shared sources are stored just once.
        relative = Path("sources") / f"{artifact.sha256}.txt"
        path = folder / relative
        if not path.exists():
            path.write_bytes(raw)
        sources.append({**_fields(item, "work_id", "artifact_id", "role", "version_label", "content_extent"),
                        "sha256": artifact.sha256, "path": relative.as_posix()})
    return sources


def write_blind_packets(destination, rows, base_requests, source_root):
    """Publish per-card A–D packets, with an independent random assignment for each card."""
    destination = Path(destination)
    blind = destination / "blind"
    key_path = destination / "blind-key.json"
    if blind.exists() or key_path.exists():
        raise FileExistsError("Blind packet or unblinding key already exists")
    groups = {card_id: {} for card_id in base_requests}
    for row in rows:
        group = groups[row["card_id"]]
        if row["arm"] in group:
            raise ValueError("Duplicate review arm for card")
        group[row["arm"]] = row["review"]
    arms = {arm for group in groups.values() for arm in group}
    if len(groups) != 4 or len(arms) != 4 or any(group.keys() != arms for group in groups.values()):
        raise ValueError("Expected the same four review arms for each of four cards")

    destination.mkdir(parents=True, exist_ok=True)
    store_root = Path(source_root).parent
    reader = ReviewerReaderTool(ReferenceArtifactReaderTool(ReferenceStore(output_root=store_root)))
    random = SystemRandom()
    key = {}
    with TemporaryDirectory(dir=destination) as staging:
        folder = Path(staging) / "blind"
        (folder / "sources").mkdir(parents=True)
        for number, (card_id, base) in enumerate(base_requests.items(), 1):
            request = NoveltyPointReviewRequest.model_validate(base)
            card, = request.cards
            if card.card_id != card_id or request.subject_paper_id != Path(source_root).name:
                raise ValueError("Frozen review input does not match the supplied card or source")
            candidates = list(groups[card_id].items())
            random.shuffle(candidates)
            responses = {}
            arms_by_label = {}
            for label, (arm, result) in zip("ABCD", candidates):
                responses[label] = _public_review(result)
                arms_by_label[label] = arm
            name = f"card-{number:02d}.json"
            packet = {
                "novelty_point": _fields(base["novelty_point"], "point_id", "claim", "technical_features"),
                "card": _fields(base["cards"][0], "card_id", "document_title", "main_contribution", "overlaps",
                                "differences", "evidence_ids"),
                "input_evidence": [
                    _fields(item, "evidence_id", "work_id", "artifact_id", "quote", "locator")
                    for item in base["evidence"] if item["evidence_id"] in card.evidence_ids
                ],
                "sources": _public_sources(request, store_root, reader, folder),
                "responses": responses,
            }
            _json(folder / name, packet)
            key[name] = {"card_id": card_id, "arm_by_label": arms_by_label,
                         "packet_sha256": hashlib.sha256((folder / name).read_bytes()).hexdigest()}
        _json(Path(staging) / "blind-key.json", key)
        (Path(staging) / "blind-key.json").rename(key_path)
        folder.rename(blind)
    return blind
