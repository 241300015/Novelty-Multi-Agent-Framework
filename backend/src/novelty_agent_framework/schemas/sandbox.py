"""任务级 Researcher 的诚实虚拟身份与能力沙箱。"""

from __future__ import annotations

from typing import Literal

from pydantic import AnyHttpUrl

from .domain import StrictModel
from .references import NonEmptyStr
from .research import TaskResearchRequest


class ResearcherVirtualIdentity(StrictModel):
    identity_id: NonEmptyStr = "agent_researcher_v1"
    session_id: NonEmptyStr
    identity_type: Literal["automated_research_assistant"] = "automated_research_assistant"
    display_name: Literal["Novelty Research Sandbox Assistant"] = "Novelty Research Sandbox Assistant"
    is_human: Literal[False] = False
    has_novelty_search_qualification: Literal[False] = False
    affiliation: Literal["unaffiliated_software_agent"] = "unaffiliated_software_agent"
    locale: NonEmptyStr = "zh-CN"
    timezone: NonEmptyStr = "Asia/Shanghai"
    public_contact_uri: AnyHttpUrl | None = None


class ResearcherSandboxPolicy(StrictModel):
    allowed_tools: frozenset[NonEmptyStr]
    allowed_source_ids: frozenset[NonEmptyStr] = frozenset()
    allowed_web_routes: frozenset[NonEmptyStr] = frozenset()
    network_policy_id: NonEmptyStr = "public-web-v1"
    credential_aliases: frozenset[NonEmptyStr] = frozenset()
    allow_login: Literal[False] = False
    allow_registration: Literal[False] = False
    allow_payment: Literal[False] = False
    allow_file_upload: Literal[False] = False
    allow_download: Literal[False] = False
    allow_arbitrary_code: Literal[False] = False


class ResearchExecutionContext(StrictModel):
    request: TaskResearchRequest
    identity: ResearcherVirtualIdentity
    sandbox_policy: ResearcherSandboxPolicy
