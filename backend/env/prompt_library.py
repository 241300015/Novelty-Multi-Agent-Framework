"""版本化 Prompt 的加载与渲染。

提示词以数据文件形式存放在 ``prompts/`` 目录，通过 front matter 携带
``name`` / ``version`` / ``system`` 元数据，正文是 user 消息模板。
Agent 只负责提供业务变量，不在路由或 LangGraph 节点中拼接提示词。
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
import hashlib
from pathlib import Path
from string import Formatter
from textwrap import dedent
from typing import Any, Mapping


class PromptRenderError(RuntimeError):
    """提示词加载或渲染失败。"""


@dataclass(frozen=True)
class PromptTemplate:
    """一份未渲染的提示词模板。"""

    name: str
    version: str | None
    system: str
    user_template: str


@dataclass(frozen=True)
class RenderedPrompt:
    """渲染完成的 system / user 消息。"""

    name: str
    version: str | None
    system: str
    user: str


def parse_front_matter(text: str, *, strict: bool = False) -> tuple[dict[str, str], str]:
    """解析 ``---`` 包裹的简单 front matter，返回 (元数据, 正文)。"""

    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text

    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        return {}, text

    meta: dict[str, str] = {}
    current_key: str | None = None
    current_block: list[str] = []
    for line in lines[1:end]:
        if current_key is not None and not line.strip():
            current_block.append("")
            continue
        if line.startswith((" ", "\t")):
            if current_key is not None:
                current_block.append(line)
            continue
        if current_key is not None:
            meta[current_key] = dedent("\n".join(current_block)).strip()
            current_key = None
            current_block = []
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        current_key = key.strip()
        if strict and current_key in meta:
            raise PromptRenderError(f"重复的元数据字段 {current_key}")
        value = value.strip()
        if value == "|":
            current_block = []
        else:
            meta[current_key] = value
            current_key = None
    if current_key is not None:
        meta[current_key] = dedent("\n".join(current_block)).strip()

    body = "\n".join(lines[end + 1 :]).strip()
    return meta, body


def read_resource(root: Path, relative: str) -> bytes:
    """Read a named file inside a published bundle. Reject aliases and links."""
    parts = relative.split("/")
    if "\\" in relative or ":" in relative or any(p in {"", ".", ".."} for p in parts):
        raise PromptRenderError(f"无效资源名 {relative}")
    if root.is_symlink():
        raise PromptRenderError(f"资源根目录不能是链接 {root}")
    path = root
    for part in parts:
        path = path / part
        if path.is_symlink():
            raise PromptRenderError(f"资源不能是链接 {relative}")
    try:
        return path.read_bytes()
    except OSError as exc:
        raise PromptRenderError(f"无法读取资源 {relative}") from exc


@dataclass(frozen=True)
class FrozenTemplate:
    """One file revision. Only declared strings can enter its user message."""

    template: PromptTemplate
    fields: tuple[str, ...]
    sha256: str

    def render(self, **variables: str) -> RenderedPrompt:
        if set(variables) != set(self.fields) or any(type(v) is not str for v in variables.values()):
            raise PromptRenderError(f"模板 {self.template.name} 的变量缺失、多余或类型不符")
        t = self.template
        return RenderedPrompt(t.name, t.version, t.system, t.user_template.format(**variables))


class PromptLibrary:
    """按名称加载并渲染版本化提示词模板。"""

    def __init__(
        self,
        root: Path | str,
        *,
        fallbacks: Mapping[str, PromptTemplate] | None = None,
    ) -> None:
        self._root = Path(root)
        self._fallbacks = dict(fallbacks or {})
        self._templates: dict[str, PromptTemplate] = {}

    @property
    def root(self) -> Path:
        """Directory containing the selected templates, including a startup snapshot."""
        return self._root

    def freeze(self, name: str, *, fields: tuple[str, ...]) -> FrozenTemplate:
        """Start a new invocation from disk, independent of legacy cache and fallbacks."""
        data = read_resource(self._root, f"{name}.md")
        meta, body = parse_front_matter(data.decode("utf-8"), strict=True)
        if meta.get("name") != name or not meta.get("version") or not meta.get("system") or not body:
            raise PromptRenderError(f"模板 {name} 缺少正文、版本、系统指令或名称不符")
        try:
            slots = [(key, spec, conv) for _, key, spec, conv in Formatter().parse(body)
                     if key is not None]
        except ValueError as exc:
            raise PromptRenderError(f"模板 {name} 的占位符格式无效") from exc
        if (len(set(fields)) != len(fields) or any(not key.isidentifier() for key in fields)
                or Counter(slots) != Counter((key, "", None) for key in fields)):
            raise PromptRenderError(f"模板 {name} 必须各用一次声明的简单占位符")
        return FrozenTemplate(PromptTemplate(name, meta["version"], meta["system"], body),
                              fields, hashlib.sha256(data).hexdigest())

    def render(self, name: str, **variables: Any) -> RenderedPrompt:
        template = self._load(name)
        try:
            user = template.user_template.format(**variables)
        except KeyError as exc:
            raise PromptRenderError(
                f"提示词 {name} 缺少变量: {exc.args[0]}"
            ) from exc
        return RenderedPrompt(
            name=template.name,
            version=template.version,
            system=template.system,
            user=user,
        )

    def _load(self, name: str) -> PromptTemplate:
        if name in self._templates:
            return self._templates[name]

        template: PromptTemplate | None = None
        path = self._root / f"{name}.md"
        try:
            text = path.read_text(encoding="utf-8")
        except OSError:
            template = self._fallbacks.get(name)
        else:
            meta, body = parse_front_matter(text)
            template = PromptTemplate(
                name=meta.get("name", name),
                version=meta.get("version"),
                system=meta.get("system", "").strip(),
                user_template=body.strip(),
            )

        if template is None:
            raise PromptRenderError(f"提示词文件不存在: {path}")
        self._templates[name] = template
        return template
