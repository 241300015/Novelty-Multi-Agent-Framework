"""Researcher 任务会话身份、能力策略和 system 安全投影。"""

from __future__ import annotations

import hashlib
import secrets
from dataclasses import dataclass

from ..schemas.sandbox import (
    ResearchExecutionContext,
    ResearcherSandboxPolicy,
    ResearcherVirtualIdentity,
)
from ..schemas.research import TaskResearchRequest


@dataclass(frozen=True)
class ResearcherSandbox:
    identity_id: str = "agent_researcher_v1"
    locale: str = "zh-CN"
    timezone: str = "Asia/Shanghai"
    public_contact_uri: str | None = None

    def create_context(
        self,
        request: TaskResearchRequest,
        *,
        allowed_tools: set[str] | frozenset[str],
        allowed_source_ids: set[str] | frozenset[str] = frozenset(),
        allowed_web_routes: set[str] | frozenset[str] = frozenset(),
        credential_aliases: set[str] | frozenset[str] = frozenset(),
    ) -> ResearchExecutionContext:
        nonce = secrets.token_bytes(32)
        session_id = hashlib.sha256(
            request.run_id.encode() + b"\x1f" + request.research_task.task_id.encode() + b"\x1f" + nonce
        ).hexdigest()[:24]
        identity = ResearcherVirtualIdentity(
            identity_id=self.identity_id,
            session_id=session_id,
            locale=self.locale,
            timezone=self.timezone,
            public_contact_uri=self.public_contact_uri,
        )
        policy = ResearcherSandboxPolicy(
            allowed_tools=frozenset(allowed_tools),
            allowed_source_ids=frozenset(allowed_source_ids),
            allowed_web_routes=frozenset(allowed_web_routes),
            credential_aliases=frozenset(credential_aliases),
        )
        return ResearchExecutionContext(request=request, identity=identity, sandbox_policy=policy)


class ResearcherSystemContextRenderer:
    """只把固定白名单字段写入 system runtime identity block。"""

    @staticmethod
    def render(context: ResearchExecutionContext) -> str:
        identity = context.identity
        policy = context.sandbox_policy
        fields = {
            "identity_id": identity.identity_id,
            "session_id": identity.session_id,
            "identity_type": identity.identity_type,
            "is_human": "false",
            "has_novelty_search_qualification": "false",
            "affiliation": identity.affiliation,
            "allowed_tools": ",".join(sorted(policy.allowed_tools)) or "none",
            "allowed_source_ids": ",".join(sorted(policy.allowed_source_ids)) or "none",
            "allowed_web_routes": ",".join(sorted(policy.allowed_web_routes)) or "none",
            "login_registration_payment": "forbidden",
        }
        lines = ["<runtime_identity>"]
        lines.extend(f"{key}: {value}" for key, value in fields.items())
        lines.append("</runtime_identity>")
        return "\n".join(lines)

    @staticmethod
    def public_summary(context: ResearchExecutionContext) -> dict[str, object]:
        return {
            "identity_type": context.identity.identity_type,
            "session_id": context.identity.session_id,
            "allowed_tools": sorted(context.sandbox_policy.allowed_tools),
            "allowed_source_ids": sorted(context.sandbox_policy.allowed_source_ids),
            "allowed_web_routes": sorted(context.sandbox_policy.allowed_web_routes),
            "login_registration_payment": "forbidden",
        }
