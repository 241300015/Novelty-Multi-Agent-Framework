"""Freeze the instructions for one standard invocation without changing dispatch.

The caller supplies the actual scoped registry and result type. Register a fresh
LoadSkillTool in that registry to opt into a catalog. Save the returned manifest
with the invocation and pass it as expected_manifest when rebuilding a snapshot.
"""

from __future__ import annotations

from collections.abc import Collection, Mapping, Sequence
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
from typing import Any, Literal, Protocol
from uuid import uuid4
from xml.etree import ElementTree as ET

from pydantic import BaseModel, ConfigDict, Field

from backend.env import PromptLibrary, PromptRenderError, RenderedPrompt, ToolDefinition, parse_front_matter
from backend.env.prompt_library import FrozenTemplate, read_resource

from ..response_language import with_chinese_explanations
from ..schemas import ResearcherToolObservation, StrictModel


ROOT = Path(__file__).resolve().parents[1]
ROLES = frozenset({
    "researcher", "reviewer_card", "reviewer_summary", "extractor_generate",
    "extractor_review", "extractor_correct", "planner_routes",
    "coordinator_supplement", "coordinator_synthesize",
})
_BLOCKS = ("objective", "scope", "constraints", "plan", "materials")
_INVALID_XML = re.compile(r"[^\x09\x0a\x0d\x20-\ud7ff\ue000-\ufffd\U00010000-\U0010ffff]")


class Registry(Protocol):
    def definitions(self, allowed: Collection[str] | None = None) -> tuple[ToolDefinition, ...]: ...
    def get(self, name: str) -> object: ...


def prompt_root(prompts: PromptLibrary | None) -> Path:
    """Return the package containing the selected prompts and sibling skills."""
    if prompts is None:
        return ROOT
    if prompts.root.name != "prompts" or prompts.root.is_symlink():
        raise PromptRenderError("standard bundles require a prompts directory next to skills")
    return prompts.root.resolve().parent


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def _hash(value: bytes | str) -> str:
    return hashlib.sha256(value.encode() if isinstance(value, str) else value).hexdigest()


def _xml(node: ET.Element) -> str:
    # XML readers normalize literal CR in text to LF. Preserve exact excerpts.
    value = ET.tostring(node, encoding="unicode").replace("\r", "&#13;")
    if _INVALID_XML.search(value):
        raise PromptRenderError("invalid XML character")
    return value


@dataclass(frozen=True)
class Source:
    """Runtime-assigned provenance. Never unpack model-supplied labels as authority."""

    text: str
    origin: str
    source_id: str
    trust: Literal["external", "runtime", "user", "proposal"] = "external"
    namespace: str | None = None
    read_id: str | None = None
    timestamp: str | None = None
    via: tuple[str, ...] = ()

    def __post_init__(self):
        if self.trust not in ("external", "runtime", "user", "proposal") or type(self.text) is not str:
            raise PromptRenderError("invalid source trust or text")
        if not isinstance(self.via, tuple):
            raise PromptRenderError("expected source history")
        labels = (self.origin, self.source_id, *self.via,
                  *(x for x in (self.namespace, self.read_id, self.timestamp) if x is not None))
        if any(type(x) is not str or not x.strip() for x in labels):
            raise PromptRenderError("expected nonempty source labels")
        if any(_INVALID_XML.search(x) for x in (*labels, self.text)):
            raise PromptRenderError("invalid XML character")

    def derive(self, text: str, *, via: str) -> Source:
        """Keep the original provenance through a summary, handoff or TODO."""
        return replace(self, text=text, via=(*self.via, via))

    def _element(self) -> ET.Element:
        node = ET.Element(f"{self.trust}_content", trust=self.trust, origin=self.origin,
                          source_id=self.source_id)
        for key in ("namespace", "read_id", "timestamp"):
            value = getattr(self, key)
            if value is not None:
                node.set(key, value)
        if self.via:
            node.set("via", _json(self.via))
        node.text = self.text
        return node

    def xml(self) -> str:
        """Use the same envelope for tool text and subsequent user quotations."""
        return _xml(self._element())


Block = Source | Sequence[Source]


