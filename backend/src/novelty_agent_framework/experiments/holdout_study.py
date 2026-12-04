"""Offline registration of the paired system comparison and all screened candidates.

Registration binds inputs, source, protocol and annotations before dispatch.
The separately deposited byte digest is the trust anchor. It cannot prove
timing, isolation from development, rights or annotation quality.
"""

from __future__ import annotations

from contextlib import closing
from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
import json
from pathlib import Path
import runpy
import sqlite3
from typing import Literal

from pydantic import Field, model_validator

from backend.env.holdout_budget import initialize, summary
from ..schemas.domain import PaperInput
from .agent_study import Digest, Label, Paper, Record, Study, digest, load_json


ROOT = Path(__file__).resolve().parents[4]
PACKAGE = Path("backend/src/novelty_agent_framework")
PAPERS = ("timesaf", "sparsepool", "lohrec", "anchored")
ARMS = ("legacy", "standard")
EXTRA = "__extra__"
SEED = 20261204
CAP = 18_087_149
ORIGINAL = Path("outputs/refactor/holdout-study/registration.json")
REVISED = Path("outputs/refactor/holdout-study-v2/registration.json")


def encoded(value) -> bytes:
    if isinstance(value, Record):
        value = value.model_dump(mode="json")
    return (json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True, indent=2) + "\n").encode()


def save(path: Path, value) -> str:
    raw = encoded(value)
    with path.open("xb") as stream:
        stream.write(raw)
    return sha256(raw).hexdigest()


def checked(path: Path, expected: str) -> bytes:
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError(f"file digest differs from registration: {path}")
    return raw


def local(root: Path, path: Path) -> Path:
    result = (root / path).resolve()
    if not result.is_relative_to(root.resolve()):
        raise ValueError("registration files must remain in this worktree")
    return result


class Pin(Record):
    path: Label
    sha256: Digest

    @classmethod
    def bind(cls, root: Path, path: Path):
        file = local(root, path)
        return cls(path=file.relative_to(root.resolve()).as_posix(), sha256=sha256(file.read_bytes()).hexdigest())

    def read(self, root: Path) -> bytes:
        if Path(self.path).is_absolute():
            raise ValueError("registration paths must be relative to the worktree")
        return checked(local(root, Path(self.path)), self.sha256)


class Feature(Record):
    description: Label
    locator: Label


class Point(Feature):
    features: dict[Label, Feature]


class Labels(Record):
    strata: dict[Label, Label]
    points: dict[Label, Point] = Field(min_length=1)

    @model_validator(mode="after")
    def reserved(self):
        if EXTRA in self.points or any(EXTRA in p.features for p in self.points.values()):
            raise ValueError(f"{EXTRA} is reserved for unmatched claims")
        return self

    def targets(self):
        return {**{key: sorted(point.features) for key, point in self.points.items()}, EXTRA: []}


class Eligibility(Record):
    paper_id: Label
    pdf_sha256: Digest
    input_sha256: Digest
    decision: Literal["include", "exclude"]
    license: Label
    history: Label
    basis: Label
    reviewer: Label


class Inputs(Record):
    paper_id: Label
    pdf: Pin
    source: Pin
    same_source: Pin
    selection: Pin
    pages: Pin
    input: Pin
    labels: Pin
    eligibility: Pin
    material: Pin

    def sample(self, root: Path) -> Paper:
        decision = Eligibility.model_validate(load_json(self.eligibility.read(root)))
        if ((decision.paper_id, decision.pdf_sha256, decision.input_sha256)
                != (self.paper_id, self.pdf.sha256, self.input.sha256)):
            raise ValueError("eligibility does not cover this publication and exact input")
        source = load_json(self.source.read(root))
        pdf = self.pdf.read(root)
        if (source.get("sha256") != self.pdf.sha256 or source.get("bytes") != len(pdf)
                or not pdf.startswith(b"%PDF-")):
            raise ValueError("publication bytes disagree with the intake record")
        selection = load_json(self.selection.read(root))
        self.pages.read(root)
        aliases = load_json(self.same_source.read(root))
        if (selection.get("paper_id") != self.paper_id or aliases.get("paper_id") != self.paper_id
                or selection.get("pdf_sha256") != self.pdf.sha256
                or selection.get("source_info_sha256") != self.source.sha256
                or selection.get("same_source_sha256") != self.same_source.sha256
                or selection.get("pages_sha256") != self.pages.sha256
                or selection.get("input_sha256") != self.input.sha256):
            raise ValueError("selection or same-source record disagrees with registered input")
        paper = PaperInput.model_validate(load_json(self.input.read(root)))
        if self.paper_id != paper.paper_id or self.paper_id != "paper-" + self.pdf.sha256[:24]:
            raise ValueError("PaperInput does not identify the registered PDF")
        labels = Labels.model_validate(load_json(self.labels.read(root)))
        if decision.decision == "exclude":
            return Paper(split="excluded", input_sha256=self.input.sha256, material_sha256=self.material.sha256,
                         strata=labels.strata, exclusion=decision.basis)
        return Paper(split="holdout", input_sha256=self.input.sha256, material_sha256=self.material.sha256,
                     strata=labels.strata, targets=labels.targets())


