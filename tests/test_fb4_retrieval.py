"""Exercise the production route scheduler and audit with deterministic providers."""

import asyncio
from dataclasses import replace
import json

import httpx
import pytest

from novelty_agent_framework.core.runtime_artifacts import (
    RuntimeArtifactManager, RuntimeDebugConfig, current_runtime_artifacts,
)
from novelty_agent_framework.core.trajectory import replay
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import DatabaseSearchArguments, ResearchBundle, StructuredSourceRetrievalRequest
from novelty_agent_framework.schemas.domain import INDEPENDENT_ROUTE_LEVELS
from novelty_agent_framework.schemas.failures import FailureCode
from novelty_agent_framework.schemas.search_routes import FB4RouteDraftSet
from novelty_agent_framework.tools.database_search import RetrievalSource, StructuredSourceRetrievalTool
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.database_search.providers.common import HttpRequestPolicy, ResilientHttpClient
from novelty_agent_framework.tools.database_search.structured_retrieval import ReplayMissError
from novelty_agent_framework.tools.database_search.tool import DatabaseSearchTool
from novelty_agent_framework.workflows.research_task import _trusted_bundles
from novelty_agent_framework.workflows.standard_research import _database, _database_executions, _event
from test_standard_research import call, end, researcher, run, task_request


GROUPS = (
    (("optical sensing", "fiber sensor"), ("denoising",), ("frequency filter",)),
    (("wavelet",), ("noise",)),
    (("averaging",),),
)


def request(groups=GROUPS):
    task = task_request()
    plan = FB4RouteDraftSet.model_validate({"routes": [
        {"level": level, "purpose": level, "verify_on_read": "Check the method", "concepts": terms}
        for level, terms in zip(INDEPENDENT_ROUTE_LEVELS, groups, strict=True)
    ]}).bind(task.research_task)
    return task.model_copy(update={"search_plan": plan})


def structured(task):
    return StructuredSourceRetrievalRequest(
        subject_paper_id=task.subject_paper_id, source_id="arxiv", run_id=task.run_id,
        novelty_point=task.novelty_point, research_task=task.research_task, search_plan=task.search_plan,
    )


class Provider:
    source_id = "arxiv"

    def __init__(self, *replies, meter=False):
        self.replies = iter(replies)
        self.meter = meter
        self.calls = []

    def search(self, query, *, limit):
        if self.meter:
            current_runtime_artifacts().reserve_provider_request(provider=self.source_id, operation="synthetic")
        self.calls.append((query, limit))
        reply = next(self.replies)
        if isinstance(reply, Exception):
            raise reply
        return [SearchHit(document_id=f"2010.{12000 + i}", title=f"Article {i}") for i in reply]


def retrieval(tmp_path, provider, *, adapter=None, **limits):
    return StructuredSourceRetrievalTool(
        source=RetrievalSource(source_id="arxiv", query_adapter=adapter or ArxivQueryAdapter(),
                               search_tool=provider),
        reference_store=ReferenceStore(tmp_path), full_text_limit=0, **limits,
    )


def observe(tool, task):
    bound = _database(DatabaseSearchTool({"arxiv": tool}, tool.reference_store), task)
    observation = asyncio.run(bound.ainvoke(DatabaseSearchArguments(source_id="arxiv"), scope=task))
    return observation, bound.project_model_context(observation)


def ids(bundle):
    return [int(record.external_id.split(".")[1]) - 12000 for record in bundle.source_records]


