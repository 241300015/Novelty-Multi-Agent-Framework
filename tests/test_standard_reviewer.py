"""Native Reviewer contracts. All model replies and source files are local fixtures."""
from __future__ import annotations

import asyncio
import json

import pytest

from backend.env import ModelResponse
from novelty_agent_framework.agents.evidence_reviewer import (
    EvidenceReviewerConfig, NoveltyEvidenceReviewer, _compact_summary_rows,
)
from novelty_agent_framework.agents.reviewer_standard_tools import CardReader, PointRecheck
from novelty_agent_framework.core.reviewer_summary import SummaryVerification
from novelty_agent_framework.schemas.reviewer_handoff import SummaryRecheckTarget
from novelty_agent_framework.tools import ResearcherToolRegistry, ReviewerReaderTool
from test_novelty_point_reviewer import RecordingReader, _request
from test_reviewer_summary_handoff import sample


def test_card_reader_disambiguates_namespaces_and_respects_configured_default():
    request = _request()
    other = request.evidence[0].model_copy(update={"evidence_id": "E-2",
        "provenance": {"artifact_namespace": "subject_reference"}})
    request.evidence.append(other)
    request.cards[0].evidence_ids.append(other.evidence_id)
    source = RecordingReader()
    reader = CardReader(request, ReviewerReaderTool(source, default_chars_per_read=99))
    with pytest.raises(ValueError, match="unambiguous"):
        reader.permit(reader.args_schema(artifact_id="artifact-1"))
    assert not source.requests
    args = reader.args_schema(reads=[{"artifact_id": "artifact-1", "namespace": "subject_reference"}])
    assert reader.permit(args).read_chars == 99
    obs = asyncio.run(reader.ainvoke(args, scope=request))
    assert source.requests[0].namespace.value == "subject_reference"
    assert reader.verify(obs).read_chars == len("source text")
    assert obs.payload["reads"][0]["evidence_id"] in reader.ledger.evidence


def test_recheck_requires_actual_feature_binding():
    request, card_reviews, _ = sample()
    rows, _ = _compact_summary_rows(request, card_reviews)
    tool = PointRecheck(SummaryVerification(request, rows, max_chars=16000, max_requests=2))
    target = SummaryRecheckTarget(card_id="C-1", work_id="work-1", feature_id="F1",
                                  evidence_ids=["rev_ev_0"], question="核对 F1")
    for wrong in ("rev_ev_2", "rev_ev_6", "foreign"):
        with pytest.raises(ValueError):
            tool.permit(target.model_copy(update={"evidence_ids": [wrong]}))
    assert not tool.verification.records
    assert tool.permit(target).read_chars == 8000
    obs = asyncio.run(tool.ainvoke(target, scope=request))
    visible = json.dumps(tool.project_model_context(obs))
    assert "SOURCE_0_" in visible and "SOURCE_1_" not in visible and "SOURCE_6_" not in visible


class Client:
    def __init__(self, *steps):
        self.steps = list(steps)
        self.calls = []

    async def acomplete(self, messages, *, options=None):
        self.calls.append((messages, options))
        step = self.steps.pop(0)
        if isinstance(step, BaseException):
            raise step
        if callable(step):
            step = step(messages)
        if isinstance(step, list):
            calls = [{"id": f"c{len(self.calls)}-{i}", "type": "function",
                      "function": {"name": name, "arguments": json.dumps(args)}}
                     for i, (name, args) in enumerate(step)]
            message = {"role": "assistant", "content": None, "tool_calls": calls}
            finish = "tool_calls"
        else:
            message = {"role": "assistant", "content": json.dumps(step)}
            finish = "stop"
        return ModelResponse(message["content"], raw={"choices": [{"message": message, "finish_reason": finish}]})


def reviewer(client, reader=None, **kwargs):
    tools = [reader] if reader else []
    return NoveltyEvidenceReviewer(client, tool_registry=ResearcherToolRegistry(tools),
        config=EvidenceReviewerConfig(execution_mode="standard", **kwargs))


def single():
    req = _request()
    req.novelty_point.technical_features = ["比较特征"]
    return req


def judgment(eid="E-1", *, work="work-1", feature="F1"):
    return {"work_id": work, "feature_id": feature, "relation": "supported", "basis_type": "direct_statement",
            "source_context": "author_method", "reason": "原文支持", "evidence_refs": [eid]}


def card(*items):
    return {"support_status": "partially_usable", "material_assessment": "已核对所引材料",
            "material_evidence_ids": [], "feature_judgments": list(items), "supplement_request": None}


