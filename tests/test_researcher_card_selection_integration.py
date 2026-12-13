"""Exercise the Researcher/Reviewer boundary through the current typed workflow factory."""

import asyncio
import json
from types import SimpleNamespace

import httpx
import pytest

from backend.env import ModelCallBudgetExceeded, ModelResponse, ModelToolCall
from novelty_agent_framework.config import factory
from novelty_agent_framework.config.loader import load_application_config
from novelty_agent_framework.core import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.core.harness_state import HarnessRunState, StateRef, StateScope, current_harness_run
from novelty_agent_framework.core.harness_status import STATUS_PREFIX, record_handoff
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import (
    NoveltyPoint,
    NoveltyPointReviewRequest,
    ResearchTask,
    SearchConcept,
    SearchPlan,
    SearchStrategy,
    TaskResearchRequest,
)
from novelty_agent_framework.schemas.failures import FailureCode as C
from novelty_agent_framework.tools.database_search import RetrievalSource, RetrievalSourceRegistry
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.database_search.providers.arxiv_materials import ArxivMaterialProvider
from novelty_agent_framework.tools.database_search.providers.arxiv_web import (
    ArxivWebSession,
    reset_shared_arxiv_web_gate,
)


MISLEADING_PLAN_TEXT = "Fabricated candidate contribution from the plan."


PAPERS = (
    ("2402.03300", "First Graph Work", "The graph method retains a node frequency sketch."),
    ("2402.03301", "Second Graph Work", "The baseline updates degree counts for another dataset."),
    ("2402.03302", "Third Graph Work", "Partition quality is reported for weighted edges."),
)


class OfflineSearch:
    source_id = "arxiv"

    def __init__(self):
        self.queries = []
        self.paper_indices = None

    def search(self, query, *, limit):
        indices = (self.paper_indices[len(self.queries)] if self.paper_indices is not None
                   else range(len(PAPERS)))
        self.queries.append(query)
        return [
            SearchHit(document_id=ident, external_id=ident + "v1", source_id="arxiv",
                      title=title, abstract=abstract, year=2024, authors=("Fixture Author",))
            for ident, title, abstract in [PAPERS[i] for i in indices][:limit]
        ]


class ScriptedResearcher:
    def __init__(self, *, text_choices=True, outcome=None, fail_at=None):
        self.text_choices = text_choices
        self.outcome = outcome
        self.fail_at = fail_at
        self.exploration_calls = []
        self.card_calls = []
        self.card_messages = []
        self.card_request_contexts = {}

    async def acomplete(self, messages, *, options):
        schema = (options.response_format or {}).get("json_schema", {})
        if schema.get("name") == "research_card_selection":
            assert options.tools == () and options.tool_choice == "none"
            payload, _ = json.JSONDecoder().raw_decode(messages[1].content)
            title = payload["candidate"]["title"]
            expected = next(text for _, work, text in PAPERS if title == work)
            texts = set(span["text"] for span in payload["quotation_options"].values())
            assert texts == {expected}
            self.card_calls.append(title)
            self.card_messages.append(messages)
            self.card_request_contexts[title] = payload["route_context"]
            if self.outcome:
                response = self.outcome(title)
                if response is not None:
                    return response
            option_id = next(iter(payload["quotation_options"]))
            return draft({
                "card": {
                    "main_contribution": "The source describes a single technical feature.",
                    "overlaps": [],
                    "differences": [],
                    "quote_selections": [{
                        "option_id": option_id, "interpretation": "A limited feature comparison.", "confidence": 0.9,
                    }],
                    "possible_baseline": True, "relevance": 0.9, "confidence": 0.9,
                },
                "no_evidence_reason": None,
            })

        self.exploration_calls.append((messages, options))
        if len(self.exploration_calls) == self.fail_at:
            raise RuntimeError("fixture exploration transport stopped")
        if self.text_choices:
            assert options.tools == () and options.tool_choice == "none"
            menu_text = messages[-1].content.split("valid):\n", 1)[1]
            menu, _ = json.JSONDecoder().raw_decode(menu_text)
        else:
            assert len(options.tools) == 1, "unexpected mixed-work final model call"
            assert options.tools[0].name == "choose_research_action"
            menu = json.loads(options.tools[0].description.split("Options: ", 1)[1])
        assert menu, "unexpected mixed-work final model call"
        # Discover, read all offered abstracts, and let the existing automatic
        # card-full-text stage fetch originals only for works with built cards.
        preferred = next((k for k, label in menu.items() if "Keep as EvidenceCard candidate" in label), None)
        option_id = preferred or next(iter(menu))
        if self.text_choices:
            return draft({"option_id": option_id})
        return ModelResponse(content=None, tool_calls=(ModelToolCall(
            f"exploration-{len(self.exploration_calls)}", "choose_research_action", {"option_id": option_id},
        ),))