def test_pair_then_deepen_actual_query_order_and_record_bound_routes(tmp_path):
    provider = Provider([1], [2, 1], [3], [4])
    task = request()
    observation, view = observe(retrieval(tmp_path, provider), task)
    bundle = ResearchBundle.model_validate(observation.payload["research_bundle"])
    assert ids(bundle) == [1, 3, 4, 2]
    assert [e.parameters["strategy_id"] for e in bundle.search_executions] == ["S1-fb4-pair", "S1", "S2", "S3"]
    assert [(e.query, 8) for e in bundle.search_executions] == provider.calls
    assert "frequency" not in provider.calls[0][0] and "frequency" in provider.calls[1][0]
    assert all(t in provider.calls[0][0] for t in ("optical", "fiber", "denoising", "AND", "OR"))
    assert [d.stage for d in bundle.route_decisions] == ["pair", "deepening", "full", "full"]
    pair, deep = bundle.route_decisions[:2]
    assert deep.trigger_execution_id == pair.execution_id
    assert deep.additional_selected_keys == deep.additional_keys == ["source:arxiv:2010.12002"]
    assert [row["query"] for row in view["route_outcomes"]] == [q for q, _ in provider.calls]
    routes = view["results"][0]["route_context"]["routes"]
    assert routes[0]["planned_expression"] == "C1 AND C2 AND C3"
    assert [q["expression"] for q in routes[0]["matched_queries"]] == ["C1 AND C2", "C1 AND C2 AND C3"]
    assert [q["strategy_id"] for q in view["results"][-1]["route_context"]["routes"][0]["matched_queries"]] == ["S1"]


def test_k8_rotation_deduplicates_without_breaking_query_receipts_or_marking_partial(tmp_path):
    provider = Provider(list(range(1, 10)), [1, 90], [1, 11, 12, 13, 14], [21, 22, 23, 24])
    tool = retrieval(tmp_path, provider, candidate_limit=30, per_query_limit=35, max_provider_requests=20)
    observation, view = observe(tool, request())
    bundle = ResearchBundle.model_validate(observation.payload["research_bundle"])
    assert all(limit == 8 for _, limit in provider.calls)
    assert ids(bundle) == [1, 21, 2, 11, 22, 3, 12, 23]
    assert all(e.status.value == "succeeded" for e in bundle.search_executions)
    pair, deep = bundle.search_executions[:2]
    assert len(pair.parameters["observed_hits"]) == 8
    assert deep.parameters["observed_hits"][1]["document_id"] == "2010.12090"
    assert bundle.route_decisions[1].additional_keys == ["source:arxiv:2010.12090"]
    assert bundle.route_decisions[1].additional_selected_keys == []
    assert view["route_decisions"][1]["additional_count"] == 1
    assert "2010.12090" not in json.dumps(view)
    assert view["route_outcomes"][1]["observed_hit_count"] == 2
    assert view["route_outcomes"][1]["returned_records"] == 1


def test_all_three_pairs_can_deepen_under_six_logical_requests_and_smaller_window(tmp_path):
    groups = tuple(tuple((f"group{i}term{j}",) for j in range(3)) for i in range(3))
    provider = Provider(*([i] for i in range(6)))
    bundle = retrieval(tmp_path, provider, candidate_limit=2, per_query_limit=3).invoke(structured(request(groups)))
    assert [d.stage for d in bundle.route_decisions] == ["pair", "deepening"] * 3
    assert [d.requests_used for d in bundle.route_decisions] == list(range(1, 7))
    assert [limit for _, limit in provider.calls] == [3] * 6
    assert ids(bundle) == [0, 2]


@pytest.mark.parametrize("reply,expected,asked", [
    ([], ["empty", "not_triggered", "empty", "empty"], 3),
    (httpx.ReadTimeout("synthetic"), ["provider_failed", "not_triggered", "source_blocked", "source_blocked"], 1),
    (ReplayMissError(), ["replay_miss", "not_triggered", "empty", "empty"], 3),
])
def test_no_positive_pair_never_runs_three_group_query(tmp_path, reply, expected, asked):
    provider = Provider(reply, [], [])
    observation, view = observe(retrieval(tmp_path, provider), request())
    assert len(provider.calls) == asked
    assert [d["status"] for d in view["route_decisions"]] == expected
    assert view["route_decisions"][1]["query"] is None
    assert view["route_decisions"][1]["execution_id"] is None
    assert all("frequency" not in q for q, _ in provider.calls)
    assert (view["result_marker"] == "zero_hits") is (reply == [])
    if isinstance(reply, httpx.ReadTimeout):
        assert not observation.succeeded
        bundles, _ = _trusted_bundles([_event(observation)])
        assert not bundles[0].source_records
        assert [d.status for d in bundles[0].route_decisions] == expected