def point(*adopt, discard=(), insufficient=False):
    narrative = ({"status": "insufficient_evidence", "supplement_request": {"reason": "关键条件未明"}}
                 if insufficient else {"status": "reviewed", "verdict": "partially_novel",
                                       "verdict_reason": "保留已证实的局部判断", "confidence": 0.45})
    return {"adopt": list(adopt), "discard": [{"card_id": cid, "reason": "归属未核实"} for cid in discard],
            "narrative": narrative}


@pytest.mark.parametrize("repaired", [True, False])
def test_insufficient_summary_must_resubmit_null_confidence(repaired):
    invalid = point("C-1", insufficient=True)
    invalid["narrative"]["confidence"] = 0.62
    client = Client(card(judgment()), invalid, point("C-1", insufficient=True) if repaired else invalid)
    result = asyncio.run(reviewer(client).review(single()))
    assert len(client.calls) == 3
    messages, _ = client.calls[-1]
    assert "narrative.confidence" in messages[0].content
    assert [m.role for m in messages] == ["system", "user", "assistant", "user"]
    repair = json.loads(messages[-1].content)
    assert (repair["origin"], repair["source"]) == ("runtime", "completion_verifier")
    assert repair["user_amendment"] is repair["grants_authority"] is False
    error = repair["error"]
    assert error["field"] == "narrative.confidence" and error["allowed"] == {"required_value": "JSON_null"}
    assert result.verdict is None and result.confidence is None
    if repaired:
        assert result.incomplete_reason == "semantic_evidence"
        assert result.feature_comparisons[0].evidence_refs == ["E-1"]
    else:
        assert result.incomplete_reason == "technical_error" and not result.feature_comparisons


def test_direct_point_runs_isolated_card_then_adoption_without_menus():
    req = single()
    client = Client(card(judgment()), point("C-1"))
    result = asyncio.run(reviewer(client, fail_closed=False).review(req))
    assert result.status.value == "reviewed"
    assert result.summary_harness_state["adopted_card_ids"] == ["C-1"]
    assert result.feature_comparisons[0].evidence_refs == ["E-1"]
    assert len(client.calls) == 2
    first, second = client.calls
    assert [t.name for t in first[1].tools] == ["load_skill"]
    assert {t.name for t in second[1].tools} == {"load_skill", "reviewer_recheck"}
    assert "source text" in first[0][1].content and "source text" not in second[0][1].content
    assert all("option_id" not in str(messages) for messages, _ in client.calls)


@pytest.mark.parametrize("bad", [
    card(), card(judgment(), judgment()), card(judgment("foreign")), card(judgment(work="other")),
    card({**judgment(), "evidence_refs": ["E-1", "E-1"]}),
    card({**judgment(), "source_context": "invented"}), card({**judgment(), "basis_type": "insufficient"}),
    {**card(judgment()), "verdict": "not_novel"},
])
def test_card_completion_repair_is_bounded_and_preserves_scope(bad):
    client = Client(bad, card(judgment()))
    result = asyncio.run(reviewer(client).review_card(single()))
    assert result.status.value == "reviewed" and len(client.calls) == 2
    assert "completion_verifier" in str(client.calls[-1][0])
    client = Client(bad, bad, card(judgment()))
    result = asyncio.run(reviewer(client).review_card(single()))
    assert result.incomplete_reason == "technical_error" and len(client.calls) == 2


def test_multi_call_denial_and_arbitrary_read_share_one_card_ledger():
    source = RecordingReader()
    args = {"artifact_id": "artifact-1", "char_start": 17, "max_chars": 40}
    def finish(messages):
        rejected, accepted = (json.loads(m.content) for m in messages[-2:])
        assert rejected["status"] == "denied" and rejected["cost"]["dispatches"] == 0
        assert accepted["status"] == "ok" and accepted["cost"]["read_chars"] == 11
        assert "source text" in str(accepted)
        return card(judgment(accepted["refs"][0]))
    client = Client([("reader", {**args, "artifact_id": "foreign"}), ("reader", args)], finish)
    result = asyncio.run(reviewer(client, ReviewerReaderTool(source), fail_closed=False,
                                  max_tool_calls=1, max_total_read_chars=40).review_card(single()))
    assert len(source.requests) == 1 and source.requests[0].char_start == 17
    assert result.harness_state["read_chars"] == 11
    assert result.reader_observations[0].char_start == 17
    assert result.feature_comparisons[0].evidence_refs == [result.review_evidence[0].evidence_id]