def draft(payload):
    return ModelResponse(content=json.dumps(payload))


def request():
    levels = ("direct_precedent", "similar_mechanism", "similar_effect")
    concepts = [
        SearchConcept(concept_id=f"C{i}", name=term, terms=[term])
        for i, term in enumerate(("graph", "partition", "frequency"), 1)
    ]
    return TaskResearchRequest(
        subject_paper_id="fixture-paper", run_id="fixture-research",
        novelty_point=NoveltyPoint(point_id="P", claim="Compare a graph mechanism."),
        research_task=ResearchTask(task_id="T", novelty_point_id="P", task_type="search", language="en"),
        search_plan=SearchPlan(task_id="T", novelty_point_id="P", concepts=concepts,
            strategies=[
                SearchStrategy(
                    strategy_id=f"S{i}", level=level, expression=concept.concept_id,
                    description=MISLEADING_PLAN_TEXT if i == 1 else f"Purpose for {level}.",
                    verify_on_read=f"Inspect {concept.name}." if i != 3 else None,
                )
                for i, (level, concept) in enumerate(zip(levels, concepts, strict=True), 1)
            ]),
    )


@pytest.fixture
def workflow_fixture(tmp_path, monkeypatch):
    reset_shared_arxiv_web_gate()
    search = OfflineSearch()
    full_text_urls = []

    def serve(req):
        full_text_urls.append(req.url.path)
        assert req.url.host == "arxiv.org" and req.url.path.startswith("/html/")
        body = '<article class="ltx_document"><p>Original methods section.</p></article>'
        return httpx.Response(200, text=body, headers={"content-type": "text/html; charset=utf-8"})

    with httpx.Client(transport=httpx.MockTransport(serve)) as transport:
        session = ArxivWebSession(client=transport, min_interval=0, max_retries=0)
        source_registry = RetrievalSourceRegistry()
        source_registry.register("arxiv", lambda unused: RetrievalSource(
            source_id="arxiv", query_adapter=ArxivQueryAdapter(), search_tool=search,
            material_provider_factory=lambda materials: ArxivMaterialProvider(materials, session=session),
        ))

        def make(model, *, budget=None, guided=True, max_cards=3):
            monkeypatch.setattr(factory, "build_model_registry",
                                lambda config: SimpleNamespace(client_for=lambda alias: model))
            harness = {} if budget is None else {"max_turns": budget}
            if not model.text_choices:
                harness["text_choices"] = False
            if not guided:
                harness["guided_reading"] = False
            config = load_application_config(environ={}, overrides={"researcher": {"harness": harness, "max_cards_per_task": max_cards}})
            assert config.researcher.harness.guided_reading == guided
            assert config.researcher.tools.database_search.full_text_limit_per_task == 2
            return factory.build_workflow(config, output_root=tmp_path, source_registry=source_registry)

        yield make, search, full_text_urls
    reset_shared_arxiv_web_gate()