@pytest.mark.parametrize("physical", [False, True])
def test_request_limits_keep_positive_pair_and_record_every_blocked_step(tmp_path, physical):
    provider = Provider([1], meter=physical)
    tool = retrieval(tmp_path, provider, max_provider_requests=6 if physical else 1)
    config = RuntimeDebugConfig(output_root=tmp_path, trajectory="approved", max_run_provider_requests=1)
    with RuntimeArtifactManager("p", config=config) as manager:
        observation, view = observe(tool, request())
        assert manager.budget_snapshot()["run_provider_requests"]["used"] == int(physical)
        events = list(replay(manager.run_dir, run_id=manager.run_id, paper_id="p"))
        decisions = [e["payload"] for e in events if e["kind"] == "retrieval.observation"
                     and (e["payload"] or {}).get("phase") == "fb4_decision"]
        assert [d["status"] for d in decisions] == ["positive", "budget_blocked", "budget_blocked", "budget_blocked"]
    assert observation.succeeded and len(provider.calls) == 1
    assert view["execution_summary"]["retrieval_incomplete_budget"] and view["result_marker"] == "has_hits"
    assert view["retrieval_status"] == "PARTIAL"
    assert {d["requests_used"] for d in decisions} == {1}
    assert decisions[1]["reason"] == ("physical_provider_request" if physical else "logical_request_limit")
    assert decisions[1]["failure_event_id"] in {e["event_id"] for e in view["execution_issues"]}


@pytest.mark.parametrize("first_status", [302, 503])
@pytest.mark.parametrize("available", [0, 1, 2])
def test_physical_budget_tracks_hops_of_this_query_only(tmp_path, first_status, available):
    sent = []

    def respond(http_request):
        sent.append(http_request.url.path)
        if len(sent) == 1:
            return httpx.Response(first_status, headers={"location": "/redirect"})
        return httpx.Response(200)

    class HttpSearch:
        source_id = "arxiv"

        def search(self, query, *, limit):
            client.get("https://fixture.invalid/search").raise_for_status()
            return [SearchHit(document_id="2010.12001", title="Pair hit")]

    config = RuntimeDebugConfig(output_root=tmp_path, trajectory="approved", max_run_provider_requests=2)
    with RuntimeArtifactManager("p", config=config) as manager, httpx.Client(
        transport=httpx.MockTransport(respond), follow_redirects=True, trust_env=False,
    ) as http:
        client = ResilientHttpClient(http, provider="arxiv", policy=HttpRequestPolicy(
            max_retries=1, retry_backoff_seconds=0,
        ))
        for _ in range(2 - available):
            manager.reserve_provider_request(provider="arxiv", operation="prior unrelated query")
        observation, view = observe(retrieval(tmp_path, HttpSearch()), request())
        assert manager.budget_snapshot()["run_provider_requests"]["used"] == 2
        events = list(replay(manager.run_dir, run_id=manager.run_id, paper_id="p"))

    assert len(sent) == available
    assert len([e for e in events if e["kind"] == "provider.http_finished"]) == available
    bundle = ResearchBundle.model_validate(observation.payload["research_bundle"])
    pair, deep = bundle.route_decisions[:2]
    first = bundle.search_executions[0]
    assert first.parameters["physical_dispatch_indices"] == list(range(3 - available, 3))
    assert first.parameters["requests_used"] == pair.requests_used == int(available > 0)
    assert view["execution_summary"]["retrieval_incomplete_budget"]
    assert not view["execution_summary"]["provider_failed"]
    assert view["result_marker"] != "zero_hits"
    if available == 2:
        assert observation.succeeded and pair.status == "positive" and deep.status == "budget_blocked"
        blocked = bundle.search_executions[1]
        assert blocked.parameters["physical_dispatch_indices"] == []
        assert blocked.parameters["requests_used"] == 1
    else:
        assert not observation.succeeded and pair.status == "budget_blocked"
        assert deep.status == "not_triggered" and deep.execution_id is None
        assert len(bundle.search_executions) == 1
        blocked = first
    assert blocked.failure.code == FailureCode.RETRIEVAL_BUDGET
    assert blocked.status.value == ("failed" if available == 1 else "not_run")
    assert ("not_run_reason" in blocked.parameters) == (available != 1)
    assert view["execution_summary"]["no_execution"] == (available == 0)
    receipts = [e["payload"] for e in events if e["kind"] == "retrieval.observation"
                and (e["payload"] or {}).get("execution_id") == blocked.execution_id
                and e["payload"].get("phase") == "provider_query"]
    assert receipts[-1]["status"] == blocked.status.value.upper()
    assert receipts[-1]["physical_dispatch_indices"] == blocked.parameters["physical_dispatch_indices"]