def test_card_exhaustion_keeps_receipts_and_skips_point_model():
    source = ReviewerReaderTool(RecordingReader())
    client = Client([("reader", {"artifact_id": "artifact-1"})])
    agent = reviewer(client, source, max_steps=1)
    req = single()
    result = asyncio.run(agent.review_card(req))
    assert result.incomplete_reason == "budget_exhausted" and result.reader_observations
    rows = [{"index": 0, "card_id": "C-1", "novelty_point_id": "NP-1", "status": "completed",
             "review": result.model_dump(mode="json")}]
    summary = asyncio.run(agent.summarize_reviews(req, rows))
    assert summary.incomplete_reason == "budget_exhausted" and len(client.calls) == 1


def test_summary_recheck_whitelist_repair_and_discard():
    req, rows, _ = sample()
    args = {"card_id": "C-1", "work_id": "work-1", "feature_id": "F1",
            "evidence_ids": ["rev_ev_0"], "question": "核对归属"}
    client = Client([("reviewer_recheck", {**args, "evidence_ids": ["rev_ev_2"]}),
                     ("reviewer_recheck", args)], point(), point(discard=["C-1"], insufficient=True))
    result = asyncio.run(reviewer(client, summary_max_rechecks=1, fail_closed=False).summarize_reviews(req, rows))
    assert result.incomplete_reason == "semantic_evidence" and len(client.calls) == 3
    visible = str(client.calls[1][0])
    assert "SOURCE_0_" in visible and not any(f"SOURCE_{i}_" in visible for i in range(1, 7))
    assert not result.feature_comparisons and not result.highly_relevant_works
    assert len(result.review_evidence) == 7
    assert result.summary_harness_state["discard"] == [{"card_id": "C-1", "reason": "归属未核实"}]
    from novelty_agent_framework.core.report_adoption import report_evidence_cards
    assert not report_evidence_cards(req.cards, [result])


@pytest.mark.parametrize("bad", [
    point("foreign"), point("C-1", discard=["C-1"]), point("C-1", "C-1"),
    point(discard=["C-1"]), {**point("C-1"), "feature_comparisons": []},
])
def test_point_completion_rejects_cross_scope_overlap_and_rewriting(bad):
    req, rows, _ = sample()
    client = Client(bad, bad)
    result = asyncio.run(reviewer(client).summarize_reviews(req, rows))
    assert result.incomplete_reason == "technical_error" and result.verdict is None
    assert len(client.calls) == 2


@pytest.mark.parametrize("mutation", ["missing", "duplicate", "basis", "unfinished", "other_point", "unlinked"])
def test_incomplete_or_inconsistent_persisted_handoffs_never_reach_the_model(mutation):
    req, rows, _ = sample()
    review = rows[0]["review"]
    comparisons = review["feature_comparisons"]
    if mutation == "missing":
        comparisons.pop()
    elif mutation == "duplicate":
        comparisons.append(comparisons[0])
    elif mutation == "basis":
        comparisons[0]["basis_type"] = "insufficient"
    elif mutation == "unfinished":
        review["harness_state"]["stage"] = "incomplete"
    elif mutation == "unlinked":
        review["highly_relevant_works"][0]["evidence_ids"].pop()
    else:
        rows[0]["novelty_point_id"] = "another-point"
    client = Client(point("C-1"))
    result = asyncio.run(reviewer(client).summarize_reviews(req, rows))
    assert result.incomplete_reason == "technical_error" and not client.calls


def test_conflicting_adopted_cards_require_insufficiency_or_explicit_discard():
    from test_reviewer_summary_policy import two_cards
    req, rows, _ = two_cards(conflict=True)
    for correction in (point("C-1", "C-2", insufficient=True), point("C-1", discard=["C-2"])):
        client = Client(point("C-1", "C-2"), correction)
        result = asyncio.run(reviewer(client, fail_closed=False).summarize_reviews(req, rows))
        state = result.summary_harness_state
        assert len(client.calls) == 2 and state["adopted_card_ids"] == correction["adopt"]
        assert bool(state["conflicts"]) == (result.status.value == "insufficient_evidence")
        assert len(state["comparison_origins"]) == len(result.feature_comparisons)
        if not state["conflicts"]:
            from novelty_agent_framework.core.report_adoption import report_evidence_cards, report_review_context
            assert report_evidence_cards(req.cards, [result]) == [req.cards[0]]
            assert all(e["origin_card_id"] == "C-1" for e in report_review_context(result)["review_evidence"])
            assert len(result.review_evidence) == 14


