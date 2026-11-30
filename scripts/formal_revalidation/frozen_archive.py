"""Load the two immutable experiment revisions and verify their offline evidence."""

from copy import deepcopy
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from types import ModuleType

from novelty_agent_framework.ports import MetadataQuery

ROOT = Path(__file__).resolve().parents[2]
EXP = ROOT / "docs/experiments/formal-workflow-revalidation"
OUT = ROOT / "outputs/formal-revalidation/frozen"
RETURN_COUNT = "470da7c40117eaaa17e020bfbd9619af1c29b834"
IDENTITY = "2b4800f5722bc79ecba32dff5c0c1a29a2077b2e"
ARCHIVE = "docs/experiments/retrieval-return-count/"
ARCHIVE_FILES = ("freeze/pools.json", "materials/index.json",
                 "amendment/corrected-materials.json", "luna-profile.json")
ADAPTER_FILES = ("budget", "materials", "frozen_retrieval", "adjudicate", "downstream")
CORRECTED_BYLINES = {"1310.8211", "1902.11274", "1905.02793", "2005.12991"}
MISSING_ORIGINALS = {"2006.03267", "2010.07230"}


def digest(data):
    return sha256(data).hexdigest()


def fingerprint(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode("utf-8"))


@lru_cache(maxsize=512)
def git_blob(revision, path):
    return subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT)


def archive_json(path):
    return json.loads(git_blob(RETURN_COUNT, ARCHIVE + path))


def _load(name, revision, path, sibling):
    module = ModuleType(name)
    module.__file__ = str(ROOT.parent / sibling / path)
    module.__package__ = name.rpartition(".")[0]
    sys.modules[name] = module
    exec(compile(git_blob(revision, path), module.__file__, "exec"), module.__dict__)
    return module


@lru_cache(maxsize=1)
def archived_support():
    """Load only archive adapters. Their formal workflow imports resolve in this worktree."""
    package = ModuleType("scripts.return_count")
    package.__path__ = []
    sys.modules[package.__name__] = package
    adapters = {}
    for name in ADAPTER_FILES:
        adapters[name] = _load(f"scripts.return_count.{name}", RETURN_COUNT,
                               f"scripts/return_count/{name}.py", "retrieval-return-count")
    adapters["identity"] = _load(
        "scripts.formal_revalidation._archived_identity", IDENTITY,
        "scripts/evidence_loss/identity_frozen.py", "evidence-loss-diagnostics")
    return adapters


@lru_cache(maxsize=1)
def inputs():
    pools = archive_json("freeze/pools.json")
    materials = archive_json("materials/index.json")["works"]
    corrections = archive_json("amendment/corrected-materials.json")["works"]
    if set(corrections) != CORRECTED_BYLINES:
        raise ValueError("Unexpected historical authorship amendment")
    for ident, corrected in corrections.items():
        prior = materials[ident]
        changed = {key for key in set(prior) | set(corrected) if prior.get(key) != corrected.get(key)}
        if changed != {"authors"}:
            raise ValueError("Historical amendment altered evidence beyond byline")
        materials[ident] = corrected
    if {ident for ident, value in materials.items()
            if value["body_status"] != "available"} != MISSING_ORIGINALS:
        raise ValueError("Unexpected version availability in historical corpus")
    if {ident for strategies in pools.values() for pool in strategies.values()
            for ident in pool["ranked"]} != set(materials):
        raise ValueError("Frozen ranking and version catalog disagree")
    return pools, materials


@lru_cache(maxsize=100)
def _material_proof(ident):
    _, materials = inputs()
    material = materials[ident]
    adapters = archived_support()
    cache = adapters["materials"].cache_path
    url = f"https://arxiv.org/abs/{ident}v1"
    receipt_subpath = "materials/receipts/" + digest(url.encode()) + ".json"
    authoritative = git_blob(RETURN_COUNT, ARCHIVE + receipt_subpath)
    # The strict archive parser reads the receipt at its historical worktree path.
    # Check it against the immutable Git blob before allowing that parser to use it.
    receipt_path = adapters["identity"].ARCHIVE / receipt_subpath
    if receipt_path.read_bytes() != authoritative:
        raise ValueError("Authoritative version receipt differs from its pinned Git blob")
    receipt = json.loads(authoritative)
    meta = material["metadata_sha256"]
    if (receipt["status"] != 200 or receipt["url"] != url or receipt["sha256"] != meta
            or digest(cache(meta).read_bytes()) != meta):
        raise ValueError("Historical metadata body is missing or changed")
    body = None
    if material["body_status"] == "available":
        data = cache(material["sha256"]).read_bytes()
        if len(data) != material["byte_size"] or digest(data) != material["sha256"]:
            raise ValueError("Historical versioned original is missing or changed")
        body = material["sha256"]
    return {"arxiv_id": ident, "metadata_sha256": meta, "version_receipt_sha256": digest(authoritative),
            "original_sha256": body, "version": "v1"}


@lru_cache(maxsize=32)
def metadata_proof(case, strategy, actual_n):
    pools, materials = inputs()
    pool = pools[case][strategy]
    ids = pool["ranked"][:actual_n]
    provider = archived_support()["identity"].FrozenArxivIdentityMetadata(
        {ident: materials[ident] for ident in ids}, pool)
    rows = []
    for ident in ids:
        proof = deepcopy(_material_proof(ident))
        result = provider.retrieve(MetadataQuery(arxiv_id=ident, arxiv_version=1))
        if result.status != "found" or len(result.records) != 1:
            raise ValueError("Historical archive could not independently corroborate a selected work")
        record = result.records[0]
        if record.arxiv_id != ident or (1, materials[ident]["first_public_date"]) not in record.arxiv_version_history:
            raise ValueError("Independent source identity or v1 public date differs")
        rows.append({**proof, "displayed_edition": record.arxiv_version,
                     "edition_history": record.arxiv_version_history,
                     "independent_search_receipts": record.raw_metadata["observations"]})
    return rows


def archive_manifest():
    return {
        "frozen_sources": {ARCHIVE + name: {"git_commit": RETURN_COUNT,
                           "sha256": digest(git_blob(RETURN_COUNT, ARCHIVE + name))}
                           for name in ARCHIVE_FILES},
        "adapter_sources": {
            **{f"scripts/return_count/{name}.py": {"git_commit": RETURN_COUNT, "sha256":
                digest(git_blob(RETURN_COUNT, f"scripts/return_count/{name}.py"))} for name in ADAPTER_FILES},
            "scripts/evidence_loss/identity_frozen.py": {"git_commit": IDENTITY, "sha256":
                digest(git_blob(IDENTITY, "scripts/evidence_loss/identity_frozen.py"))},
        },
        "corrected_author_bylines": sorted(CORRECTED_BYLINES),
        "historical_originals_unavailable": sorted(MISSING_ORIGINALS),
        "unique_works": len(inputs()[1]),
        "historical_catalog": "The exact local SHA-256 artifact cache documented by retrieval-return-count.",
    }
