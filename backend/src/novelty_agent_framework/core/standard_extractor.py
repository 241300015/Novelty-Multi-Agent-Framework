"""Native paper reading for extraction, independent review and scoped correction."""

from __future__ import annotations

import asyncio
from contextlib import nullcontext
from dataclasses import replace
from itertools import combinations
import json
from typing import Literal
from uuid import uuid4

from pydantic import Field, ValidationError

from backend.env import ChatMessage, PromptLibrary
from ..schemas import PaperDigest, ResearcherToolObservation, StrictModel
from ..schemas.failures import FailureCode as C
from ..tools.researcher_registry import ResearcherToolRegistry
from .extractor_harness import (
    DraftPoint, ExtractorHarness, ExtractorHarnessError, MissingContribution, PointReview,
)
from .paper_reading import PaperReadingError
from .runtime_artifacts import current_runtime_artifacts
from .standard_loop import BoundProblem, Completion, LoopLimits, Permit, Problem, Verified, run_standard
from .standard_prompts import Source, freeze_standard_prompt, prompt_root
from .standard_status import StatusBar


class Generation(StrictModel):
    points: list[DraftPoint] = Field(max_length=8)
    limitations: str = ""


class Comparison(StrictModel):
    point_ids: list[str] = Field(min_length=2, max_length=2)
    relation: Literal["duplicate", "distinct", "uncertain"]
    reason: str = Field(min_length=1)
    source_locations: list[str] = Field(min_length=1)


class Review(StrictModel):
    candidate_version: int = Field(ge=1)
    point_reviews: list[PointReview]
    missing_contributions: list[MissingContribution]
    comparisons: list[Comparison]
    limitations: str = ""


class Patch(StrictModel):
    target: str = Field(min_length=1, description="需修正的点 ID，或遗漏项标识 missing-0、missing-1 等")
    action: Literal["revise", "withdraw", "split", "add", "request_recheck"]
    points: list[DraftPoint] = Field(default_factory=list, max_length=3)
    reason: str = Field(min_length=1)


class Correction(StrictModel):
    candidate_version: int = Field(ge=1)
    retained_point_id: str | None = None
    repairs: list[Patch] = Field(default_factory=list)


class PaperRead(StrictModel):
    segment_id: str = Field(min_length=1, description="当前 PaperInput 分段目录中的完整 segment_id")


class PaperReadTool:
    name = "paper_read"
    description = (
        "读取本次目标论文的一个分段。返回冻结版本、原文、可引用位置和未读分段。"
        "每次调用消耗一次工具额度，实际读取和重试按段数与字符数计。"
        "目录预览只用于定位。只有提供的元数据位置和成功读取的位置可以引用。"
    )
    args_schema = PaperRead

    async def ainvoke(self, arguments: PaperRead, *, scope: StandardExtractorHarness):
        before = scope.read_attempt_chars
        try:
            scope._execute_segments([arguments.segment_id], origin=scope.role)
        except (PaperReadingError, ExtractorHarnessError) as exc:
            scope.read_failure = exc
            return ResearcherToolObservation(
                tool_name=self.name, arguments=arguments.model_dump(), succeeded=False,
                error=exc.code.value, payload={"charged_chars": scope.read_attempt_chars - before},
            )
        chunk = scope.reads[arguments.segment_id]
        return ResearcherToolObservation(
            tool_name=self.name, arguments=arguments.model_dump(), succeeded=True,
            payload={"version": scope.reader.reference.sha256, "segment_id": arguments.segment_id,
                     "source_location": chunk["source_location"], "start": chunk["start"], "end": chunk["end"],
                     "material": _chunk_source(chunk).xml(), "charged_chars": scope.read_attempt_chars - before,
                     "unread_segments": list(scope.trace["reading"]["unread_segments"])},
        )

    def project_model_context(self, observation):
        return observation.payload


_RESULTS = {"extractor_generate": Generation, "extractor_review": Review, "extractor_correct": Correction}


def _freeze(registry, prompts):
    return {role: freeze_standard_prompt(role, registry, result_type, root=prompt_root(prompts))
            for role, result_type in _RESULTS.items()}


