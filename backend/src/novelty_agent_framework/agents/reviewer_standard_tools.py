"""Invocation-scoped Reviewer tools. Only checked results enter the citation ledger."""
from __future__ import annotations

import json

from pydantic import Field, create_model, model_validator

from ..core.failure_classification import material_failure_code
from ..core.reviewer_evidence import ReviewerEvidenceLedger
from ..core.reviewer_publication import ReviewDates
from ..core.standard_loop import Permit, Problem, Verified
from ..core.standard_prompts import Source
from ..schemas import ReaderArguments, ReferenceReadResult, ResearcherToolObservation
from ..schemas.failures import FailureCode as C, FailureEvent, FailureScope, make_failure
from ..schemas.reviewer_handoff import SummaryRecheckTarget
from .reviewer_standard_history import ReviewHistory


class Address(ReaderArguments):
    namespace: str | None = Field(default=None, min_length=1)


class CardRead(Address):
    artifact_id: str | None = Field(default=None, min_length=1)
    reads: list[Address] | None = Field(default=None, min_length=1, max_length=4)

    @model_validator(mode="after")
    def one_form(self):
        if self.reads is None:
            if self.artifact_id is None:
                raise ValueError("supply artifact_id or reads")
        elif self.model_fields_set != {"reads"}:
            raise ValueError("batch addresses belong inside reads")
        return self


class CardReader:
    name = "reader"
    description = ("读取本卡目录内的单段或 reads 批次。按 namespace 和 artifact_id 定位，"
                   "裸 ID 须唯一。char_start 为零起点，max_chars 受本次额度和目录上限约束。"
                   "如有后续，可用 next 里的地址继续。仅返回的非空片段取得本卡 evidence_id。")
    args_schema = CardRead

    def __init__(self, request, reader):
        self.reader = reader
        self.request = request
        # A startup manifest needs the configured schema before a card exists.
        self.catalog = reader.material_catalog(request) if reader is not None and request is not None else []
        self.ledger = ReviewerEvidenceLedger(request, self.catalog) if request is not None else None
        self.dates = ReviewDates.for_request(request, reader) if request is not None else None
        self.timing = {e.evidence_id: self.dates.evidence(e) for e in request.evidence} if request else {}
        self.issues = []
        self.history = ReviewHistory(request, reader, self.dates) if request is not None else None
        if request is not None:
            for item in request.evidence:
                if item.quote and item.evidence_id in request.cards[0].evidence_ids:
                    self.history.evidence(request.cards[0].card_id, item)
        if reader is not None:
            limit = min(reader.reader.max_chars_per_read, 16_000)
            size = (int, Field(default=min(reader.default_chars_per_read, limit), ge=1, le=limit))
            address = create_model("ReviewAddress", __base__=Address, max_chars=size)
            self.args_schema = create_model("ReviewRead", __base__=CardRead, max_chars=size,
                reads=(list[address] | None, Field(default=None, min_length=1, max_length=4)))

    def resolve(self, address):
        entries = [entry for entry in self.catalog if entry["artifact_id"] == address.artifact_id
                   and address.namespace in (None, entry["namespace"])]
        if len(entries) != 1:
            raise ValueError("use an unambiguous namespace and artifact_id in this card's catalog")
        return entries[0]

    def permit(self, args):
        addresses = args.reads or [args]
        for address in addresses:
            entry = self.resolve(address)
            self.dates.resolve(entry["namespace"], entry["artifact_id"], entry["work_id"])
        return Permit(read_chars=sum(a.max_chars for a in addresses))

    def _scope(self, entry):
        # The existing ReviewerReaderTool resolves a bare ID. Narrow its trusted
        # scope first so two namespaces containing the same ID stay independent.
        card, = self.request.cards
        evidence = [e for e in self.request.evidence if e.evidence_id in card.evidence_ids
                    and e.work_id == entry["work_id"]
                    and e.provenance.get("artifact_namespace", "research_reference") == entry["namespace"]]
        scoped = card.model_copy(update={"evidence_ids": [e.evidence_id for e in evidence]})
        return self.request.model_copy(update={"cards": [scoped], "evidence": evidence})

    async def _read(self, address):
        entry = self.resolve(address)
        args = ReaderArguments(artifact_id=address.artifact_id, char_start=address.char_start,
                               max_chars=address.max_chars)
        obs = await self.reader.ainvoke(args, scope=self._scope(entry))
        if not obs.succeeded:
            problems = [FailureEvent.model_validate(x) for x in obs.payload.get("execution_issues", [])]
            if problems:
                self.issues.extend(problems)
                return {"error": problems[0].code.value}
            raise ValueError("unverified Reader result")
        raw = ReferenceReadResult.model_validate(obs.payload["read_result"]).model_dump(mode="json")
        if (obs.tool_name != self.name or obs.arguments != args.model_dump() or raw["namespace"] != entry["namespace"]
                or raw["work_id"] != entry["work_id"]):
            raise ValueError("Reader changed the resolved address")
        key = (raw["namespace"], raw["artifact_id"])
        if raw["has_more"] and raw["char_end"] <= raw["char_start"]:
            raise ValueError("Reader did not advance the continuation")
        source = Source(raw["text"], "reader", raw["artifact_id"], namespace=raw["namespace"],
                        read_id=raw["read_id"]).xml()
        timing = self.dates.resolve(*key, raw["work_id"], sha256=raw["sha256"])
        item = self.history.register(self.ledger, raw, obs)
        if item:
            self.timing[item.evidence_id] = timing
        next_page = {"namespace": key[0], "artifact_id": key[1], "char_start": raw["char_end"],
                     "max_chars": address.max_chars} if raw["has_more"] else None
        return {"evidence_id": item.evidence_id if item else None, **timing,
                "namespace": key[0], "artifact_id": key[1], "sha256": raw["sha256"],
                "char_start": raw["char_start"], "char_end": raw["char_end"],
                "has_more": raw["has_more"], "next": next_page, "content": source}

    async def ainvoke(self, arguments, *, scope):
        results = []
        for address in arguments.reads or [arguments]:
            try:
                row = await self._read(address)
            except (OSError, KeyError, TypeError, ValueError) as exc:
                code = material_failure_code(exc)
                self.issues.append(make_failure(code, scope=FailureScope(
                    paper_id=scope.subject_paper_id, point_id=scope.novelty_point.point_id,
                    card_id=scope.cards[0].card_id, artifact_id=address.artifact_id),
                    message="Card read unavailable or inconsistent with the authorized source",
                    occurrence_id=str(len(self.issues))))
                # No trusted character count came back. Hold the reservation and
                # expose only the error. Explicit material failures above read zero.
                row = {"error": code.value, "reserved_chars": address.max_chars}
            results.append(row)
        ok = any("error" not in r for r in results)
        return ResearcherToolObservation(tool_name=self.name, arguments=arguments.model_dump(),
            succeeded=ok, error=None if ok else "Card reads failed", payload={"reads": results})

    def verify(self, obs):
        if "reads" not in obs.payload:
            return Problem(C.READER_VERIFICATION_FAILED.value, "Reader returned no verifiable records.")
        rows = obs.payload["reads"]
        errors = [r["error"] for r in rows if "error" in r]
        refs = [r["evidence_id"] for r in rows if r.get("evidence_id")]
        chars = sum(r.get("reserved_chars", 0) if "error" in r else r["char_end"] - r["char_start"]
                    for r in rows)
        if errors:
            return Verified(status="partial" if obs.succeeded else "error", read_chars=chars, refs=refs,
                            error=Problem(errors[0], "Use only the successful card reads.", retryable=True))
        return Verified(status="ok" if refs else "empty", read_chars=chars, refs=refs)

    def project_model_context(self, obs):
        return {"reads": obs.payload["reads"]}