def test_another_concurrent_query_cannot_make_a_denial_look_dispatched(tmp_path):
    async def run_both():
        waiting, charged = asyncio.Event(), asyncio.Event()

        class Search:
            source_id = "arxiv"

            def __init__(self, first):
                self.first = first

            async def search(self, query, *, limit):
                reserve = current_runtime_artifacts().reserve_provider_request
                if self.first:
                    waiting.set()
                    await charged.wait()
                else:
                    await waiting.wait()
                    reserve(provider=self.source_id, operation="charged hop")
                    charged.set()
                reserve(provider=self.source_id, operation="denied hop")
                raise AssertionError("the shared budget must refuse this hop")

        return await asyncio.gather(*(
            retrieval(tmp_path / str(first), Search(first)).ainvoke(structured(request()))
            for first in (True, False)
        ))

    with RuntimeArtifactManager("p", config=RuntimeDebugConfig(output_root=tmp_path, max_run_provider_requests=1)):
        denied, interrupted = asyncio.run(asyncio.wait_for(run_both(), timeout=5))
    assert [b.search_executions[0].status.value for b in (denied, interrupted)] == ["not_run", "failed"]
    assert [b.search_executions[0].parameters["physical_dispatch_indices"] for b in (denied, interrupted)] == [[], [1]]
    assert [b.route_decisions[0].requests_used for b in (denied, interrupted)] == [0, 1]


class Refuse(ArxivQueryAdapter):
    def __init__(self, names):
        super().__init__()
        self.names = names

    def compile(self, plan):
        if plan.strategies[0].strategy_id in self.names:
            raise ValueError("synthetic compile failure")
        return super().compile(plan)


def test_pair_compile_failure_does_not_invent_a_query_or_zero_hit(tmp_path):
    provider = Provider([], [])
    observation, view = observe(retrieval(tmp_path, provider, adapter=Refuse({"S1-fb4-pair"})), request())
    assert [d["status"] for d in view["route_decisions"]] == ["compile_failed", "not_triggered", "empty", "empty"]
    assert len(provider.calls) == len(observation.payload["search_executions"]) == 2
    assert view["execution_issues"] and view["result_marker"] == "partial"
    assert view["route_decisions"][0]["requests_used"] == 0


@pytest.mark.parametrize("mode", ["empty", "multiple", "wrong_task", "wrong_database"])
def test_invalid_compiler_output_never_dispatches_or_admits_material(tmp_path, mode):
    class Invalid(ArxivQueryAdapter):
        def compile(self, plan):
            query, = super().compile(plan)
            return {
                "empty": [], "multiple": [query, query], "wrong_task": [replace(query, task_id="other")],
                "wrong_database": [replace(query, database="other")],
            }[mode]

    provider = Provider()
    observation, view = observe(retrieval(tmp_path, provider, adapter=Invalid()), request())
    assert not provider.calls and not observation.succeeded
    assert view["result_marker"] == "failed"
    assert view["execution_summary"]["compile_failed"] == 3
    assert len(view["execution_issues"]) == 3
    bundles, _ = _trusted_bundles([_event(observation)])
    assert not bundles[0].search_executions
    assert len(bundles[0].route_decisions) == 4