@pytest.mark.parametrize("mutation", ["related_work", "unknown", "unusable", "needs_verification", "no_support", None])
def test_full_prior_disclosure_requires_author_attribution_and_usable_coverage(mutation):
    req, rows, _ = sample()
    review = rows[0]["review"]
    if mutation in {"related_work", "unknown"}:
        review["feature_comparisons"][0]["source_context"] = mutation
    if mutation in {"unusable", "needs_verification"}:
        review["support_status"] = mutation
    if mutation == "no_support":
        for item in review["feature_comparisons"]:
            item.update(relation="unknown", basis_type="insufficient", evidence_refs=[])
    hard = point("C-1")
    hard["narrative"]["verdict"] = "not_novel"
    client = Client(hard, point("C-1", insufficient=True))
    result = asyncio.run(reviewer(client, fail_closed=False).summarize_reviews(req, rows))
    # Even a usable, fully attributed comparison cannot date the target paper.
    assert len(client.calls) == 2 and result.incomplete_reason == "semantic_evidence"
    assert result.verdict is None


@pytest.mark.parametrize("mode", ["off", "append", "replace"])
def test_independent_status_views_do_not_change_bindings_or_grant_tools(mode):
    client = Client(card(), card(judgment()), point("C-1"))
    opts = {"status_mode": mode, "allow_status_replace": mode == "replace"}
    result = asyncio.run(reviewer(client, standard=opts, fail_closed=False).review(single()))
    assert result.feature_comparisons[0].evidence_refs == ["E-1"]
    assert len(client.calls) == 3
    for messages, options in client.calls:
        assert ("agent_status" in messages[-1].content) == (mode != "off")
        assert not any("todo" in tool.name for tool in options.tools)
    corrected = client.calls[1][0]
    assert [m.role for m in corrected] == ["system", "user", "assistant", "user"]
    assert ("<agent_status " in corrected[1].content) == (mode == "append")
    feedback = json.loads(corrected[-1].content)
    assert (feedback["origin"], feedback["source"]) == ("runtime", "completion_verifier")
    assert feedback["user_amendment"] is feedback["grants_authority"] is False
    if mode != "off":
        assert "completed_card_ids" in client.calls[2][0][1].content
        assert feedback["agent_status"]["remaining"]["model_turns"] == 7


def test_reviewer_rejects_unavailable_standard_features():
    with pytest.raises(ValueError, match="legacy"):
        EvidenceReviewerConfig(standard={})
    with pytest.raises(ValueError, match="TODO"):
        reviewer(Client(), standard={"todos_enabled": True})
    with pytest.raises(ValueError, match="replace"):
        reviewer(Client(), standard={"status_mode": "replace"})


def test_reader_continuation_pins_verified_material_even_for_an_initially_unhashed_source():
    class Changed(RecordingReader):
        async def ainvoke(self, request):
            result = await super().ainvoke(request)
            if not request.char_start:
                return result.model_copy(update={"has_more": True})
            return result.model_copy(update={"sha256": "a" * 64, "read_id": "changed",
                                             "text": "BAD_VERSION"})

    def continue_read(messages):
        row, = json.loads(messages[-1].content)["data"]["reads"]
        assert row["next"] == {"namespace": "research_reference", "artifact_id": "artifact-1",
                               "char_start": 11, "max_chars": 20}
        return [("reader", row["next"])]

    def finish(messages):
        error = json.loads(messages[-1].content)
        assert error["status"] == "error" and error["cost"]["read_chars"] == 20
        assert "BAD_VERSION" not in str(messages)
        return card(judgment(json.loads(messages[-3].content)["refs"][0]))

    client = Client([("reader", {"artifact_id": "artifact-1", "max_chars": 20})], continue_read, finish)
    result = asyncio.run(reviewer(client, ReviewerReaderTool(Changed()), fail_closed=False).review_card(single()))
    assert [a.read_id for a in result.reader_observations] == ["read-1"]
    assert result.harness_state["read_chars"] == 31
    assert len(result.review_evidence) == len(result.execution_issues) == 1