def execution_assets(root: Path) -> list[Pin]:
    """Freeze both boot paths, pricing, templates and shared execution code."""
    package = root / PACKAGE
    paths = {
        Path("scripts/run_holdout_arm.py"), Path("scripts/holdout_snapshot.py"),
        Path("scripts/holdout_study.py"), Path("scripts/collect_holdout_snapshot.py"),
        Path("docs/agent-refactor/prepare_holdout.py"),
        Path("docs/agent-refactor/verify_holdout_labels.py"),
        Path("backend/env/holdout_budget.py"), Path("config/profiles/openai-gpt6-luna.json"),
        Path("pyproject.toml"), Path("requirements.txt"),
    }
    paths.update(p.relative_to(root) for p in (root / "scripts").glob("holdout_snapshot*")
                 if p.suffix in {".py", ".json"})
    for base in (package, root / "backend/env"):
        for p in base.rglob("*.py"):
            if "experiments" not in p.relative_to(base).parts:
                paths.add(p.relative_to(root))
    for folder in ("prompts", "skills", "templates"):
        paths.update(p.relative_to(root) for p in (package / folder).rglob("*")
                     if p.is_file() and "__pycache__" not in p.parts)
    for pattern in ("*.example.json", "llm_pricing.json", "profiles/metadata-arxiv-with-doi.json"):
        paths.update(p.relative_to(root) for p in (package / "config").rglob(pattern))
    for name in ("agent_study", "agent_evaluation", "agent_archive", "holdout_study"):
        paths.add(PACKAGE / "experiments" / (name + ".py"))
    return [Pin.bind(root, p) for p in sorted(paths)]


def verify_material(root: Path, material: Pin, papers: dict[str, Inputs]) -> None:
    from scripts.collect_holdout_snapshot import rules
    from scripts.holdout_snapshot import verify_snapshot

    path = local(root, Path(material.path))
    manifest = verify_snapshot(path, material.sha256)
    if manifest.get("verification") != "independent_atom_v1":
        raise ValueError("this study requires independent Atom v1 verification")
    excluded = manifest["exclusions"]
    if (excluded != rules(path.parent)
            or {row["paper_id"]: row["intake_sha256"] for row in excluded}
            != {key: entry.same_source.sha256 for key, entry in papers.items()}):
        raise ValueError("snapshot exclusions differ from registered same-source records")
    verifier = runpy.run_path(str(local(root, Path("docs/agent-refactor/verify_holdout_labels.py"))))
    records = verifier["catalog"](path.parent / manifest["records_file"]["path"])
    for paper in papers.values():
        report = verifier["verify"](local(root, Path(paper.labels.path)).parent, records)
        if report["paper"] != paper.paper_id or report["labels_sha256"] != paper.labels.sha256:
            raise ValueError("annotation verification differs from registered input")


class PriorRun(Record):
    launch: Pin
    receipt: Pin


class Revision(Record):
    previous: Pin
    amendment: Pin
    prior_runs: list[PriorRun]
    prior_calls_sha256: Digest
    opening_budget: dict