@pytest.mark.parametrize("fail_compile", [False, True])
def test_standard_research_close_keeps_decisions_even_without_any_success(tmp_path, monkeypatch, fail_compile):
    role = researcher(tmp_path, monkeypatch)
    database = role.tools.get("database_search")
    provider = Provider([1], [], [], [])
    adapter = Refuse({"S1-fb4-pair", "S2", "S3"}) if fail_compile else ArxivQueryAdapter()
    database.tools_by_source["arxiv"] = StructuredSourceRetrievalTool(
        source=RetrievalSource(source_id="arxiv", query_adapter=adapter, search_tool=provider),
        reference_store=database.reference_store, full_text_limit=0,
    )

    def decide(turn, wire):
        if turn == 1:
            return [call("database_search", {"source_id": "arxiv"}, "find")]
        return end()

    result, _ = run(monkeypatch, role, decide, request())
    assert len(result.research_bundles) == 1
    bundle = result.research_bundles[0]
    assert len(bundle.route_decisions) == 4
    assert len({d.search_id for d in bundle.route_decisions}) == 1
    if fail_compile:
        assert not result.search_executions and not provider.calls
        assert result.execution_failures and result.status.value != "completed"
    else:
        assert len(result.search_executions) == len(provider.calls) == 4
        audit = result.card_generation_audit[-1]
        assert not audit["unobserved_plan_routes"] and not audit["incomplete_plan_routes"]


@pytest.mark.parametrize("source", ["arxiv", "other"])
def test_pair_and_deepening_respect_source_identity_even_when_a_hit_omits_it(tmp_path, source):
    class Tagged(Provider):
        def search(self, query, *, limit):
            hits = super().search(query, limit=limit)
            return [replace(hit, source_id=source) for hit in hits] if len(self.calls) == 2 else hits

    provider = Tagged([1], [1, 2], [], [])
    bundle = retrieval(tmp_path, provider, candidate_limit=2).invoke(structured(request()))
    deep = bundle.route_decisions[1]
    if source == "arxiv":
        assert ids(bundle) == [1, 2]
        assert deep.additional_keys == ["source:arxiv:2010.12002"]
    else:
        assert ids(bundle) == [1] and len(provider.calls) == 2
        assert deep.status == "provider_failed" and deep.hit_count is None


def test_failed_deepening_retains_pair_and_stops_following_routes(tmp_path):
    provider = Provider([1], httpx.ReadTimeout("synthetic"))
    observation, view = observe(retrieval(tmp_path, provider), request())
    assert observation.succeeded and len(provider.calls) == 2
    assert [d["status"] for d in view["route_decisions"]] == [
        "positive", "provider_failed", "source_blocked", "source_blocked",
    ]
    assert len(view["results"]) == 1
    route = view["results"][0]["route_context"]["routes"][0]
    assert [q["expression"] for q in route["matched_queries"]] == ["C1 AND C2"]


@pytest.mark.parametrize("unmarked_three", [False, True])
def test_legacy_and_short_routes_never_use_feedback_or_change_bundle_shape(tmp_path, unmarked_three):
    task = request(GROUPS if unmarked_three else (GROUPS[0][:2], *GROUPS[1:]))
    plan = task.search_plan.model_copy(update={"route_policy": None})
    provider = Provider([1], [2], [3])
    bundle = retrieval(tmp_path, provider).invoke(structured(task.model_copy(update={"search_plan": plan})))
    assert len(provider.calls) == 3
    assert ("frequency" in provider.calls[0][0]) is unmarked_three
    assert "route_decisions" not in bundle.model_dump(mode="json")
    assert all("route_policy" not in e.parameters for e in bundle.search_executions)


