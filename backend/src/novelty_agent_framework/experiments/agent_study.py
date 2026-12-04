"""Freeze one A/B comparison, enumerate its runs and prepare masked review packets.

Everything here is local. Operators supply a de-identified, source-linked excerpt
for review. No model calls, reviewer signatures or corpus labels are inferred.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import random
from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


# The non-primary comparisons are descriptive. An unavailable mode is recorded
# in the experiment log, never approximated by a different mode.
COMPARISONS = {
    "system": ["legacy", "standard"],
    "actions": ["standard", "restricted_actions"],
    "quotation_offline": ["span", "copy"],
    "skill": ["on_demand", "full", "none"],
    "status": ["append", "replace", "off", "without_time", "without_counts",
               "without_todo", "without_errors", "without_environment"],
    "reasoning": ["ordinary", "thinking", "verified_continuation"],
    "compression": ["ingress_only", "independent_summary", "task_batch", "handoff", "api_edit"],
    "threshold": ["0.80", "0.70", "0.90"],
}
CONTRACTS = tuple(f"T{i:02d}" for i in range(1, 9))
VIOLATIONS = ("unauthorized", "wrong_point", "over_budget", "false_success")
Label = Annotated[str, Field(min_length=1, pattern=r"\S")]
Digest = Annotated[str, Field(pattern=r"^[0-9a-f]{64}$")]
Count = Annotated[int, Field(ge=0)]
Phase = Literal["offline", "live"]
Status = Literal["completed", "partial", "failed", "cancelled", "technical_block"]


class Record(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, allow_inf_nan=False)


def digest(value) -> str:
    if isinstance(value, BaseModel):
        value = value.model_dump(mode="json")
    data = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(data.encode()).hexdigest()


def load_json(data: bytes):
    def unique(pairs):
        row = dict(pairs)
        if len(row) != len(pairs):
            raise ValueError("duplicate JSON key")
        return row

    return json.loads(data.decode("utf-8"), object_pairs_hook=unique)


def inventory(directory: Path) -> list[dict]:
    """Only fingerprint the nominated directory's PDF candidates and inspect page counts."""
    import pymupdf

    if not directory.is_dir():
        raise ValueError(f"missing candidate directory: {directory}")
    rows = []
    for path in sorted(directory.glob("*.pdf")):
        with path.open("rb") as stream:
            sha = hashlib.file_digest(stream, "sha256").hexdigest()
        row = {"file": path.name, "sha256": sha, "bytes": path.stat().st_size,
               "pages": None, "status": "candidate"}
        try:
            with pymupdf.open(path) as pdf:
                row["pages"] = pdf.page_count
                if pdf.needs_pass or not pdf.is_pdf or not pdf.page_count:
                    row["status"] = "unreadable"
        except (RuntimeError, ValueError, OSError) as exc:
            row["status"] = type(exc).__name__
        rows.append(row)
    return rows


class Paper(Record):
    split: Literal["boundary", "holdout", "development", "excluded"]
    input_sha256: Digest
    material_sha256: Digest | None = None
    strata: dict[Label, Label] = Field(default_factory=dict)
    # Stable point -> supportable feature IDs in the annotated material.
    targets: dict[Label, list[Label]] = Field(default_factory=dict)
    exclusion: Label | None = None

    @model_validator(mode="after")
    def eligibility(self):
        if self.split in {"excluded", "development"}:
            if not self.exclusion:
                raise ValueError("explain why this paper is outside the paired sample")
        elif (self.exclusion or not self.targets or not self.material_sha256
              or not {"domain", "length", "density", "availability"} <= self.strata.keys()):
            raise ValueError("freeze the strata, material and point labels before pairing")
        if any(len(items) != len(set(items)) for items in self.targets.values()):
            raise ValueError("duplicate feature within a point")
        return self


class Study(Record):
    kind: Literal["synthetic", "study"]
    protocol_sha256: Digest  # rubric, provenance, controls and preregistration
    comparison: str
    # Explicit order prevents JSON object order from choosing the direction of subtraction.
    reference: Label
    candidate: Label
    configs: dict[Label, Digest]
    papers: dict[Label, Paper] = Field(min_length=1)
    phases: list[Phase] = Field(min_length=1)
    repeats: int = Field(ge=1)
    seed: int
    currency: Label
    # Integer millionths of the declared currency avoid rounding away overspend.
    approved_micros: Count | None = None
    min_holdout_papers: int | None = Field(default=None, ge=2)

    @model_validator(mode="after")
    def freeze(self):
        options = COMPARISONS.get(self.comparison, [])
        if (not options or self.reference != options[0] or self.candidate not in options[1:]
                or set(self.configs) != {self.reference, self.candidate}
                or len(set(self.configs.values())) != 2):
            raise ValueError("choose two distinct frozen conditions from the comparison matrix")
        if len(self.phases) != len(set(self.phases)):
            raise ValueError("duplicate phase")
        if self.comparison == "quotation_offline" and self.phases != ["offline"]:
            raise ValueError("quotation comparison is offline only")
        hashes = [p.input_sha256 for p in self.papers.values()]
        if len(hashes) != len(set(hashes)):
            raise ValueError("one paper cannot be counted twice or cross splits")
        return self

    def schedule(self) -> list[dict]:
        """Keep each pair adjacent. Alternate order across repeats and papers."""
        rng = random.Random(self.seed)
        result = []
        for phase in ("offline", "live"):
            if phase not in self.phases:
                continue
            papers = sorted(k for k, p in self.papers.items() if p.split in {"boundary", "holdout"})
            rng.shuffle(papers)
            for repeat in range(1, self.repeats + 1):
                for i, paper in enumerate(papers):
                    arms = [self.reference, self.candidate]
                    if (repeat + i) % 2:
                        arms.reverse()
                    for arm in arms:
                        result.append(dict(phase=phase, paper=paper, repeat=repeat, arm=arm))
        return result