@pytest.mark.parametrize("text_choices", [True, False], ids=["formal-text-menu", "native-menu"])
def test_formal_entry_hands_off_to_one_card_selector_per_read_work(workflow_fixture, text_choices):
    make, search, full_text_urls = workflow_fixture

    def scripted(title):
        if title != PAPERS[0][1]:
            return draft({"card": None, "no_evidence_reason": "The read text is insufficient for comparison."})

    client = ScriptedResearcher(text_choices=text_choices, outcome=scripted)
    workflow = make(client)
    req = request()
    result = asyncio.run(workflow.services.task_researcher.ainvoke(req))

    assert result.status.value == "completed"
    # The text policy reads the last abstract automatically. Native tools retain
    # the original assistant/tool exchange. Every Work still needs a keep/skip decision.
    expected_reads = len(PAPERS) - int(text_choices)
    assert len(client.exploration_calls) == 1 + expected_reads + len(PAPERS)
    if text_choices:
        menus = [json.loads(messages[-1].content.splitlines()[1])
                 for messages, _ in client.exploration_calls]
        assert all(len(menu) > 1 for menu in menus)
        assert sum(any("Skip this paper" in label for label in menu.values())
                   for menu in menus) == len(PAPERS)
    assert len(result.search_executions) == len(search.queries) == 3
    assert {row.parameters["strategy_id"] for row in result.search_executions} == {"S1", "S2", "S3"}
    assert len({row.work_id for row in result.read_results}) == len(PAPERS)
    assert client.card_calls == [title for _, title, _ in PAPERS]
    exploration_messages, _ = client.exploration_calls[0]
    guided_plan_text = exploration_messages[1].content.split(
        "Context only. The Harness owns execution.\n", 1,
    )[1]
    guided_plan, _ = json.JSONDecoder().raw_decode(guided_plan_text)
    expected_routes = [
        strategy.model_dump(include={"level", "expression", "description", "verify_on_read"})
        for strategy in req.search_plan.strategies
    ]
    assert guided_plan["strategies"] == expected_routes
    assert len(guided_plan["concepts"]) == 3
    assert all(name not in exploration_messages[0].content for name in ("strict", "medium", "broad"))
    assert all(context == {"scope": "work_bound", "routes": expected_routes}
               for context in client.card_request_contexts.values())
    assert all(row["route_context"] == {"scope": "work_bound", "routes": expected_routes}
               for row in result.card_generation_audit)
    assert [row["status"] for row in result.card_generation_audit] == ["completed", "no_evidence", "no_evidence"]
    assert result.card_generation_audit[1]["reason"] == "The read text is insufficient for comparison."
    assert [row.status for row in result.candidate_audit] == ["card_produced", "read_without_card", "read_without_card"]
    assert len(result.evidence_cards) == len(result.evidence) == 1
    item = result.evidence[0]
    read = result.read_results[0]
    assert item.quote == read.text == PAPERS[0][2]
    assert (item.locator.char_start, item.locator.char_end) == (read.char_start, read.char_end)
    assert item.provenance["quotation_option_id"] in result.card_generation_audit[0]["selected_options"]
    assert full_text_urls == ["/html/2402.03300v1"]
    assert any(artifact.role.value == "full_text" for bundle in result.research_bundles for artifact in bundle.artifacts)

    review_scope = NoveltyPointReviewRequest(
        subject_paper_id=req.subject_paper_id, novelty_point=req.novelty_point,
        tasks=[req.research_task], cards=result.evidence_cards, evidence=result.evidence,
    )
    reader = workflow.services.reviewer.tools.get("reader")
    catalog = reader.material_catalog(review_scope)
    assert {row["work_id"] for row in catalog} == {item.work_id}
    body = next(row for row in catalog if row["content_hash"] is None)
    observed = asyncio.run(reader.ainvoke(reader.args_schema.model_validate({
        "artifact_id": body["artifact_id"], "char_start": 3, "max_chars": 9,
    }), scope=review_scope))
    bounded = observed.payload["read_result"]
    assert observed.succeeded and bounded["work_id"] == item.work_id
    assert (bounded["char_start"], bounded["char_end"]) == (3, 12)
    with pytest.raises(PermissionError, match="outside reviewer scope"):
        asyncio.run(reader.ainvoke(reader.args_schema.model_validate({
            "artifact_id": result.read_results[1].artifact_id,
        }), scope=review_scope))


def test_card_routes_are_bound_to_each_works_actual_result_refs(workflow_fixture, monkeypatch):
    make, search, _ = workflow_fixture
    search.paper_indices = ((0, 1, 2), (0, 2), (1,))
    client = ScriptedResearcher()
    researcher = make(client).services.task_researcher
    arxiv = researcher.tools.get("database_search").tools_by_source["arxiv"]
    retrieve = arxiv.ainvoke

    async def retrieve_without_third_work_route_refs(scope):
        bundle = await retrieve(scope)
        unbound = {row.source_record_id for row in bundle.source_records if row.title == PAPERS[2][1]}
        return bundle.model_copy(update={"search_executions": [
            row.model_copy(update={"results": [ref for ref in row.results if ref.source_record_id not in unbound]})
            for row in bundle.search_executions
        ]})

    monkeypatch.setattr(arxiv, "ainvoke", retrieve_without_third_work_route_refs)
    result = asyncio.run(researcher.ainvoke(request()))

    assert result.status.value == "completed"
    assert {
        title: (context["scope"], [route["level"] for route in context["routes"]])
        for title, context in client.card_request_contexts.items()
    } == {
        PAPERS[0][1]: ("work_bound", ["direct_precedent", "similar_mechanism"]),
        PAPERS[1][1]: ("work_bound", ["direct_precedent", "similar_effect"]),
        PAPERS[2][1]: ("task_reference", ["direct_precedent", "similar_mechanism", "similar_effect"]),
    }
    assert len(search.queries) == 3