class PointRecheck:
    name = "reviewer_recheck"
    description = ("只回查本点已完成单卡中指定 Work、特征实际引用的非空 evidence_ids 子集。"
                   "按整段字符计费。返回留存原文，不获取新材料，不改写单卡判断。")
    args_schema = SummaryRecheckTarget

    def __init__(self, verification, timing=None):
        self.verification = verification
        self.timing = timing or {}

    def permit(self, args):
        return Permit(read_chars=self.verification.measure(args))

    async def ainvoke(self, arguments, *, scope):
        record, count = self.verification.inspect(arguments)
        for quote in record["quotes"]:
            quote.update(self.timing.get(quote["evidence_id"], {}))
        self.verification.records.append(record)
        return ResearcherToolObservation(tool_name=self.name, arguments=arguments.model_dump(),
            succeeded=True, payload={"record": record, "read_chars": count})

    def verify(self, obs):
        return Verified(read_chars=obs.payload["read_chars"], refs=obs.arguments["evidence_ids"])

    def project_model_context(self, obs):
        record = obs.payload["record"]
        quotes = []
        for quote in record["quotes"]:
            eid = quote["evidence_id"]
            original = self.verification.sources[eid]
            provenance = getattr(original, "provenance", {})
            source = Source(quote["quote"], "retained_card_evidence", eid,
                            namespace=getattr(original, "namespace", provenance.get("artifact_namespace", "research_reference")),
                            read_id=getattr(original, "read_id", provenance.get("read_id")))
            limits = {}
            for field in ("content_extent", "version_label"):
                value = getattr(original, field, provenance.get(field))
                limits[field] = value if isinstance(value, str) else None
            quotes.append({**quote, "quote": source.xml(),
                           "limits": source.derive(json.dumps(limits, ensure_ascii=False), via="metadata").xml()})
        return {**record, "quotes": quotes}


def callbacks(registry):
    """Only the shared loop reserves and charges calls, characters and retries."""
    def authorize(state, name, args):
        if name == "load_skill":
            return Permit()
        try:
            return registry.get(name).permit(args)
        except ValueError as exc:
            return Problem(C.TOOL_SCOPE_DENIED.value, str(exc), retryable=True)

    def verify_result(state, name, args, obs):
        if name == "load_skill":
            if obs.succeeded:
                return Verified()
            return Verified(status="error", error=Problem(obs.error or "skill_failed", "Skill unavailable."))
        return registry.get(name).verify(obs)

    return authorize, verify_result