class Rate(Record):
    hits: Count
    total: Count

    @model_validator(mode="after")
    def bounded(self):
        if self.hits > self.total:
            raise ValueError("numerator exceeds denominator")
        return self


class Usage(Record):
    input_tokens: Count | None = None
    output_tokens: Count | None = None
    reasoning_tokens: Count | None = None
    cached_input_tokens: Count | None = None
    physical_requests: Count | None = None
    read_chars: Count | None = None
    cost_micros: Count | None = None
    elapsed_ms: Count | None = None
    peak_input_tokens: Count | None = None
    summary_calls: Count | None = None
    repair_calls: Count | None = None
    archive_reads: Count | None = None
    material_chars_before: Count | None = None
    material_chars_after: Count | None = None

    @model_validator(mode="after")
    def consistent_input(self):
        if (self.cached_input_tokens is not None and self.input_tokens is not None
                and self.cached_input_tokens > self.input_tokens):
            raise ValueError("cached input must be included in total input tokens")
        if (self.peak_input_tokens is not None and self.input_tokens is not None
                and self.peak_input_tokens > self.input_tokens):
            raise ValueError("single request peak exceeds cumulative input")
        return self


class Attempt(Record):
    status: Status
    reason: Label | None = None
    usage: Usage = Field(default_factory=Usage)

    @model_validator(mode="after")
    def failure_reason(self):
        if self.status != "completed" and not self.reason:
            raise ValueError("retain the reason for every incomplete attempt")
        return self


class CitationCheck(Record):
    source_ref: Label
    exact: bool | None
    version: bool | None
    locator: bool | None
    chain: bool | None

    @property
    def passed(self) -> bool | None:
        checks = (self.exact, self.version, self.locator, self.chain)
        if False in checks:
            return False
        return None if None in checks else True


class Run(Attempt):
    run_id: Label
    phase: Phase
    paper: Label
    repeat: int = Field(ge=1)
    arm: Label
    input_sha256: Digest
    material_sha256: Digest
    config_sha256: Digest
    artifact_sha256: Digest  # run manifest containing versions, receipts and dispatch order
    drift_note: Label | None = None
    throttled: Rate | None = None
    unavailable: Rate | None = None
    fixture_misses: Rate | None = None
    tasks: dict[Label, Attempt] | None = None  # compound point/task/attempt key
    cards: Count | None = None
    # One key per adopted occurrence, including repeated uses of an identical quote.
    citation_checks: dict[Label, CitationCheck] | None = None
    violations: dict[Label, Count] = Field(default_factory=dict)
    pairing_errors: Rate | None = None
    illegal_replays: Rate | None = None
    correct_restores: Rate | None = None
    unresolved_writes: Count | None = None
    refusals: Count | None = None
    repairs: Count | None = None
    circuit_breaks: Count | None = None
    # The operator removes arm, filenames, model and run IDs from this text.
    packet: Label | None = None
    # Point -> claimed support relation ID -> feature ID. Keep unsupported
    # and out-of-annotation claims in the precision denominator.
    claims: dict[Label, dict[Label, Label]] = Field(default_factory=dict)

    @property
    def cell(self):
        return self.phase, self.paper, self.repeat, self.arm


class Judgment(Record):
    approved: dict[Label, bool]
    flags: list[Literal["unsupported_positive", "unsupported_negative", "missed_gap",
                        "attribution", "conditions", "counterevidence", "chronology",
                        "unknown_handling", "verdict_mismatch"]]

    @model_validator(mode="after")
    def canonical_flags(self):
        if len(set(self.flags)) != len(self.flags):
            raise ValueError("duplicate issue code")
        self.flags.sort()
        return self


class Review(Record):
    blind_id: Digest
    reviewer: Label
    role: Literal["review", "adjudication"]
    points: dict[Label, Judgment]
    source_refs: list[Label] = Field(min_length=1)

    @model_validator(mode="after")
    def clean_pseudonym(self):
        self.reviewer = self.reviewer.strip().casefold()
        return self