class Registration(Record):
    version: Literal[1]
    frozen_at: Label
    protocol: Pin
    assets: list[Pin]
    closing_source: list[Pin]
    ledger_id: Label
    ledger_path: Label
    arms: dict[Label, Pin]
    papers: dict[Label, Inputs]
    study: Study
    study_sha256: Digest
    schedule: list[dict]
    revision: Revision | None = None


def _study(root, protocol, assets, arms, papers, revision=None):
    if set(papers) != set(PAPERS) or set(arms) != set(ARMS):
        raise ValueError("register every paper and both conditions")
    if len({p.pdf.sha256 for p in papers.values()}) != len(papers):
        raise ValueError("duplicate publication")
    material = papers[PAPERS[0]].material
    if any(p.material != material for p in papers.values()):
        raise ValueError("both conditions and every paper require the same snapshot")
    if not protocol.read(root).strip():
        raise ValueError("empty protocol")
    verify_material(root, material, papers)
    for arm, pin in arms.items():
        if load_json(pin.read(root)) != {"execution_mode": arm}:
            raise ValueError("wrong execution mode")
    # Bind the written protocol AND every external dependency into Study's
    # identity. Never expose these paths or registration keys to blind voters.
    lock = {"protocol": protocol.model_dump(), "assets": [p.model_dump() for p in assets],
            "papers": {k: p.model_dump() for k, p in papers.items()},
            "panels": ["ai", "human"], "tolerance": 0}
    if revision is not None:
        lock["revision"] = revision.model_dump(mode="json")
    samples = {k: p.sample(root) for k, p in papers.items()}
    if not any(p.split == "holdout" for p in samples.values()):
        raise ValueError("no eligible paper to schedule")
    return Study(kind="study", protocol_sha256=digest(lock), comparison="system",
                 reference="legacy", candidate="standard", configs={k: p.sha256 for k, p in arms.items()},
                 papers=samples,
                 phases=["offline", "live"], repeats=1, seed=SEED, currency="USD",
                 approved_micros=CAP, min_holdout_papers=None)


def _stamp(value):
    stamp = datetime.fromisoformat(value)
    if stamp.utcoffset() is None:
        raise ValueError("registration needs a time zone")
    return stamp


def _record(root, path, expected_sha256, *, previous=False):
    obj = Registration.model_validate(load_json(checked(path, expected_sha256)))
    _stamp(obj.frozen_at)
    if previous and (path != root.resolve() / ORIGINAL or obj.revision is not None):
        raise ValueError("only the original registration can be amended")
    if not previous and path == root.resolve() / ORIGINAL and (root / REVISED).exists():
        raise ValueError("original registration retired, use archived source for its closeout")
    if not previous and obj.assets != execution_assets(root):
        raise ValueError("execution source or configuration changed")
    # A predecessor is historical evidence. Its external digest binds the old
    # source pins. This exception must never authorize dispatch under that code.
    for i, pin in enumerate(obj.closing_source):
        checked(path.parent / f"closing-source-{i}.txt", pin.sha256)
    if obj.revision is not None and path != root.resolve() / REVISED:
        raise ValueError("wrong amended registration directory")
    ledger = (root.resolve() / ORIGINAL if obj.revision else path).parent / "budget.sqlite"
    if (path.name != "registration.json" or ledger.relative_to(root.resolve()).as_posix() != obj.ledger_path
            or ledger.resolve() != ledger or summary(ledger)["ledger_id"] != obj.ledger_id):
        raise ValueError("registration directory or budget ledger changed")
    study = _study(root, obj.protocol, obj.assets, obj.arms, obj.papers, obj.revision)
    if obj.study != study or obj.study_sha256 != digest(study) or obj.schedule != study.schedule():
        raise ValueError("study or dispatch schedule differs from locked inputs")
    for name, value in (("study.json", study), ("schedule.json", obj.schedule)):
        if local(root, path.parent / name).read_bytes() != encoded(value):
            raise ValueError(f"registration sidecar changed: {name}")
    return obj