def extractor_manifests(prompts: PromptLibrary | None = None) -> dict:
    frozen = _freeze(ResearcherToolRegistry([PaperReadTool()]), prompts)
    return {role: prompt.manifest for role, prompt in frozen.items()}


def _json(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def _chunk_source(chunk):
    return Source(chunk["text"], "paper_read", chunk["source_location"],
                  namespace="paper_input", read_id=chunk["segment_id"])


def _duplicate_pair(review):
    return next((row.point_ids for row in review.comparisons if row.relation == "duplicate"), None)


class StandardExtractorHarness(ExtractorHarness):
    """One shared frozen paper and budget, fresh model history for each judgment."""

    def __init__(self, *args, standard=None, resolve_client=None, **kwargs):
        from ..config.agent_modes import StandardOptions

        super().__init__(*args, **kwargs)
        self.standard = StandardOptions.model_validate({} if standard is None else standard)
        self.resolve_client = resolve_client
        self.registry = ResearcherToolRegistry([PaperReadTool()])
        self.frozen = _freeze(self.registry, self.prompts)
        self.trace.update(harness="extractor_standard_v1",
                          manifests={k: v.manifest for k, v in self.frozen.items()})
        self.read_failure = None

    def _model_calls_used(self):
        # In standard mode 'read' counts native tool dispatches, not model turns.
        return self.used["generate"] + self.used["review"]

    def _read_segment(self, segment):
        chunk = self.reader.read(segment)
        row = next(s for s in self.index["segments"] if s["segment_id"] == segment)
        start, end = row["start"], row["end"]
        ref = self.reader.reference
        location = f"paper:{ref.run_id}:{ref.sha256}:full_text[{start}:{end}]"
        if (any(chunk.get(k) != v for k, v in row.items())
                or chunk.get("text") != self.paper.full_text[start:end]
                or chunk.get("source_location") != location):
            raise PaperReadingError(C.READER_MANIFEST_INVALID, "segment differs from the frozen PaperInput")
        return chunk

    def _paper_scope(self):
        ref = self.reader.reference
        return {"paper_id": ref.paper_id, "run_id": ref.run_id, "sha256": ref.sha256,
                "candidate_version": self.version}

    @property
    def compression_scope(self):
        # Reads and remaining budgets change during a turn sequence. The frozen
        # paper, role and candidate version stay fixed until the next invocation.
        return {**self._paper_scope(), "role": self.role, "point_ids": tuple(self.points)}

    def _messages(self, review):
        ref = self.reader.reference
        snapshot = self._paper_scope()
        constraints = {
            "remaining": {k: v - self.used[k] for k, v in self.limits.items()},
            "read_segments_left": self.read_segment_limit - self.read_attempts,
            "read_chars_left": self.read_char_limit - self.read_attempt_chars,
            "unread_segments": self.trace["reading"]["unread_segments"],
        }
        plan = []
        if self.points:
            plan.append(Source(_json([p.model_dump() for p in self.points.values()]),
                               "extractor_generate", f"points-v{self.version}", "proposal"))
        if review is not None:
            plan.append(Source(review.model_dump_json(), "extractor_review", f"review-v{self.version}", "proposal"))
            constraints["duplicate_pair"] = _duplicate_pair(review)
        elif self.generation_feedback:
            plan.append(Source(_json(self.generation_feedback), "extractor_correct", "recheck", "proposal"))
        materials = [
            Source(_json({k: v for k, v in self.digest.items() if k != "paper_source"}),
                   "digest_preview", ref.sha256),
            Source(_json(self.index["segments"]), "segment_index", ref.sha256),
            *(Source(_json(m["text"]), "paper_metadata", m["source_location"]) for m in self.metadata),
            *(_chunk_source(row) for row in self.reads.values()),
        ]
        rendered = self.frozen[self.role].render(
            objective=Source(self.role, "workflow", "role", "runtime"),
            scope=Source(_json(snapshot), "workflow", "scope", "runtime"),
            constraints=Source(_json(constraints), "workflow", "limits", "runtime"),
            plan=plan, materials=materials,
        )
        return [ChatMessage("system", rendered.system), ChatMessage("user", rendered.user)]

    def _authorize(self, state, name, args):
        if state.scope is not self or name != "paper_read":
            return Problem(C.TOOL_SCOPE_DENIED.value, "Only this paper is available.")
        row = next((s for s in self.index["segments"] if s["segment_id"] == args.segment_id), None)
        if row is None:
            return Problem(C.TOOL_ARGUMENT_SCHEMA.value, "Unknown paper segment.", "segment_id", retryable=True)
        size = row["end"] - row["start"]
        # Reserve room for the one permitted same-version I/O retry when it fits.
        # The shared reader charges actual attempts before each physical read.
        attempts = min(2, self.read_segment_limit - self.read_attempts,
                       (self.read_char_limit - self.read_attempt_chars) // size)
        if attempts < 1:
            return Problem(C.BUDGET_EXHAUSTED.value, "Segment exceeds the remaining reading budget.")
        return Permit(read_chars=attempts * size, version=self.reader.reference.sha256)

    def _revalidate_history(self, state):
        # Reopen the frozen version without issuing a segment or charging a
        # second research read. A later role may also see earlier segments.
        paper, index = self.reader.load()
        if paper != self.paper or index != self.index:
            raise PaperReadingError(C.READER_MANIFEST_INVALID, "paper changed during extraction")

    def _verify_read(self, state, name, args, observation):
        data = observation.payload
        if self.read_failure is not None:
            code = self.read_failure.code.value
            return Verified(status="error", read_chars=data["charged_chars"],
                            error=Problem(code, "Frozen paper read failed."), stop_reason=code)
        row = self.reads[args.segment_id]
        if (data["version"] != self.reader.reference.sha256 or data["segment_id"] != args.segment_id
                or data["source_location"] != row["source_location"]
                or data["material"] != _chunk_source(row).xml()):
            return Verified(status="error", read_chars=data["charged_chars"],
                            error=Problem(C.READER_VERIFICATION_FAILED.value, "Paper read mismatch."),
                            stop_reason=C.READER_VERIFICATION_FAILED.value)
        return Verified(read_chars=data["charged_chars"], refs=(row["source_location"],))

    def _validate(self, result, review):
        if isinstance(result, Generation):
            self._drafts([p.model_dump() for p in result.points], minimum=0)
            return result, None
        if result.candidate_version != self.version:
            raise ValueError("candidate_version must match the current version")
        if isinstance(result, Review):
            pairs = {frozenset(pair): pair for pair in combinations(self.points, 2)}
            self._check_judgments(result, pairs, lambda row: frozenset(row.point_ids))
            return result, None
        pair = _duplicate_pair(review)
        if pair:
            if result.retained_point_id not in pair or result.repairs:
                raise ValueError("retain exactly one member of duplicate_pair without any other edits")
            return result, None
        if result.retained_point_id is not None:
            raise ValueError("no duplicate pair to resolve")
        rules = self._repair_rules(review)
        if len({item.target for item in result.repairs}) != len(result.repairs):
            raise ValueError("address each correction target exactly once")
        changes = []
        for patch in result.repairs:
            rule = rules.get((patch.target, patch.action))
            if rule is None:
                raise ValueError("target or action is outside the reviewed correction scope")
            changes.append((rule, patch.model_dump()))
        return result, self._compile_repairs(changes, {group for group, _ in rules})

    async def _invoke(self, role, review=None):
        self.role = role
        quota = "review" if role == "extractor_review" else "generate"
        limits = LoopLimits(max_turns=self.limits[quota] - self.used[quota],
                            max_tool_calls=self.limits["read"] - self.used["read"],
                            max_read_chars=self.read_char_limit - self.read_attempt_chars)
        invocation = f"extractor/{role}/{uuid4().hex}"
        audit = {"role": role, "candidate_version": self.version, "invocation_id": invocation, "events": []}
        self.trace["calls"].append(audit)

        def verify_completion(state, data):
            try:
                result = _RESULTS[role].model_validate(data, strict=True)
            except ValidationError as exc:
                # These public contracts contain only fixed fields and lists.
                # Drop the untrusted extra key, even when it resembles a field.
                issue = exc.errors(include_input=False, include_url=False)[0]
                path = issue["loc"][:-1] if issue["type"] == "extra_forbidden" else issue["loc"]
                return BoundProblem(C.MODEL_OUTPUT_SCHEMA.value, issue["type"],
                                    ".".join(map(str, path)), retryable=True)
            try:
                return Completion(self._validate(result, review))
            except ValueError as exc:
                code = getattr(exc, "code", C.MODEL_OUTPUT_SCHEMA)
                return Problem(code.value, str(exc), retryable=True)

        def record(kind, payload):
            if kind == "tool.paired":
                # The reader trace owns the original text. Keep the binding and disposition.
                view = payload["view"]
                payload = {"call_id": payload["call_id"], "status": view["status"],
                           "refs": view["refs"], "cost": view["cost"], "error": view["error"]}
            audit["events"].append({"kind": kind, **payload})

        status = StatusBar(
            self.standard.status_mode, allow_replace=self.standard.allow_status_replace,
            objective_ref=f"{role}/v{self.version}", invocation_id=invocation,
            facts=lambda _state: {
                "candidate_version": self.version,
                "point_ids": list(self.points),
                "read_segments": list(self.reads),
                "read_segments_left": self.read_segment_limit - self.read_attempts,
                "unread_segments": list(self.trace["reading"]["unread_segments"]),
            },
        )
        # Resolve after input validation. Compression needs the same deployment
        # profile, serializer and token counter as the actual chat request.
        client = self.resolve_client() if self.standard.compression.enabled and self.resolve_client else self.client
        runtime = current_runtime_artifacts()
        with runtime.invocation(invocation) if runtime is not None else nullcontext():
            result = await run_standard(
                client=client, registry=self.registry, scope=self,
                messages=self._messages(review), limits=limits, authorize=self._authorize,
                verify_result=self._verify_read, verify_completion=verify_completion,
                revalidate_history=self._revalidate_history,
                expected_tools=self.frozen[role].tools, standard=self.standard, status=status,
                options=replace(self.model_options, response_format=None), record=record,
            )
        self.used[quota] += result.state.turns_used
        self.used["read"] += result.state.tool_counts.get("paper_read", 0)
        audit.update(status=result.status, reason=result.reason, turns=result.state.turns_used)
        if self.read_failure is not None:
            raise self.read_failure
        if result.status == "cancelled":
            self.trace["execution_status"] = "cancelled"
            raise asyncio.CancelledError
        if result.status != "completed":
            if result.reason == C.READER_VERIFICATION_FAILED.value:
                # Preserve the paper reader's specific persistent failure code.
                self._revalidate_history(result.state)
            try:
                code = C(result.reason)
            except ValueError:
                code = C.MODEL_CALL_BUDGET if result.reason == "model_call_budget_exhausted" else C.UNKNOWN
            raise ExtractorHarnessError(code, f"{role} stopped: {result.reason}")
        # Reopen on acceptance, including a metadata-only path with no body reads.
        self.reader.load()
        draft, compiled = result.value
        audit["accepted"] = draft.model_dump(mode="json")
        return draft, compiled

    def run(self, digest: PaperDigest):
        return asyncio.run(self.arun(digest))

    async def arun(self, digest: PaperDigest):
        with self._reading_session(digest):
            self.trace["reading"]["generation_allowed"] = True
            generated, _ = await self._invoke("extractor_generate")
            self.points = {p.point_id: p for p in (self._new_point(d) for d in generated.points)}
            self._save_version()
            while True:
                review, _ = await self._invoke("extractor_review")
                self.trace["reviews"].append({"version": self.version, **review.model_dump(mode="json")})
                self.approved = {r.point_id: self.points[r.point_id] for r in review.point_reviews
                                 if r.status == "pass"}
                if len(self.approved) == len(self.points) and not review.missing_contributions:
                    return self._finish(True)
                if any(self.used[k] >= self.limits[k] for k in ("generate", "review")):
                    self._event(C.BUDGET_TURNS, "harness", "unresolved review at quota", action="stop")
                    return self._finish(False)
                patch, compiled = await self._invoke("extractor_correct", review)
                if pair := _duplicate_pair(review):
                    self._retain(pair, patch.retained_point_id, {"response": patch.model_dump()})
                else:
                    self.trace["corrections"].append({"kind": "semantic", "before_version": self.version,
                                                      "patch": patch.model_dump()})
                    self._commit_repair(*compiled)
                # Every revision, including a recheck request, needs a fresh independent review.
                self.approved.clear()