def test_card_status_limits_evidence_to_current_work_and_keeps_task_handoff(workflow_fixture):
    make, _, _ = workflow_fixture
    rejected_first_draft = False

    def reject_once(title):
        nonlocal rejected_first_draft
        if title == PAPERS[0][1] and not rejected_first_draft:
            rejected_first_draft = True
            return draft({"unexpected": "invalid card draft"})

    client = ScriptedResearcher(outcome=reject_once)
    researcher = make(client).services.task_researcher
    req = request()
    run = HarnessRunState(req.run_id)
    token = current_harness_run.set(run)
    try:
        record_handoff(req.research_task, "planner")
        record_handoff(req.research_task, "researcher", req.search_plan)
        result = asyncio.run(researcher.ainvoke(req))
    finally:
        current_harness_run.reset(token)

    def status(messages):
        tail = messages[-1]
        assert tail.role == "user"
        assert sum(message.content.count(STATUS_PREFIX) for message in messages if message.content) == 1
        status_text = tail.content.rsplit(STATUS_PREFIX, 1)[1]
        return json.JSONDecoder().raw_decode(status_text)[0]

    assert result.status.value == "completed"
    assert len(result.read_results) == len(result.evidence_cards) == 3
    explored = status(client.exploration_calls[-1][0])
    assert len(explored["evidence"]["candidates"]) == 3
    assert "search" in explored and "work_scope" not in explored
    assert client.card_calls == [PAPERS[0][1], PAPERS[0][1], PAPERS[1][1], PAPERS[2][1]]
    by_title = dict(zip((paper[1] for paper in PAPERS), result.read_results, strict=True))
    for title, messages in zip(client.card_calls, client.card_messages, strict=True):
        snapshot = status(messages)
        read = by_title[title]
        assert snapshot["phase"] == "evidence"
        assert snapshot["scope"] == explored["scope"]
        assert snapshot["work_scope"] == {"namespace": read.namespace.value, "work_id": read.work_id}
        assert "search" not in snapshot
        assert [item["work_id"] for item in snapshot["evidence"]["candidates"]] == [read.work_id]
        assert [item["read_id"] for item in snapshot["evidence"]["reads"]] == [read.read_id]
        assert snapshot["evidence"]["cards"] is None
        handoff = snapshot["progress"]["handoff"]
        assert handoff == explored["progress"]["handoff"]
        scope = StateScope.model_validate(snapshot["scope"])
        assert run.resolve(StateRef.model_validate(handoff["task_ref"]), scope=scope) == req.research_task
        assert run.resolve(StateRef.model_validate(handoff["plan_ref"]), scope=scope) == req.search_plan


def test_legacy_prompt_preserves_expression_only_projection(workflow_fixture):
    make, _, _ = workflow_fixture
    researcher = make(ScriptedResearcher(text_choices=False), guided=False).services.task_researcher
    req = request()
    req = req.model_copy(update={"search_plan": req.search_plan.model_copy(update={
        "strategies": [
            strategy.model_copy(update={"level": level})
            for strategy, level in zip(req.search_plan.strategies, ("strict", "medium", "broad"), strict=True)
        ],
    })})
    _, user = researcher._render_prompt(req)
    assert '"strategies": [{"expression": "C1"}, {"expression": "C2"}, {"expression": "C3"}]' in user
    assert MISLEADING_PLAN_TEXT not in user
    assert "verify_on_read" not in user


@pytest.mark.parametrize("interruption", ["exploration-budget", "exploration-error", "model-budget"])
def test_formal_entry_preserves_successful_work_and_marks_interruptions(workflow_fixture, interruption):
    make, _, full_text_urls = workflow_fixture

    def budget_check(title):
        if title == PAPERS[1][1]:
            raise ModelCallBudgetExceeded("fixture shared model budget exhausted")

    client = ScriptedResearcher(
        outcome=budget_check if interruption == "model-budget" else None,
        fail_at=3 if interruption == "exploration-error" else None,
    )
    workflow = make(client, budget=2 if interruption == "exploration-budget" else None)
    result = asyncio.run(workflow.services.task_researcher.ainvoke(request()))
    assert result.status.value == "partial"
    assert [item.quote for item in result.evidence] == [PAPERS[0][2]]
    assert full_text_urls == ["/html/2402.03300v1"]
    assert result.execution_failures

    if interruption == "model-budget":
        assert client.card_calls == [PAPERS[0][1], PAPERS[1][1]]
        assert [row["status"] for row in result.card_generation_audit] == ["completed", "not_run", "not_run"]
        assert {item.code for item in result.execution_failures} == {C.MODEL_CALL_BUDGET}
    else:
        assert len(result.read_results) == 1
        assert client.card_calls == [PAPERS[0][1]]


