"""Research reading menus built from tool observations, never model-written IDs.

One instance belongs to one Harness invocation. The generic Harness only knows
how to present/resolve a policy; research phases and source handles live here.
"""
from __future__ import annotations

from ..schemas.failures import FailureCode as C, CodedFailure

import json
from dataclasses import dataclass

from backend.env import ModelToolCall, ToolDefinition


@dataclass(frozen=True)
class _Action:
    label: str
    name: str
    arguments: dict
    automatic: bool = False


class ResearchReadingPolicy:
    def __init__(self, registry, scope, *, max_chars=8000, full_text_limit=2):
        self.registry = registry
        self.scope = scope
        self.max_chars = max_chars
        self.full_text_limit = full_text_limit
        self.full_text_attempts = set()
        self.audit = []
        self.active_read = None
        self.sources = (tuple(registry.get("database_search").tools_by_source)
                        if "database_search" in registry.names else ())
        self.candidates = {}
        self.consumed = set()
        self.attempted_reads = set()
        self.round_index = 0
        self.artifact_rounds = {}
        self.record_rounds = {}
        self.rounds = []
        plan = getattr(scope, "search_plan", None)
        if plan is not None and plan.is_independent_routes:
            self.rounds.append(plan)
        elif plan is not None:
            # Keep Planner's strategies intact; only remove levels, never compile
            # or interpret provider results/fallbacks here. Skip duplicate/empty subsets.
            for removed in (set(), {"strict"}, {"strict", "medium"}):
                strategies = [s for s in plan.strategies if s.level not in removed]
                if strategies and not any(strategies == r.strategies for r in self.rounds):
                    self.rounds.append(plan.model_copy(update={"strategies": strategies}))
        self.bodies = {}
        self.search_stopped = False
        self.recovery_fetches = []
        self.active = None
        self.issued_options = set()
        self.version = 0
        self.actions = {}
        directive = getattr(scope, "recovery", None)
        action = directive.action.value if directive else None
        self.discovery_recovery = action in {"change_provider", "retry_request"}
        if directive is not None:
            # Every recovery gets one round, including a newly compiled replan.
            # Its menu and budget must authorize the same number of rounds.
            self.rounds = [plan] if plan is not None and plan.strategies else []
        if action in {"read_artifact", "fetch_fulltext"}:
            self.sources = ()
            self.search_stopped = True
        if action == "read_artifact":
            store = getattr(getattr(registry.get("reader"), "reader", None), "reference_store", None)
            for address in directive.artifacts:
                artifact = (store.find_artifact(scope.subject_paper_id, address.artifact_id)
                            if store and address.namespace == "research_reference" else None)
                key = address.artifact_id
                if artifact and artifact.role == "full_text" and artifact.provenance.get("material_representation") == "raw":
                    key = (artifact.source_record_id, "full_text", address.artifact_id)
                self.bodies[key] = "Read material specified for follow-up"
            self._next_body()
        elif action == "fetch_fulltext":
            self.recovery_fetches = [_Action("Acquire full text for the paper specified for follow-up", "database_search", {
                "source_id": directive.source_id, "full_text_source_record_ids": [record]})
                for record in directive.source_record_ids[:self.full_text_limit]]
            for record in directive.source_record_ids[self.full_text_limit:]:
                self._audit("exploration_full_text_limit_reached", {"source_record_id": record})
            self._next_candidate()
        else:
            if directive and directive.source_id:
                self.sources = tuple(s for s in self.sources if s == directive.source_id)
            self._round_boundary()

    def _searches(self):
        if self.search_stopped or self.round_index >= len(self.rounds):
            return []
        levels = ", ".join(s.level for s in self.rounds[self.round_index].strategies)
        return [_Action(f"Run search round {self.round_index + 1}: {source}（{levels}）",
                        "database_search", {"source_id": source, "discovery_only": True}) for source in self.sources]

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
            return self.artifact_rounds.get(self._read_key(call),
                                            max(1, self.round_index))
        return max(1, self.round_index)

    def execution_scope(self, call):
        if call.name == "database_search" and not call.arguments.get("full_text_source_record_ids"):
            if not self._searches():
                raise ValueError("no remaining search strategies; discovery is stopped")
            if self.discovery_recovery:
                return self.scope
            return self.scope.model_copy(update={"search_plan": self.rounds[self.round_index]})
        return self.scope

    def _round_boundary(self):
        searches = self._searches()
        if searches:
            self._set(searches + [_Action("Stop discovery and begin reading the selected papers' full texts", "_stop", {})])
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
        unread = [self._read(aid, 0, f"Read abstract: {record.get('title', aid)}", automatic=True)
                  for aid, record in self.candidates.items() if aid not in self.consumed]
        if unread:
            self._set(unread)
        else:
            self._round_boundary()

    def _next_body(self):
        self._set([self._read(aid, 0, label, automatic=True) for aid, label in list(self.bodies.items())[:1]])

    @staticmethod
    def _read_key(call):
        candidate = call.arguments.get("candidate")
        if candidate:
            key = (candidate["source_record_id"], candidate["part"])
            return (*key, candidate["raw_id"]) if candidate.get("raw_id") else key
        return call.arguments.get("artifact_id")

    def _read(self, artifact_id, start, label, continuation=None, *, automatic=False):
        if isinstance(artifact_id, tuple):
            record_id, part = artifact_id[:2]
            candidate = {"source_record_id": record_id, "part": part}
            if len(artifact_id) == 3:
                candidate["raw_id"] = artifact_id[2]
            if continuation:
                candidate["continuation"] = continuation
            return _Action(label, "reader", {"candidate": candidate, "max_chars": self.max_chars}, automatic=automatic)
        return _Action(label, "reader", {"artifact_id": artifact_id,
                       "char_start": start, "max_chars": self.max_chars}, automatic=automatic)

    def _set(self, actions):
        self.version += 1
        self.actions = {f"v{self.version}_{i}": action for i, action in enumerate(actions)
                        if action.name in self.registry.names or action.name in {"_keep", "_skip", "_stop", "_finish_body"}}

    def choices(self):
        self.issued_options.update(self.actions)
        return {key: action.label for key, action in self.actions.items()}

    def automatic_reader_option(self) -> str | None:
        """Only forced first reads. Continuations must expose the previous page to the model."""
        # Reader history contains only receipts. Never hide an unconsumed page.
        if self.active_read is not None or getattr(self.scope, "recovery", None) is not None:
            return None
        if len(self.actions) != 1:
            return None
        key, action = next(iter(self.actions.items()))
        return key if action.name == "reader" and action.automatic else None

    def selection(self, arguments, call_id):
        return ModelToolCall(id=call_id, name="choose_research_action", arguments=arguments)

    def definitions(self):
        if not self.actions:
            return ()
        return (ToolDefinition(name="choose_research_action", description=(
            "Choose a currently authorized next step. The Harness executes the tool and supplies trusted references. Options: " +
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
        self.active_read = None
        if action.name == "_finish_body":
            self.bodies.pop(action.arguments["key"], None)
            self._next_candidate()
            return None
        if action.name in {"_keep", "_skip"}:
            self._audit("selected_in_exploration" if action.name == "_keep"
                        else "skipped_in_exploration", self.active)
            self.active = None
            self._next_candidate()
            return None
        if action.name == "_stop":
            self.search_stopped = True
            self._next_body()
            return None
        records = action.arguments.get("full_text_source_record_ids", [])
        if records:
            record = (action.arguments["source_id"], records[0])
            if record in self.full_text_attempts or len(self.full_text_attempts) >= self.full_text_limit:
                raise ValueError("exploration full-text quota exhausted")
            self.full_text_attempts.add(record)
            if self.active is not None:
                self._audit("full_text_selected_in_exploration", self.active)
                self.active = None
        resolved = ModelToolCall(id=call.id, name=action.name, arguments=dict(action.arguments))
        self.execution_scope(resolved)  # Validate the remaining plan before any I/O.
        return resolved

    def _audit(self, reason_code, record):
        if record:
            self.audit.append({"namespace": "research_reference", "reason_code": reason_code,
                               **{key: record[key] for key in ("source_record_id", "work_id", "title")
                                  if record.get(key)}})

    def take_audit(self):
        rows, self.audit = self.audit, []
        return rows

    def project_history(self, observation):
        if observation.tool_name != "reader" or not observation.succeeded:
            return None
        reads = observation.payload.get("read_results") or [observation.payload.get("read_result")]
        receipts = []
        for row in reads:
            if not isinstance(row, dict) or "text" not in row:
                continue
            receipt = {key: row[key] for key in ("namespace", "work_id", "artifact_id", "read_id",
                        "role", "char_start", "char_end", "has_more") if key in row}
            work_id = row.get("work_id")
            title = next((record["title"] for record in self.candidates.values()
                          if work_id and record.get("work_id") == work_id and record.get("title")), None)
            if title:
                receipt["title"] = title
            receipts.append(receipt)
        if receipts:
            return {"succeeded": True, "status": "projected", "reason_code": "reader_text_in_current_turn_only",
                    "read_receipts": receipts}
        return None

    def model_context(self):
        if self.active_read is None:
            return ""
        return "Current Reader observation:\n" + json.dumps(self.active_read, ensure_ascii=False)

    def observe(self, call, observation):
        if call.name == "database_search":
            self._after_database(call, observation)
        elif call.name == "reader":
            self._after_read(call, observation)

    def _after_database(self, call, observation):
        acquisition = bool(call.arguments.get("full_text_source_record_ids"))
        budget_round = self.budget_scope(call)
        if not acquisition:
            # Each attempted discovery consumes a strategy subset, including errors
            # and zero/newless results. Providers keep their own retry/fallback logic.
            self.round_index += 1
        if not observation.succeeded:
            self._next_candidate()
            return
        bundle = observation.payload.get("research_bundle", {})
        artifacts = bundle.get("artifacts", observation.payload.get("artifacts", []))
        records = {r["source_record_id"]: r for r in bundle.get("source_records", [])}
        if acquisition:
            wanted = set(call.arguments["full_text_source_record_ids"])
            raw_records = {a.get("source_record_id") for a in artifacts if a.get("role") == "full_text"} & wanted
            for artifact in artifacts:
                record_id = artifact.get("source_record_id")
                if record_id not in raw_records or artifact.get("role") != "full_text":
                    continue
                key = (record_id, "full_text", artifact["artifact_id"])
                if (key, 0) not in self.attempted_reads:
                    self.bodies[key] = "Read the acquired candidate full text"
                    self.artifact_rounds.setdefault(key, budget_round)
            for artifact in artifacts:
                aid = artifact.get("artifact_id")
                if (aid and artifact.get("role") == "extracted_text"
                        and artifact.get("source_record_id") in wanted - raw_records
                        and (aid, 0) not in self.attempted_reads):
                    self.bodies[aid] = "Read the selected paper's full text"
                    self.artifact_rounds.setdefault(aid, budget_round)
            if raw_records and self.bodies:
                self._next_body()
                return
        else:
            for record_id, record in records.items():
                if record.get("abstract") and record.get("work_id"):
                    key = (record_id, "abstract")
                    self.candidates.setdefault(key, record)
                    self.artifact_rounds.setdefault(key, budget_round)
                    self.record_rounds.setdefault((record["source_id"], record_id), budget_round)
            for artifact in artifacts:
                if artifact.get("role") != "abstract":
                    continue
                aid = artifact["artifact_id"]
                record = records.get(artifact.get("source_record_id"))
                if record is not None and not record.get("abstract") and aid not in self.consumed:
                    self.candidates[aid] = record
                    self.artifact_rounds.setdefault(aid, budget_round)
                    self.record_rounds.setdefault(
                        (record["source_id"], record["source_record_id"]), budget_round)
        self._next_candidate()

    def _after_read(self, call, observation):
        aid = self._read_key(call)
        start = observation.payload.get("read_result", {}).get("char_start", call.arguments.get("char_start", 0))
        self.attempted_reads.add((aid, start))
        rows = observation.payload.get("read_results") or [observation.payload.get("read_result", {})]
        row = next((r for r in rows if r.get("text") and
                    (isinstance(aid, tuple) or r.get("artifact_id") == aid)), None)
        if not observation.succeeded or row is None:
            self.consumed.add(aid)
            self.bodies.pop(aid, None)
            self._next_candidate()
            return
        self.active_read = row
        end = row.get("char_end", start)
        if row.get("has_more") and isinstance(end, int) and end > start:
            page = observation.payload.get("candidate_page")
            resume = page.get("continuation") if page else None
            label = "Read the remainder of the abstract" if aid in self.candidates else "Read the next full-text passage"
            actions = [self._read(aid, end, label, resume)]
            if page and aid not in self.candidates:
                actions.insert(0, _Action("Finish reading this paper and continue to the candidates", "_finish_body", {"key": aid}))
            self._set(actions)
            return
        if aid in self.candidates:
            self.consumed.add(aid)
            record = self.candidates[aid]
            self.active = record
            label = "Read this paper's body to verify details" if isinstance(aid, tuple) else "Select this body text for reading after discovery ends"
            source_record = (record["source_id"], record["source_record_id"])
            acquisitions = []
            if not self.discovery_recovery and source_record not in self.full_text_attempts:
                if len(self.full_text_attempts) < self.full_text_limit:
                    acquisitions.append(_Action(label, "database_search", {
                        "source_id": source_record[0], "full_text_source_record_ids": [source_record[1]]}))
                else:
                    self._audit("exploration_full_text_limit_reached", record)
            self._set(acquisitions + [_Action("Keep as EvidenceCard candidate (using read materials only)", "_keep", {}),
                                      _Action("Skip this paper and continue with candidates in this round", "_skip", {})])
        else:
            self.bodies.pop(aid, None)
            if isinstance(aid, tuple):
                self._next_candidate()
            else:
                self._next_body()