def test_authorized_partial_batch_preserves_exact_read_and_material_failure(tmp_path):
    from test_reviewer_evidence_repair import BODY_ID
    from test_reviewer_failure_classification import local_tool
    from novelty_agent_framework.core.review_validation import feature_catalog
    req, reader, path = local_tool(tmp_path)
    path.unlink()
    reads = [{"artifact_id": req.evidence[0].artifact_id, "max_chars": 30},
             {"artifact_id": BODY_ID, "max_chars": 30}]
    unknown = card(*({**judgment(work=req.evidence[0].work_id, feature=f["feature_id"]),
                      "relation": "unknown", "basis_type": "insufficient", "evidence_refs": []}
                     for f in feature_catalog(req.novelty_point)))
    client = Client([("reader", {"reads": reads})], unknown)
    result = asyncio.run(reviewer(client, reader, fail_closed=False).review_card(req))
    view = json.loads(client.calls[-1][0][-1].content)
    assert view["status"] == "partial" and view["cost"]["read_chars"] == 30
    assert result.incomplete_reason == "material_unavailable"
    assert result.execution_issues[0].code == "reader.file.missing"
    assert len(result.reader_observations) == len(result.review_evidence) == 1


def test_point_recheck_denied_by_budget_is_not_semantic_absence():
    req, rows, _ = sample()
    args = {"card_id": "C-1", "work_id": "work-1", "feature_id": "F1",
            "evidence_ids": ["rev_ev_0"], "question": "核对原文"}
    client = Client([("reviewer_recheck", args)], point("C-1", insufficient=True))
    result = asyncio.run(reviewer(client, summary_max_recheck_chars=7999).summarize_reviews(req, rows))
    assert result.incomplete_reason == "budget_exhausted"
    assert result.summary_harness_state["read_chars"] == 0
    assert "SOURCE_0_" not in str(client.calls[-1][0])
    assert result.execution_issues


def test_failed_synthesis_keeps_the_validated_card_ledger_without_adoption():
    req, rows, _ = sample()
    result = asyncio.run(reviewer(Client(point(), point())).summarize_reviews(req, rows))
    assert len(result.review_evidence) == 7
    assert not result.feature_comparisons and not result.highly_relevant_works
    assert result.summary_harness_state["stage"] == "incomplete"


@pytest.mark.parametrize("role", ["reviewer_card", "reviewer_summary"])
def test_changed_role_template_stops_before_dispatch(tmp_path, role):
    import shutil
    from backend.env import PromptLibrary
    from novelty_agent_framework.core.standard_prompts import ROOT
    for folder in ("prompts/standard", "skills/standard"):
        shutil.copytree(ROOT / folder, tmp_path / folder)
    client = Client()
    agent = NoveltyEvidenceReviewer(client, prompts=PromptLibrary(tmp_path / "prompts"),
                                    config=EvidenceReviewerConfig(execution_mode="standard"))
    path = tmp_path / "prompts/standard" / (role + ".md")
    path.write_text(path.read_text(encoding="utf-8").replace("system: |", "system: |\n  改变角色指令"),
                    encoding="utf-8")
    if role == "reviewer_card":
        result = asyncio.run(agent.review_card(single()))
    else:
        req, rows, _ = sample()
        result = asyncio.run(agent.summarize_reviews(req, rows))
    assert result.incomplete_reason == "technical_error" and not client.calls


def test_concurrent_point_summaries_bind_independent_invocations(tmp_path, monkeypatch):
    from novelty_agent_framework.core import RuntimeArtifactManager, RuntimeDebugConfig
    req, rows, _ = sample()
    runtime = RuntimeArtifactManager(req.subject_paper_id,
        config=RuntimeDebugConfig(enabled=False, output_root=tmp_path, trajectory="metadata"))
    scopes = []
    terminal = []
    record = runtime.record_reviewer_event

    def trace(event):
        if event["phase"] == "summary_result":
            terminal.append(runtime.bound_invocation_id)
        record(event)

    monkeypatch.setattr(runtime, "record_reviewer_event", trace)

    def finish(messages):
        scopes.append(runtime.bound_invocation_id)
        return point("C-1")

    async def run():
        agent = reviewer(Client(finish, finish), fail_closed=False)
        return await asyncio.gather(*(agent.summarize_reviews(req, rows) for _ in range(2)))

    with runtime:
        results = asyncio.run(run())
        assert runtime.bound_invocation_id is None
    assert all(r.status.value == "reviewed" for r in results)
    assert len(set(scopes)) == 2 and all(scopes)
    assert set(scopes) == set(terminal) == {r.summary_harness_state["invocation_id"] for r in results}


def test_early_model_timeout_and_global_limit_keep_their_distinct_causes():
    from backend.env import ModelCallBudgetExceeded
    for error, cause, code in [
        (TimeoutError(), "technical_error", "model.timeout"),
        (ModelCallBudgetExceeded(), "budget_exhausted", "model.budget.calls_exhausted"),
    ]:
        result = asyncio.run(reviewer(Client(error)).review_card(single()))
        assert result.incomplete_reason == cause and result.execution_issues[0].code == code