def _prior_runs(root, old, previous_sha, cutoff):
    from scripts.run_holdout_arm import TERMINAL, identity

    base = (root.resolve() / ORIGINAL).parent / "runs"
    occupied = set(base.glob("*/*/*"))
    prior, keys = [], set()
    last = _stamp(old.frozen_at)
    for ordinal, slot in enumerate(old.schedule, 1):
        path = base / slot["phase"] / slot["paper"] / slot["arm"]
        if path not in occupied:
            break
        occupied.remove(path)
        if (path.resolve() != path or (path / "pending.json").exists()
                or any((path / name).is_symlink() for name in ("launch.json", "receipt.json", "retrieval.jsonl"))
                or not (path / "launch.json").is_file() or not (path / "receipt.json").is_file()):
            raise ValueError("previous slot unfinished or aliased")
        pins = PriorRun(launch=Pin.bind(root, path / "launch.json"), receipt=Pin.bind(root, path / "receipt.json"))
        launch = load_json(pins.launch.read(root))
        receipt = load_json(pins.receipt.read(root))
        expected = identity(old, previous_sha, ordinal)
        key = expected["budget_run_id"]
        audit = path / "retrieval.jsonl"
        audit_sha = Pin.bind(root, audit).sha256 if audit.exists() else None
        budget = receipt.get("budget") or {}
        observed = summary(root / old.ledger_path, run_id=key)
        if (receipt.get("status") not in TERMINAL or "started_at" not in launch
                or any(launch.get(k) != v for k, v in expected.items())
                or any(k not in receipt or receipt[k] != v for k, v in launch.items())
                or receipt.get("retrieval_sha256", "") != audit_sha
                or budget.get("ledger_id") != old.ledger_id or budget.get("run") != observed["run"]
                or observed["run"]["pending"] or observed["run"]["blocked"]
                or not last <= _stamp(receipt["started_at"]) <= _stamp(receipt["finished_at"]) <= cutoff):
            raise ValueError("previous receipt, chronology or settled ledger mismatch")
        last = _stamp(receipt["finished_at"])
        prior.append(pins)
        keys.add(key)
    if occupied or last > cutoff:
        raise ValueError("previous slots must form a terminal prefix before amendment")
    return prior, keys