def test_standard_short_routes_distinguish_window_from_failure_without_changing_legacy(tmp_path):
    # Same return sizes, disjointness and ranking as B NP-3. No three-group path.
    task = request((GROUPS[0][:2], *GROUPS[1:]))
    replies = ([], list(range(1, 9)), list(range(9, 17)))
    provider = Provider(*replies, *replies)
    tool = retrieval(tmp_path, provider)
    shared = DatabaseSearchTool({"arxiv": tool}, tool.reference_store)
    bound = _database(shared, task)
    args = DatabaseSearchArguments(source_id="arxiv")
    obs = asyncio.run(bound.ainvoke(args, scope=task))
    bundle = ResearchBundle.model_validate(obs.payload["research_bundle"])
    assert not bundle.route_decisions
    assert ids(bundle) == [1, 9, 2, 10, 3, 11, 4, 12]
    assert [e.status for e in bundle.search_executions] == ["succeeded"] * 3
    rows = bound.project_model_context(obs)["route_outcomes"]
    assert [(r["observed_hit_count"], r["returned_records"], r["outside_window_count"])
            for r in rows] == [(0, 0, 0), (8, 4, 4), (8, 4, 4)]
    assert not obs.payload["execution_summary"]["partial"]
    for e in bundle.search_executions[1:]:
        hits = e.parameters["observed_hits"]
        assert [h["selection"] for h in hits] == ["selected"] * 4 + ["outside_window"] * 4
        assert [h["source_record_id"] for h in hits[:4]] == [r.source_record_id for r in e.results]
        assert all("source_record_id" not in h and h["candidate_rank"] is None for h in hits[4:])
    old = asyncio.run(shared.ainvoke(args, scope=task))
    legacy = ResearchBundle.model_validate(old.payload["research_bundle"])
    assert [e.status for e in legacy.search_executions] == ["succeeded", "partial", "partial"]
    assert legacy.search_executions[-1].parameters["observed_hits"][-1]["selection"] == "not_selected_or_unmapped"
    assert ids(legacy) == ids(bundle) and provider.calls[:3] == provider.calls[3:]


def test_standard_short_mapping_failure_is_partial_even_with_other_hits_outside_window(tmp_path, monkeypatch):
    task = request((GROUPS[0][:2], *GROUPS[1:]))
    tool = retrieval(tmp_path, Provider([1, 2], [3], [4]), candidate_limit=2)
    adapt = tool.adapter.adapt_hit

    def broken(hit, *args):
        if hit.title == "Article 1":
            raise ValueError("fixture mapping failure")
        return adapt(hit, *args)

    monkeypatch.setattr(tool.adapter, "adapt_hit", broken)
    obs, view = observe(tool, task)
    bundle = ResearchBundle.model_validate(obs.payload["research_bundle"])
    first, second, third = bundle.search_executions
    assert [first.status, second.status, third.status] == ["partial", "succeeded", "succeeded"]
    assert [h["selection"] for h in first.parameters["observed_hits"]] == ["unmapped", "outside_window"]
    assert not third.results and view["route_outcomes"][2]["observed_hit_count"] == 1
    assert view["route_outcomes"][2]["outside_window_count"] == 1
    assert obs.payload["execution_summary"]["partial"] == 1
    assert view["retrieval_status"] == "PARTIAL"
    altered = third.model_dump(mode="json")
    altered["results"] = second.model_dump(mode="json")["results"]
    with pytest.raises(ValueError, match="window"):
        type(third).model_validate(altered)
    altered = first.model_dump(mode="json")
    altered["status"] = "succeeded"
    with pytest.raises(ValueError, match="window"):
        type(first).model_validate(altered)


