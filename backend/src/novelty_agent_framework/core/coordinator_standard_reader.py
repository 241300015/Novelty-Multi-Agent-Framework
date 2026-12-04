"""Native supplement reads stay within one trigger's verified material list."""
from __future__ import annotations

from pydantic import ConfigDict

from ..schemas import ResearcherToolObservation
from ..schemas.failures import CodedFailure, FailureCode as C
from ..tools.coordinator_reader import CoordinatorReadArguments, CoordinatorReaderTool
from .failure_classification import material_failure_code
from .standard_loop import LoopState, Permit, Problem, Verified
from .standard_prompts import Source


class ReadArguments(CoordinatorReadArguments):
    # A trailing space may be part of a JSON key. Never normalize it to another key.
    model_config = ConfigDict(strict=True, str_strip_whitespace=False)


class StandardCoordinatorReader(CoordinatorReaderTool):
    args_schema = ReadArguments

    def history_check(self, scope):
        grants = {m.material_id: m.model_copy(deep=True) for m in scope.material_index}

        def check(state: LoopState) -> None:
            current = {m.material_id: m for m in state.scope.material_index}
            if len(current) != len(state.scope.material_index):
                raise PermissionError("ambiguous Coordinator material grant")
            checked = set()
            for row in state.records:
                if row.call.name != self.name or row.view["status"] not in {"ok", "empty", "reused"}:
                    continue
                args = self.args_schema.model_validate(row.arguments)
                ref = current.get(args.material_id)
                if ref is None or ref != grants.get(args.material_id):
                    raise PermissionError("Coordinator material grant changed")
                read = row.observation.payload.get("read_result") if row.observation else None
                if not read or row.version != ref.sha256 or not _matches(read, ref, args):
                    raise ValueError("Coordinator read no longer matches its grant")
                key = (ref.path, ref.sha256)
                if key not in checked:
                    try:
                        self._verified_bytes(ref)
                    except (OSError, RuntimeError) as exc:
                        raise ValueError("Coordinator material is unavailable") from exc
                    checked.add(key)

        return check

    async def ainvoke(self, arguments, *, scope):
        try:
            return await super().ainvoke(arguments, scope=scope)
        except (CodedFailure, OSError, UnicodeDecodeError) as exc:
            code = material_failure_code(exc).value
            return ResearcherToolObservation(
                tool_name=self.name, arguments=arguments.model_dump(), succeeded=False,
                error=code, payload={"code": code},
            )

    def project_model_context(self, observation):
        if not observation.succeeded:
            return {}
        read = observation.payload["read_result"]
        return {
            **{key: read[key] for key in ("material_id", "kind", "point_id", "sha256", "read_id",
                                          "char_start", "char_end", "has_more")},
            "text": Source(read["text"], "reader", read["material_id"], read_id=read["read_id"]).xml(),
            "next_ref": ({**observation.arguments, "char_start": read["char_end"]}
                         if read["has_more"] else None),
        }


def authorize_read(state, name, args):
    materials = {m.material_id: m for m in state.scope.material_index}
    ref = materials.get(args.material_id)
    if ref is None:
        return Problem(C.TOOL_SCOPE_DENIED.value, "只可读取本次材料清单中的对象。",
                       "material_id", sorted(materials), True)
    return Permit(read_chars=args.max_chars, version=ref.sha256)


def verified_reads(state):
    return {row.view["data"]["read_id"]: row.view["data"] for row in state.records
            if row.view["status"] == "ok"}


def _matches(read, ref, args):
    bound = {
        "material_id": ref.material_id, "kind": ref.kind, "point_id": ref.point_id,
        "path": ref.path, "json_pointer": ref.json_pointer + args.content_pointer,
        "sha256": ref.sha256,
    }
    return all(read.get(k) == v for k, v in bound.items())


def verify_read(state, name, args, observation):
    if not observation.succeeded:
        code = observation.payload["code"]
        pointer = code == C.TOOL_ARGUMENT_SCHEMA.value
        return Verified(status="error", error=Problem(
            code, "指针未在本条记录内解析。" if pointer else "无法核实本次材料。请保留缺口。",
            "content_pointer" if pointer else "material_id", retryable=pointer,
        ))
    ref = next(m for m in state.scope.material_index if m.material_id == args.material_id)
    read = observation.payload["read_result"]
    size = len(read["text"])
    if (observation.arguments != args.model_dump()
            or not _matches(read, ref, args)
            or not read["read_id"] or read["read_id"] in verified_reads(state)
            or read["char_end"] != read["char_start"] + size or size > args.max_chars
            or not 0 <= read["char_start"] <= args.char_start
            or (size and read["char_start"] != args.char_start)
            or (read["has_more"] and size != args.max_chars)):
        return Problem(C.READER_VERIFICATION_FAILED.value, "读取回执与获准位置不一致。")
    return Verified(status="ok" if size else "empty", read_chars=size,
                    refs=(read["read_id"],) if size else ())