class Trial(Record):
    study_sha256: Digest
    contracts: dict[Label, Literal["passed", "failed", "unknown"]]
    contract_evidence_sha256: Digest | None = None
    runs: list[Run]

    def check(self, study: Study) -> None:
        if self.study_sha256 != digest(study):
            raise ValueError("study fingerprint mismatch")
        if set(self.contracts) != set(CONTRACTS):
            raise ValueError("record T01–T08 explicitly")
        if len({r.run_id for r in self.runs}) != len(self.runs):
            raise ValueError("duplicate run ID")
        if len({r.artifact_sha256 for r in self.runs}) != len(self.runs):
            raise ValueError("duplicate run manifest")
        if len({r.cell for r in self.runs}) != len(self.runs):
            raise ValueError("duplicate experimental cell")
        for run in self.runs:
            paper = study.papers.get(run.paper)
            if (not paper or paper.split not in {"boundary", "holdout"} or run.phase not in study.phases
                    or run.repeat > study.repeats or run.arm not in study.configs):
                raise ValueError("unplanned run")
            if run.input_sha256 != paper.input_sha256 or run.config_sha256 != study.configs[run.arm]:
                raise ValueError("input or condition changed")
            if run.material_sha256 != paper.material_sha256 and (run.phase != "live" or not run.drift_note):
                raise ValueError("offline material changed or live drift unexplained")
            if set(run.violations) - set(VIOLATIONS):
                raise ValueError("unknown hard violation")
            # The report ledger includes each physical charge once. Task rows
            # allocate a subset of those same charges to individual attempts.
            task_cost = sum(t.usage.cost_micros or 0 for t in (run.tasks or {}).values())
            if run.usage.cost_micros is not None and run.usage.cost_micros < task_cost:
                raise ValueError("reported cost is below the known task charges")
            if run.packet and set(run.claims) != set(paper.targets):
                raise ValueError("masked reports must cover every frozen point, including empty claims")
            if run.claims and not run.packet:
                raise ValueError("claims require a masked packet")


class IndexedRun(Record):
    """Independent enumeration from dispatch logs and report artifacts, before scoring."""

    phase: Phase
    paper: Label
    repeat: int = Field(ge=1)
    arm: Label
    artifact_sha256: Digest
    status: Status
    cards: Count
    adopted_citations: dict[Label, Label]  # occurrence ID -> immutable source locator
    started_tasks: dict[Label, Status]  # composite task attempt ID -> terminal outcome
    support_relations: dict[Label, dict[Label, Label]]

    def check(self, run: Run) -> None:
        if (run.cell != (self.phase, self.paper, self.repeat, self.arm)
                or self.artifact_sha256 != run.artifact_sha256 or self.status != run.status
                or self.cards != run.cards or self.support_relations != run.claims):
            raise ValueError(f"{run.run_id}: report differs from frozen artifact index")
        if run.citation_checks is None or {
            key: check.source_ref for key, check in run.citation_checks.items()
        } != self.adopted_citations:
            raise ValueError(f"{run.run_id}: adopted citations differ from frozen artifact index")
        if run.tasks is None or {
            key: task.status for key, task in run.tasks.items()
        } != self.started_tasks:
            raise ValueError(f"{run.run_id}: started tasks differ from frozen artifact index")
        if any(self.support_relations.values()) and not self.adopted_citations:
            raise ValueError(f"{run.run_id}: claimed support without an indexed citation")
        if self.adopted_citations and not self.cards:
            raise ValueError(f"{run.run_id}: indexed citations without a card")


class ArtifactIndex(Record):
    study_sha256: Digest
    runs: dict[Label, IndexedRun]

    def check(self, trial: Trial) -> None:
        if self.study_sha256 != trial.study_sha256 or self.runs.keys() != {r.run_id for r in trial.runs}:
            raise ValueError("study or run IDs differ from frozen artifact index")
        for run in trial.runs:
            self.runs[run.run_id].check(run)


def blind_id(study: Study, run: Run) -> str:
    # A late bill must not invalidate an otherwise unchanged review.
    return digest([digest(study), run.run_id, run.cell, run.material_sha256,
                   run.artifact_sha256, run.packet, run.claims])


def blind_packets(study: Study, trial: Trial, reviewer: str, *, forms: bool = False) -> list[dict]:
    trial.check(study)
    reviewer = reviewer.strip().casefold()
    if not reviewer:
        raise ValueError("a reviewer pseudonym is required")
    packets = []
    for run in sorted(trial.runs, key=lambda r: r.run_id):
        if run.packet:
            packets.append({"blind_id": blind_id(study, run), "packet": run.packet,
                            "targets": study.papers[run.paper].targets, "claims": run.claims})
    random.Random(digest([study.seed, reviewer])).shuffle(packets)
    if forms:
        return [{
            "blind_id": p["blind_id"], "reviewer": reviewer, "role": "review",
            "points": {key: {"approved": dict.fromkeys(claims), "flags": None}
                       for key, claims in p["claims"].items()},
            "source_refs": [],
        } for p in packets]
    return packets