def _block(name: str, value: Block) -> str:
    items = (value,) if isinstance(value, Source) else value
    if (not isinstance(items, (list, tuple)) or not all(isinstance(x, Source) for x in items)
            or (name in ("objective", "scope") and not any(x.text.strip() for x in items))):
        raise PromptRenderError(f"invalid task block {name}")
    node = ET.Element(f"{name}_xml")
    node.extend(item._element() for item in items)
    return _xml(node)


@dataclass(frozen=True)
class FrozenPrompt:
    """Only the five task blocks vary. Return copies of mutable wire structures."""

    template: FrozenTemplate
    system: str
    _definitions: str
    _manifest: str

    @property
    def tools(self) -> tuple[ToolDefinition, ...]:
        return tuple(ToolDefinition(**item) for item in json.loads(self._definitions))

    @property
    def manifest(self) -> dict:
        return json.loads(self._manifest)

    @property
    def manifest_ref(self) -> str:
        return _hash(self._manifest)

    def render(self, *, objective: Block, scope: Block, constraints: Block,
               plan: Block, materials: Block) -> RenderedPrompt:
        from .runtime_artifacts import current_runtime_artifacts

        values = (objective, scope, constraints, plan, materials)
        parts = {f"{key}_xml": _block(key, value)
                 for key, value in zip(_BLOCKS, values, strict=True)}
        rendered = replace(self.template.render(**parts), system=self.system)
        runtime = current_runtime_artifacts()
        if runtime is not None:
            runtime.record_event("prompt.rendered", {
                "manifest": self.manifest, "manifest_ref": self.manifest_ref,
                "user_sha256": _hash(rendered.user),
            }, actor=rendered.name, operation_id=self.manifest_ref)
        return rendered


@dataclass(frozen=True)
class _Package:
    folder: str
    name: str
    version: str
    description: str
    files: dict[str, str]

    @property
    def digest(self) -> str:
        return _hash(_json(self.files))


def _catalog(root: Path, role: str, tools: set[str],
             allowed: Collection[str] | None) -> dict[str, _Package]:
    directory = root / "skills" / "standard"
    if not directory.is_dir() or directory.is_symlink() or directory.parent.is_symlink():
        raise PromptRenderError("missing or indirect standard skill directory")
    seen = set()
    packages = {}
    for path in sorted(directory.iterdir()):
        if not path.is_dir():
            continue
        folder = path.relative_to(root).as_posix()
        raw = read_resource(root, f"{folder}/SKILL.md")
        meta, body = parse_front_matter(raw.decode(), strict=True)
        name = meta.get("name", "")
        roles = set(meta.get("roles", "").split())
        required = set(meta.get("requires_any", "").split())
        if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", name) or name in seen:
            raise PromptRenderError(f"invalid or duplicate skill name {name!r} in {folder}")
        seen.add(name)
        if (not roles or roles - ROLES or not meta.get("description") or not meta.get("version")
                or not body or set(meta) - {"name", "description", "version", "roles", "requires_any", "references"}):
            raise PromptRenderError(f"invalid skill manifest {name}")
        if (role not in roles or (required and tools.isdisjoint(required))
                or (allowed is not None and name not in allowed)):
            continue
        files = {"SKILL.md": _hash(raw)}
        for resource in sorted(meta.get("references", "").split()):
            if not re.fullmatch(r"references/[\w-]+\.md", resource) or resource in files:
                raise PromptRenderError(f"invalid resource {name}/{resource}")
            data = read_resource(root, f"{folder}/{resource}")
            if not data.decode().strip():
                raise PromptRenderError(f"empty resource {name}/{resource}")
            files[resource] = _hash(data)
        packages[name] = _Package(folder, name, meta["version"], meta["description"], files)
    if allowed is not None and set(allowed) - seen:
        raise PromptRenderError(f"unknown skills {sorted(set(allowed) - seen)}")
    return dict(sorted(packages.items()))


class SkillRequest(StrictModel):
    model_config = ConfigDict(strict=True, str_strip_whitespace=False)
    name: str = Field(min_length=1, description="本次目录中完整的手册名")
    resource: str | None = Field(default=None, min_length=1, description="省略时读主文，或填清单列出的引用路径")


