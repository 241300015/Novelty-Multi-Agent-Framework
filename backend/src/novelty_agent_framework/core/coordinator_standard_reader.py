"""Native supplement reads stay within one trigger's verified material list."""
from __future__ import annotations

from pydantic import ConfigDict

from ..schemas import ResearcherToolObservation
from ..schemas.failures import CodedFailure, FailureCode as C
from ..tools.coordinator_reader import CoordinatorReadArguments, CoordinatorReaderTool
from .failure_classification import material_failure_code
from .standard_loop import Permit, Problem, Verified
from .standard_prompts import Source


class ReadArguments(CoordinatorReadArguments):
    # A trailing space may be part of a JSON key. Never normalize it to another key.
    model_config = ConfigDict(strict=True, str_strip_whitespace=False)


class StandardCoordinatorReader(CoordinatorReaderTool):
    args_schema = ReadArguments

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
    bound = {
        "material_id": ref.material_id, "kind": ref.kind, "point_id": ref.point_id,
        "path": ref.path, "json_pointer": ref.json_pointer + args.content_pointer,
        "sha256": ref.sha256,
    }
    if (observation.arguments != args.model_dump()
            or any(read.get(k) != v for k, v in bound.items())
            or not read["read_id"] or read["read_id"] in verified_reads(state)
            or read["char_end"] != read["char_start"] + size or size > args.max_chars
            or not 0 <= read["char_start"] <= args.char_start
            or (size and read["char_start"] != args.char_start)
            or (read["has_more"] and size != args.max_chars)):
        return Problem(C.READER_VERIFICATION_FAILED.value, "读取回执与获准位置不一致。")
    return Verified(status="ok" if size else "empty", read_chars=size,
                    refs=(read["read_id"],) if size else ())
