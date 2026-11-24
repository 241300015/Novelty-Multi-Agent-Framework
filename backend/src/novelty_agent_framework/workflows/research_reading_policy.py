"""Research reading menus built from tool observations, never model-written IDs.

One instance belongs to one Harness invocation. The generic Harness only knows
how to present/resolve a policy; research phases and source handles live here.
"""
from __future__ import annotations

from ..schemas.failures import FailureCode as C, CodedFailure
from ..schemas.plan_reader import ExpressionPlan
from ..schemas.planner_v1 import SearchPlanRoutes
from ..schemas.route_provenance import RouteGuidance

import json
from dataclasses import dataclass

from backend.env import ModelToolCall, ToolDefinition


@dataclass(frozen=True)
class _Action:
    label: str
    name: str
    arguments: dict


class ResearchReadingPolicy:
    def __init__(self, registry, scope, *, max_chars=8000, route_guidance: RouteGuidance = "candidate"):
        self.registry = registry
        self.scope = scope
        self.max_chars = max_chars
        self.route_guidance = route_guidance
        self.sources = (tuple(registry.get("database_search").tools_by_source)
                        if "database_search" in registry.names else ())
        self.candidates = {}
        self.consumed = set()
        self.attempted_reads = set()
        self.round_index = 0
        self.artifact_rounds = {}
        self.record_rounds = {}
        self.rounds = []
        self.routes = {}
        self.route_ranks_by_work = {}
        self.work_by_artifact = {}
        self.fulltext_records_by_work = {}
        plan = getattr(scope, "search_plan", None)
        directive = getattr(scope, "recovery", None)
        if isinstance(plan, SearchPlanRoutes):
            selection = scope.selected_strategy_ids
            routes = [s for s in plan.strategies if selection is None or s.strategy_id in selection]
            self.routes = {s.strategy_id: s for s in routes}
            if routes:
                self.rounds.append(routes)
        elif directive is not None:
            # Recovery only gets one discovery round, including a newly compiled replan.
            if plan is not None and plan.strategies:
                self.rounds.append(list(plan.strategies))
        elif plan is not None:
            # Tiered plans widen across rounds. Skip duplicate or empty subsets.
            for removed in (set(), {"strict"}, {"strict", "medium"}):
                strategies = [s for s in plan.strategies if s.level not in removed]
                if strategies and not any(strategies == r for r in self.rounds):
                    self.rounds.append(strategies)
        self.bodies = {}
        self.search_stopped = False
        self.recovery_fetches = []
        self.active = None
        self.issued_options = set()
        self.version = 0
        self.actions = {}
        action = directive.action.value if directive else None
        self.discovery_recovery = action in {"change_provider", "retry_request"}
        if action in {"read_artifact", "fetch_fulltext"}:
            self.sources = ()
            self.search_stopped = True
        if action == "read_artifact":
            self.bodies = {a.artifact_id: "读取补检指定材料" for a in directive.artifacts}
            self._next_body()
        elif action == "fetch_fulltext":
            self.recovery_fetches = [_Action("获取补检指定文献全文", "database_search", {
                "source_id": directive.source_id, "full_text_source_record_ids": [record]})
                for record in directive.source_record_ids]
            self._next_candidate()
        else:
            if directive and directive.source_id:
                self.sources = tuple(s for s in self.sources if s == directive.source_id)
            self._round_boundary()

    def _searches(self):
        if self.search_stopped or self.round_index >= len(self.rounds):
            return []
        levels = ", ".join(s.level for s in self.rounds[self.round_index])
        return [_Action(f"执行第 {self.round_index + 1} 轮检索：{source}（{levels}）",
                        "database_search", {"source_id": source}) for source in self.sources]

    @property
    def can_finish(self):
        return not self.actions

    @property
    def budget_scope_count(self):
        # Recovery and missing strategy levels must not grant three rounds.
        if getattr(self.scope, "recovery", None) is not None:
            return 1
        return max(1, len(self.rounds))

    def budget_scope(self, call):
        """Charge deferred body reads to the round that selected the source."""
        if call.name == "database_search":
            records = call.arguments.get("full_text_source_record_ids")
            if not records:
                return self.round_index + 1
            return self.record_rounds.get(
                (call.arguments.get("source_id"), records[0]), max(1, self.round_index))
        if call.name == "reader":
            return self.artifact_rounds.get(call.arguments.get("artifact_id"),
                                            max(1, self.round_index))
        return max(1, self.round_index)

    def execution_scope(self, call):
        if call.name == "database_search" and not call.arguments.get("full_text_source_record_ids"):
            if not self._searches():
                raise ValueError("no remaining search strategies; discovery is stopped")
            if self.discovery_recovery:
                return self.scope
            selected = self.rounds[self.round_index]
            if isinstance(self.scope.search_plan, ExpressionPlan):
                return self.scope.model_copy(update={"selected_strategy_ids": tuple(s.strategy_id for s in selected)})
            return self.scope.model_copy(update={"search_plan": self.scope.search_plan.model_copy(update={"strategies": selected})})
        return self.scope

    def _round_boundary(self):
        searches = self._searches()
        if searches:
            self._set(searches + [_Action("停止检索，开始阅读已选全文", "_stop", {})])
        else:
            # Empty strategy sets never reach the registry or consume a model choice.
            self.search_stopped = True
            self._next_body()

    def _next_candidate(self):
        if self.recovery_fetches:
            self._set([self.recovery_fetches.pop(0)])
            return
        if self.search_stopped:
            self._next_body()
            return
        unread = [self._read(aid, 0, f"读取摘要：{record.get('title', aid)}")
                  for aid, record in self.candidates.items() if aid not in self.consumed]
        if unread:
            self._set(unread)
        else:
            self._round_boundary()

    def _next_body(self):
        self._set([self._read(aid, 0, label) for aid, label in list(self.bodies.items())[:1]])

    def _read(self, artifact_id, start, label):
        return _Action(label + self._route_note(artifact_id), "reader", {"artifact_id": artifact_id,
                       "char_start": start, "max_chars": self.max_chars})

    def _index_route_hits(self, results):
        for item in results:
            work_id = item["work_id"]
            for hit in item.get("route_hits") or ():
                strategy_id = hit["strategy_id"]
                if strategy_id in self.routes:
                    ranks = self.route_ranks_by_work.setdefault(work_id, {})
                    ranks[strategy_id] = min(ranks.get(strategy_id, hit["rank"]), hit["rank"])

    def _route_hits(self, artifact_id):
        if self.route_guidance != "candidate":
            return []
        ranks = self.route_ranks_by_work.get(self.work_by_artifact.get(artifact_id), {})
        return [{"strategy_id": sid, "level": route.level, "rank": ranks[sid],
                 "verify_on_read": route.verify_on_read}
                for sid, route in self.routes.items() if sid in ranks]

    def _route_note(self, artifact_id):
        hits = self._route_hits(artifact_id)
        if not hits:
            return ""
        positions = "、".join(f"{hit['level']}/#{hit['rank']}" for hit in hits)
        return f"（{positions}；按计划中对应路线的 verify_on_read 核验）"

    def project_model_context(self, observation, context):
        if not self.routes or observation.tool_name != "reader":
            return context
        rows = observation.payload.get("read_results") or [observation.payload.get("read_result", {})]
        guidance = []
        for row in rows:
            hits = self._route_hits(row.get("artifact_id"))
            if hits and row.get("text"):
                guidance.append({"artifact_id": row["artifact_id"], "route_hits": hits})
        return {**context, "reading_guidance": guidance} if guidance else context

    def _set(self, actions):
        self.version += 1
        self.actions = {f"v{self.version}_{i}": action for i, action in enumerate(actions)
                        if action.name in self.registry.names or action.name in {"_skip", "_stop"}}

    def restrict_to_budget(self, has_tool_budget):
        """Keep discovery and acquisition options within their own round's quota."""
        while self.actions:
            blocked = [key for key, action in self.actions.items()
                       if action.name == "database_search" and not has_tool_budget(action)]
            if not blocked:
                return
            for key in blocked:
                del self.actions[key]
            if any(action.name == "database_search" for action in self.actions.values()):
                return
            # If all acquisitions were removed, continue with the next abstract
            # or bound recovery record. An exhausted discovery menu leads to reading.
            if any(action.name == "_stop" for action in self.actions.values()):
                self.search_stopped = True
                self._next_body()
            else:
                self._next_candidate()

    def choices(self):
        self.issued_options.update(self.actions)
        return {key: action.label for key, action in self.actions.items()}

    def selection(self, arguments, call_id):
        return ModelToolCall(id=call_id, name="choose_research_action", arguments=arguments)

    def definitions(self):
        if not self.actions:
            return ()
        return (ToolDefinition(name="choose_research_action", description=(
            "选择当前允许的下一步；Harness 执行工具并填写可信索引。菜单为空后提交最终 JSON。选项：" +
            json.dumps(self.choices(), ensure_ascii=False)),
            parameters={"type": "object", "properties": {
                "option_id": {"type": "string", "enum": list(self.actions)}},
                "required": ["option_id"], "additionalProperties": False}),)

    def resolve(self, call):
        if call.name != "choose_research_action" or set(call.arguments) != {"option_id"}:
            raise CodedFailure(C.HARNESS_DECISION_SCHEMA, "select only option_id from the current action menu")
        option = call.arguments["option_id"]
        if not isinstance(option, str) or option not in self.actions:
            code = C.HARNESS_OPTION_UNKNOWN
            if not isinstance(option, str):
                code = C.HARNESS_DECISION_SCHEMA
            elif option in self.choices().values():
                code = C.HARNESS_OPTION_LABEL
            elif option in self.issued_options:
                code = C.HARNESS_OPTION_STALE
            raise CodedFailure(code, "unknown or stale option_id; select from the current menu")
        action = self.actions[option]
        if action.name == "_skip":
            self._next_candidate()
            return None
        if action.name == "_stop":
            self.search_stopped = True
            self._next_body()
            return None
        resolved = ModelToolCall(id=call.id, name=action.name, arguments=dict(action.arguments))
        self.execution_scope(resolved)  # Validate the remaining plan before any I/O.
        return resolved

    def observe(self, call, observation):
        if call.name == "database_search":
            self._after_database(call, observation)
        elif call.name == "reader":
            self._after_read(call, observation)

    def _after_database(self, call, observation):
        acquisition = bool(call.arguments.get("full_text_source_record_ids"))
        budget_round = self.budget_scope(call)
        if acquisition:
            self._after_acquisition(call, observation, budget_round)
            return
        # Each attempted discovery consumes a strategy subset, even on errors.
        self.round_index += 1
        if not observation.succeeded:
            self._next_candidate()
            return
        bundle = observation.payload.get("research_bundle", {})
        artifacts = bundle.get("artifacts", observation.payload.get("artifacts", []))
        records = {r["source_record_id"]: r for r in bundle.get("source_records", [])}
        if self.routes:
            self._index_route_hits(observation.payload.get("database_search_result", {}).get("results", []))
            for record in records.values():
                if record.get("work_id"):
                    records_for_work = self.fulltext_records_by_work.setdefault(record["work_id"], {})
                    key = (record["source_id"], record["source_record_id"])
                    records_for_work[key] = record
                    self.record_rounds.setdefault(key, budget_round)
        for artifact in artifacts:
            if artifact.get("role") != "abstract":
                continue
            aid = artifact["artifact_id"]
            record = records.get(artifact.get("source_record_id"))
            if record is not None and aid not in self.consumed:
                if self.routes and record.get("work_id"):
                    if record["work_id"] in self.work_by_artifact.values():
                        continue
                    self.work_by_artifact[aid] = record["work_id"]
                self.candidates[aid] = record
                self.artifact_rounds.setdefault(aid, budget_round)
                self.record_rounds.setdefault((record["source_id"], record["source_record_id"]), budget_round)
        self._next_candidate()

    def _after_acquisition(self, call, observation, budget_round):
        wanted = call.arguments["full_text_source_record_ids"]
        acquired = False
        if observation.succeeded:
            bundle = observation.payload.get("research_bundle", {})
            for artifact in bundle.get("artifacts", observation.payload.get("artifacts", [])):
                aid = artifact.get("artifact_id")
                if (not aid or artifact.get("role") != "extracted_text"
                        or artifact.get("source_record_id") not in wanted):
                    continue
                acquired = True
                if (aid, 0) not in self.attempted_reads:
                    self.bodies[aid] = "读取已选文献全文"
                    self.artifact_rounds.setdefault(aid, budget_round)
                    if self.routes and self.active:
                        self.work_by_artifact[aid] = self.active.get("work_id")
        if not acquired:
            remaining = [action for action in self.actions.values() if action.arguments != call.arguments]
            if any(action.name == "database_search" and action.arguments.get("full_text_source_record_ids")
                   for action in remaining):
                self._set(remaining)
                return
        self._next_candidate()

    def _fulltext_options(self, record, note):
        if self.discovery_recovery:
            return []
        records = list(self.fulltext_records_by_work.get(record.get("work_id"), {}).values()) or [record]
        options = []
        for source in records:
            label = "获取此文献全文，留待停止检索后阅读"
            if len(records) > 1:
                label += f"（{source['source_id']} · {source.get('external_id') or source['source_record_id']}）"
            options.append(_Action(label + note, "database_search", {
                "source_id": source["source_id"],
                "full_text_source_record_ids": [source["source_record_id"]]}))
        return options

    def _after_read(self, call, observation):
        aid, start = call.arguments["artifact_id"], call.arguments.get("char_start", 0)
        self.attempted_reads.add((aid, start))
        rows = observation.payload.get("read_results") or [observation.payload.get("read_result", {})]
        row = next((r for r in rows if r.get("artifact_id") == aid and r.get("text")), None)
        if not observation.succeeded or row is None:
            self.consumed.add(aid)
            self.bodies.pop(aid, None)
            self._next_candidate()
            return
        end = row.get("char_end", start)
        if row.get("has_more") and isinstance(end, int) and end > start:
            self._set([self._read(aid, end, "继续读取摘要剩余部分" if aid in self.candidates
                                 else "继续读取全文下一段")])
            return
        if aid in self.candidates:
            self.consumed.add(aid)
            record = self.candidates[aid]
            self.active = record
            note = self._route_note(aid)
            self._set(self._fulltext_options(record, note) + [
                _Action("不获取此文献全文，继续处理本轮摘要" + note, "_skip", {})])
        else:
            self.bodies.pop(aid, None)
            self._next_body()