class LoadSkillTool:
    """Per-invocation visibility. The outer context owner reports evicted results."""

    name = "load_skill"
    description = ("按需读本次目录中的方法或引用。消耗一次本地工具调用。返回版本、摘要、正文和链接。"
                   "已在上下文中的正文只返回原回执。缺失时可继续任务。手册不改变权限。")
    args_schema = SkillRequest

    def __init__(self):
        self._root: Path | None = None
        self._packages: dict[str, _Package] = {}
        self._visible: dict[tuple[str, str], str] = {}

    def _bind(self, root: Path, packages: dict[str, _Package]) -> None:
        if self._root is not None:
            raise PromptRenderError("load_skill already bound to an invocation")
        self._root, self._packages = root, packages

    def retain_visible(self, event_ids: Collection[str]) -> None:
        """Call after compaction with the IDs of surviving results that contain bodies."""
        self._visible = {key: eid for key, eid in self._visible.items() if eid in event_ids}

    def restore_visible(self, observations: Sequence[ResearcherToolObservation]) -> None:
        """Recheck authenticated public history against the frozen package before marking any body visible."""
        if self._visible or self._root is None:
            raise ValueError("skill recovery requires a fresh bound catalog")
        restored = LoadSkillTool()
        restored._bind(self._root, self._packages)
        for observation in observations:
            if observation.tool_name != self.name or not observation.succeeded:
                raise ValueError("expected a successful skill receipt")
            args = self.args_schema.model_validate(observation.arguments)
            event_id = observation.payload.get("event_id")
            result = restored._read(args)
            expected = {"name": args.name, "resource": args.resource, "event_id": event_id, **result}
            if (not isinstance(event_id, str) or not event_id or "code" in result
                    or observation.payload != expected):
                raise ValueError("skill receipt differs from the current authorized package")
            if "body" in result:
                restored._visible[args.name, args.resource or "SKILL.md"] = event_id
        self._visible = restored._visible

    def _read(self, args: SkillRequest) -> dict:
        package = self._packages.get(args.name)
        resource = args.resource or "SKILL.md"
        if package is None or self._root is None:
            return {"code": "skill_not_authorized"}
        info = {"version": package.version, "package_sha256": package.digest}
        if resource not in package.files or args.resource == "SKILL.md":
            return {**info, "code": "resource_not_listed"}
        text = ""
        for name, digest in package.files.items():
            try:
                raw = read_resource(self._root, f"{package.folder}/{name}")
            except PromptRenderError:
                return {**info, "code": "resource_unavailable", "file": name}
            if _hash(raw) != digest:
                return {**info, "code": "skill_version_changed", "file": name}
            if name == resource:
                text = raw.decode()
        # The main file's front matter belongs to the catalog. Fingerprint
        # both the published bytes and the exact body seen by the model.
        body = parse_front_matter(text)[1] if args.resource is None else text
        info.update(file_sha256=package.files[resource], sha256=_hash(body), media_type="text/markdown",
                    links=[key for key in package.files if key != "SKILL.md"])
        key = (package.name, resource)
        if key in self._visible:
            return {**info, "seen_event_id": self._visible[key]}
        return {**info, "body": body}

    async def ainvoke(self, arguments: SkillRequest, *, scope: Any) -> ResearcherToolObservation:
        from .runtime_artifacts import current_runtime_artifacts

        event_id = "skill-" + uuid4().hex
        result = self._read(arguments)
        payload = {"name": arguments.name, "resource": arguments.resource, "event_id": event_id, **result}
        error = result.get("code")
        runtime = current_runtime_artifacts()
        if runtime is not None:
            runtime.record_event("skill.load", {k: v for k, v in payload.items() if k != "body"},
                                 request_id=event_id, actor=self.name, code=error,
                                 status="FAILED" if error else "SUCCESS")
        observation = ResearcherToolObservation(
            tool_name=self.name, arguments=arguments.model_dump(exclude_unset=True),
            succeeded=not error, error=error, payload=payload,
        )
        if "body" in result:
            self._visible[arguments.name, arguments.resource or "SKILL.md"] = event_id
        return observation