def test_researcher_propagates_cancellation_before_card_full_text_handoff(workflow_fixture, tmp_path):
    make, _, full_text_urls = workflow_fixture

    def cancel_second(title):
        if title == PAPERS[1][1]:
            raise asyncio.CancelledError()

    client = ScriptedResearcher(outcome=cancel_second)
    workflow = make(client)
    req = request()
    runtime = RuntimeArtifactManager(
        req.subject_paper_id, run_id=req.run_id,
        config=RuntimeDebugConfig(output_root=tmp_path, archive_root=tmp_path / "archive"),
    )
    runtime.activate()
    try:
        with pytest.raises(asyncio.CancelledError):
            asyncio.run(workflow.services.task_researcher.ainvoke(req))
    finally:
        runtime.deactivate()

    assert client.card_calls == [PAPERS[0][1], PAPERS[1][1]]
    assert full_text_urls == []
    finished, interrupted = sorted((runtime.run_dir / "stages").glob("*_research_card"))
    assert json.loads((finished / "meta.json").read_text())["status"] == "SUCCESS"
    assert json.loads((finished / "output.json").read_text())["card_ids"]
    assert json.loads((interrupted / "meta.json").read_text())["status"] == "FAILED"
    assert not (interrupted / "output.json").exists()


def test_skip_and_quota_audit_preserve_reader_text_and_avoid_model_calls(workflow_fixture):
    make, _, urls = workflow_fixture

    class SkipFirst(ScriptedResearcher):
        async def acomplete(self, messages, *, options):
            if messages[-1].content.startswith("Current Harness choices") and PAPERS[0][2] in messages[-1].content:
                menu = json.loads(messages[-1].content.splitlines()[1])
                skip = next((key for key, label in menu.items() if "Skip this paper" in label), None)
                if skip:
                    self.exploration_calls.append((messages, options))
                    return draft({"option_id": skip})
            return await super().acomplete(messages, options=options)

    client = SkipFirst()
    result = asyncio.run(make(client, max_cards=1).services.task_researcher.ainvoke(request()))
    assert len(client.card_calls) == len(result.evidence_cards) == len(urls) == 1
    assert PAPERS[0][1] not in client.card_calls
    assert {read.text for read in result.read_results} == {text for _, _, text in PAPERS}
    assert {row.reason_code for row in result.candidate_audit} == {
        None, "skipped_in_exploration", "capped_by_task_card_limit"}
    for (earlier, _), (later, _) in zip(client.exploration_calls, client.exploration_calls[1:]):
        assert earlier[:-1] == later[:len(earlier) - 1]
    projected_receipts = [message.content for message in client.exploration_calls[-1][0][:-1]
                          if "read_receipts" in (message.content or "")]
    assert len(projected_receipts) == 3
    assert all(text not in receipt for _, _, text in PAPERS for receipt in projected_receipts)
    assert len({row["reason_code"] for row in result.card_generation_audit if row.get("reason_code")}) == 2


def test_formal_fb4_planner_hands_bound_pair_and_refinement_to_researcher(workflow_fixture):
    from novelty_agent_framework.agents.independent_search_planner import FB4SearchPlannerAgent
    from test_fb4_search_policy import fb4_payload
    from test_independent_search_routes import PlannerClient

    make, search, _ = workflow_fixture
    client = ScriptedResearcher()
    workflow = make(client)
    planner = workflow.services.search_planner
    assert isinstance(planner, FB4SearchPlannerAgent)
    planner.model_client = PlannerClient(json.dumps(fb4_payload()))
    req = request()
    plan = planner.plan(req.novelty_point, req.research_task)
    result = asyncio.run(workflow.services.task_researcher.ainvoke(
        req.model_copy(update={"search_plan": plan})))

    assert result.status.value == "completed"
    assert len(search.queries) == 4
    assert "frequency filter" not in search.queries[0]
    assert "frequency filter" in search.queries[1]
    assert [row.parameters["fb4_stage"] for row in result.search_executions] == [
        "pair", "deepening", "single", "single"]
    assert len(result.evidence_cards) == 3 and len(result.evidence) == 3
    assert all(context["scope"] == "work_bound" for context in client.card_request_contexts.values())