@pytest.mark.parametrize("cause", ["mapping", "compile", "budget", "replay"])
def test_short_partial_without_visible_records_is_never_a_zero_result(tmp_path, monkeypatch, cause):
    task = request((GROUPS[0][:2], *GROUPS[1:]))
    provider = Provider([1] if cause == "mapping" else [], ReplayMissError() if cause == "replay" else [], [])
    tool = retrieval(tmp_path, provider, max_provider_requests=1 if cause == "budget" else 6,
                     adapter=Refuse({"S2"}) if cause == "compile" else None)
    if cause == "mapping":
        def reject(*args):
            raise ValueError("fixture mapping failure")
        monkeypatch.setattr(tool.adapter, "adapt_hit", reject)
    obs, view = observe(tool, task)
    assert obs.succeeded and not view["results"]
    assert view["execution_summary"]["degraded"]
    assert (view["result_marker"], view["retrieval_status"]) == ("partial", "PARTIAL")
    if cause != "mapping":
        expected = {"compile": FailureCode.COVERAGE_NOT_EXECUTED, "budget": FailureCode.RETRIEVAL_BUDGET,
                    "replay": FailureCode.RETRIEVAL_SKIPPED}[cause]
        assert {i["code"] for i in view["execution_issues"]} == {expected}


def test_short_duplicate_keeps_first_provider_rank_and_shared_slots_are_unique(tmp_path):
    class Duplicate(Provider):
        def search(self, query, *, limit):
            hits = super().search(query, limit=limit)
            return [*hits, replace(hits[0], source_id="arxiv")] if hits else []

    task = request((GROUPS[0][:2], *GROUPS[1:]))
    obs, view = observe(retrieval(tmp_path, Duplicate([1], [2], [3]), candidate_limit=2), task)
    assert view["retrieval_status"] == "HAS_RESULTS"
    bundle = ResearchBundle.model_validate(obs.payload["research_bundle"])
    first, second, third = bundle.search_executions
    assert [r.rank for r in first.results] == [1]
    assert [h["candidate_rank"] for h in first.parameters["observed_hits"]] == [1, 1]
    assert [h["candidate_rank"] for h in second.parameters["observed_hits"]] == [2, 2]
    assert third.observed_hit_count == 2 and not third.results
    altered = bundle.model_dump(mode="json")
    for h in altered["search_executions"][1]["parameters"]["observed_hits"]:
        h["candidate_rank"] = 1
    with pytest.raises(ValueError, match="window across queries"):
        ResearchBundle.model_validate(altered)
    obs.payload["research_bundle"] = altered
    with pytest.raises(ValueError, match="window across queries"):
        _database_executions(obs)
    obs.payload.pop("research_bundle")
    with pytest.raises(ValueError, match="enclosing bundle"):
        _database_executions(obs)
    obs.payload["research_bundle"] = bundle.model_dump(mode="json")
    obs.payload["search_executions"] = []
    assert _database_executions(obs) == bundle.search_executions
    one = first.model_dump(mode="json")
    one["parameters"]["observed_hits"][1]["candidate_key"] = "another"
    with pytest.raises(ValueError, match="window"):
        type(first).model_validate(one)


def test_short_budget_interruption_after_dispatch_is_a_failed_attempt(tmp_path):
    class TwoRequests(Provider):
        def search(self, query, *, limit):
            for _ in range(2):
                current_runtime_artifacts().reserve_provider_request(provider="arxiv", operation="fixture")
            raise AssertionError("unexpected second dispatch")

    task = request((GROUPS[0][:2], *GROUPS[1:]))
    config = RuntimeDebugConfig(output_root=tmp_path, trajectory="approved", max_run_provider_requests=1)
    with RuntimeArtifactManager("p", config=config):
        obs, view = observe(retrieval(tmp_path, TwoRequests()), task)
    first, *skipped = ResearchBundle.model_validate(obs.payload["research_bundle"]).search_executions
    assert first.status == "failed" and first.parameters["physical_dispatch_indices"] == [1]
    assert all(e.status == "not_run" and e.failure.code == FailureCode.RETRIEVAL_BUDGET for e in skipped)
    assert view["execution_summary"]["retrieval_incomplete_budget"]
    assert not view["execution_summary"]["provider_failed"] and not view["execution_summary"]["no_execution"]
    assert not obs.succeeded and view["result_marker"] == "failed"