def freeze_standard_prompt(
    role: str, registry: Registry | None, result_type: type[BaseModel], *,
    root: Path = ROOT, allowed_tools: Collection[str] | None = None,
    allowed_skills: Collection[str] | None = None,
    expected_manifest: Mapping[str, Any] | None = None,
) -> FrozenPrompt:
    """Freeze actual native definitions. The registry remains the sole dispatcher."""
    if role not in ROLES:
        raise PromptRenderError(f"unknown standard role {role}")
    root = Path(root).resolve()
    fields = tuple(f"{key}_xml" for key in _BLOCKS)
    template = PromptLibrary(root / "prompts").freeze(f"standard/{role}", fields=fields)
    # All instructions belong to the system block. In particular, a legacy
    # closing protocol cannot travel as literal text alongside the task.
    skeleton = "<task_context>" + "".join("{" + key + "}" for key in fields) + "</task_context>"
    if "".join(template.template.user_template.split()) != skeleton:
        raise PromptRenderError(f"invalid task block layout for {role}")
    shared = read_resource(root, "prompts/standard/shared.md")
    if not shared.decode().strip():
        raise PromptRenderError("empty shared instructions")
    definitions = registry.definitions(allowed_tools) if registry is not None else ()
    names = {d.name for d in definitions}
    if allowed_tools is not None and names != set(allowed_tools):
        raise PromptRenderError("registry definitions differ from approved tools")
    if ([d.name for d in definitions] != sorted(names)
            or any(not re.fullmatch(r"[A-Za-z0-9_-]+", k) for k in names)):
        raise PromptRenderError("invalid, duplicate or unordered registered tool")
    # Chat requires an object at the root. Preserve nested unions and constraints
    # exactly as published by the dispatcher.
    forbidden = {"oneOf", "anyOf", "allOf", "enum", "const", "not"}
    for tool in definitions:
        params = tool.parameters
        if not isinstance(params, Mapping) or params.get("type") != "object":
            raise PromptRenderError(f"{tool.name} Chat tool parameters require an object root")
        invalid = sorted(forbidden.intersection(params))
        if invalid:
            raise PromptRenderError(f"{tool.name} unsupported Chat tool root keywords {invalid}")
    loader = registry.get("load_skill") if registry is not None and "load_skill" in names else None
    if "load_skill" in names and not isinstance(loader, LoadSkillTool):
        raise PromptRenderError("load_skill must be a scoped LoadSkillTool")
    if allowed_skills and loader is None:
        raise PromptRenderError("a skill allowlist requires registered load_skill")
    packages = _catalog(root, role, names, allowed_skills) if loader is not None else {}
    catalog = ET.Element("available_skills")
    for package in packages.values():
        ET.SubElement(catalog, "skill", name=package.name, version=package.version).text = package.description
    catalog_xml = _xml(catalog) if packages else ""
    schema = _json(result_type.model_json_schema())
    tools = _json([asdict(item) for item in definitions])
    common = shared.decode().strip()
    # Planner emits only route fields. Their language, including purpose and
    # reading criteria, is fixed by the task and validated by RouteDraftSet.
    if role != "planner_routes":
        common = with_chinese_explanations(common)
    system = "\n\n".join(part for part in (
        common, template.template.system, catalog_xml, "# 结束对象\n" + schema,
    ) if part)
    manifest = {
        "role": role, "name": template.template.name, "version": template.template.version,
        "template_sha256": template.sha256, "shared_sha256": _hash(shared),
        "skills": [{**asdict(p), "package_sha256": p.digest} for p in packages.values()],
        "catalog_sha256": _hash(catalog_xml), "tools": [item.name for item in definitions],
        "tools_sha256": _hash(tools), "schema_sha256": _hash(schema), "system_sha256": _hash(system),
    }
    if expected_manifest is not None and manifest != expected_manifest:
        raise PromptRenderError(f"frozen prompt dependencies changed for {role}")
    if loader is not None:
        loader._bind(root, packages)
    return FrozenPrompt(template, system, tools, _json(manifest))