def _history(root, previous, amendment, cutoff, *, revised_sha=None, opening=None):
    if previous.path != ORIGINAL.as_posix() or not amendment.read(root).decode("utf-8").strip():
        raise ValueError("amendment needs the fixed original registration and a written reason")
    old = _record(root, local(root, Path(previous.path)), previous.sha256, previous=True)
    ledger = root / old.ledger_path
    opening = summary(ledger) if opening is None else opening
    if opening["ledger_id"] != old.ledger_id or opening["pending"] or opening["blocked"]:
        raise ValueError("previous ledger is mismatched, pending or blocked")
    prior, keys = _prior_runs(root, old, previous.sha256, cutoff)
    if prior:
        last = load_json(prior[-1].receipt.read(root))["budget"]
        if {k: v for k, v in last.items() if k != "run"} != opening:
            raise ValueError("opening balance disagrees with last previous receipt")
    # Bind every original call, including retained unknown charges. Later runs
    # share the ledger and must leave those rows untouched.
    allowed = ({f"{revised_sha}:{s['phase']}:{s['paper']}:{s['arm']}" for s in old.schedule}
               if revised_sha else set())
    with closing(sqlite3.connect(ledger.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        db.row_factory = sqlite3.Row
        rows = []
        for row in db.execute("SELECT * FROM calls ORDER BY call_id"):
            if row["run_id"] in keys:
                rows.append(dict(row))
            elif row["run_id"] not in allowed:
                raise ValueError("unregistered call in shared ledger")
    return old, Revision(previous=previous, amendment=amendment, prior_runs=prior,
                         prior_calls_sha256=digest(rows), opening_budget=opening)


def _same_design(old, obj):
    if ((old.protocol, old.papers, old.schedule, old.ledger_id, old.ledger_path)
            != (obj.protocol, obj.papers, obj.schedule, obj.ledger_id, obj.ledger_path)
            or old.study.model_copy(update={"protocol_sha256": obj.study.protocol_sha256}) != obj.study):
        raise ValueError("amendment changed the protocol, samples, paired design or shared ledger")


def read_registration(path: Path, *, expected_sha256: str, root: Path = ROOT) -> Registration:
    obj = _record(root, local(root, Path(path)), expected_sha256)
    if revision := obj.revision:
        old, observed = _history(root, revision.previous, revision.amendment, _stamp(obj.frozen_at),
                                 revised_sha=expected_sha256, opening=revision.opening_budget)
        _same_design(old, obj)
        if observed != revision:
            raise ValueError("previous receipts or calls changed after amendment")
    return obj


def freeze(output: Path, *, protocol: Path, intake: Path, material: Path, root: Path = ROOT,
           revises: Path | None = None, previous_sha256: str | None = None,
           amendment: Path | None = None) -> str:
    """Write the anchor last. A partial directory never authorizes dispatch."""
    output = local(root, output)
    if output.name != "registration.json":
        raise ValueError("choose a fresh directory ending in registration.json")
    revision = None
    if any(x is not None for x in (revises, previous_sha256, amendment)):
        if revises is None or previous_sha256 is None or amendment is None:
            raise ValueError("supply --revises, --previous-sha256 and --amendment together")
        if output != root.resolve() / REVISED or local(root, revises) != root.resolve() / ORIGINAL:
            raise ValueError("wrong original or amended registration directory")
        previous = Pin(path=ORIGINAL.as_posix(), sha256=previous_sha256)
        old, revision = _history(root, previous, Pin.bind(root, amendment), datetime.now(timezone.utc))
    elif output == root.resolve() / REVISED or ((root / ORIGINAL).exists() and output != root.resolve() / ORIGINAL):
        raise ValueError("use the amendment path to continue the same budget")
    papers = {}
    shared = Pin.bind(root, material)
    for key in PAPERS:
        files = {name: Pin.bind(root, intake / key / filename) for name, filename in (
            ("pdf", "paper.pdf"), ("source", "source.json"), ("selection", "selection.json"),
            ("input", "paper-input.json"), ("labels", "labels.json"), ("same_source", "same-source.json"),
            ("pages", "pages.json"),
            ("eligibility", "eligibility.json"),
        )}
        papers[key] = Inputs(paper_id="paper-" + files["pdf"].sha256[:24], material=shared, **files)
    assets = execution_assets(root)
    closing_source = [Pin.bind(root, path) for path in (
        PACKAGE / "experiments/holdout_study_close.py", Path("scripts/holdout_study_close.py"),
    )]
    protocol_pin = Pin.bind(root, protocol)
    if revision and (protocol_pin != old.protocol or papers != old.papers):
        raise ValueError("amendment must keep the original protocol, samples and materials")
    # Validate intake and the complete material set before claiming a directory.
    verify_material(root, shared, papers)
    for paper in papers.values():
        paper.sample(root)
    output.parent.mkdir(parents=True, exist_ok=False)
    for i, pin in enumerate(closing_source):
        with (output.parent / f"closing-source-{i}.txt").open("xb") as stream:
            stream.write(pin.read(root))
    arms = {}
    for arm in ARMS:
        file = output.parent / f"{arm}.json"
        save(file, {"execution_mode": arm})
        arms[arm] = Pin.bind(root, file)
    study = _study(root, protocol_pin, assets, arms, papers, revision)
    if assets != execution_assets(root):
        raise ValueError("source changed during registration")
    if revision:
        ledger = root.resolve() / old.ledger_path
        policy = revision.opening_budget
    else:
        ledger = output.parent / "budget.sqlite"
        policy = initialize(ledger)
        if int(Decimal(policy["available_usd"]) * 1_000_000) != CAP:
            raise ValueError("registration and ledger caps disagree")
    obj = Registration(version=1, frozen_at=datetime.now(timezone.utc).isoformat(), protocol=protocol_pin,
                       closing_source=closing_source, ledger_id=policy["ledger_id"],
                       ledger_path=ledger.relative_to(root.resolve()).as_posix(),
                       assets=assets, arms=arms, papers=papers, study=study,
                       study_sha256=digest(study), schedule=study.schedule(), revision=revision)
    save(output.parent / "study.json", study)
    save(output.parent / "schedule.json", obj.schedule)
    if revision:
        _same_design(old, obj)
        if _history(root, revision.previous, revision.amendment, _stamp(obj.frozen_at)) != (old, revision):
            raise ValueError("previous study changed while amending")
    # Preserve the original wire format for the archived first-generation reader.
    return save(output, obj if revision else obj.model_dump(mode="json", exclude={"revision"}))
