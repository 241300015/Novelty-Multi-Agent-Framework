import asyncio

import pytest
from pydantic import ValidationError

from novelty_agent_framework.sandbox import ResearcherSandbox, ResearcherSystemContextRenderer
from novelty_agent_framework.schemas import (
    NoveltyPoint, ResearchTask, TaskResearchRequest,
    ResearcherSandboxPolicy, ResearcherVirtualIdentity,
)
from novelty_agent_framework.tools.researcher_registry import ResearcherToolRegistry


def request():
    point = NoveltyPoint(point_id="NP", claim="一种方法", technical_features=["方法"])
    task = ResearchTask(task_id="T", novelty_point_id="NP", task_type="search", language="zh")
    return TaskResearchRequest(subject_paper_id="paper", run_id="run", novelty_point=point, research_task=task)


def test_each_task_context_has_unique_session_and_stable_nonhuman_identity():
    sandbox = ResearcherSandbox()
    first = sandbox.create_context(request(), allowed_tools={"web_search"})
    second = sandbox.create_context(request(), allowed_tools={"web_search"})
    assert first.identity.session_id != second.identity.session_id
    assert first.identity.identity_id == second.identity.identity_id == "agent_researcher_v1"
    assert first.identity.is_human is False
    assert first.identity.has_novelty_search_qualification is False
    assert first.identity.affiliation == "unaffiliated_software_agent"


def test_identity_and_policy_security_flags_cannot_be_overridden():
    with pytest.raises(ValidationError):
        ResearcherVirtualIdentity(session_id="s", is_human=True)
    with pytest.raises(ValidationError):
        ResearcherSandboxPolicy(allowed_tools=frozenset(), allow_login=True)
    policy = ResearcherSandboxPolicy(allowed_tools=frozenset())
    assert not any((policy.allow_login, policy.allow_registration, policy.allow_payment,
                    policy.allow_file_upload, policy.allow_download, policy.allow_arbitrary_code))


def test_registry_rejects_unallowed_tool_before_resolution():
    context = ResearcherSandbox().create_context(request(), allowed_tools={"web_search"})
    observation = asyncio.run(ResearcherToolRegistry().execute("browser", {}, context=context))
    assert observation.succeeded is False
    assert "not allowed" in observation.error


def test_runtime_block_is_whitelisted_and_contains_no_credentials_or_task_text():
    context = ResearcherSandbox(public_contact_uri="https://example.org/project").create_context(
        request(), allowed_tools={"web_search"}, allowed_source_ids={"openalex"},
        allowed_web_routes={"chinaxiv"}, credential_aliases={"openalex"},
    )
    rendered = ResearcherSystemContextRenderer.render(context)
    assert "automated_research_assistant" in rendered
    assert "is_human: false" in rendered
    assert "openalex" in rendered and "chinaxiv" in rendered
    assert "一种方法" not in rendered
    assert "credential" not in rendered.lower()
