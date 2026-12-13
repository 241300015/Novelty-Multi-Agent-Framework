"""Point-level choices: adopt card judgments, inspect a target, or discard a card.

The model never reconstructs comparisons. The invocation owns menus, frozen
targets and the assembled result; retained evidence stays outside default input.
"""
from __future__ import annotations

from copy import deepcopy
from dataclasses import replace
import json
import uuid

from backend.env import ModelToolCall

from ..core.reviewer_choices import ReviewerSelectionError
from ..core.reviewer_summary import work_only_evidence
from ..schemas import ResearcherToolObservation, ReviewStatus
from ..schemas.domain import ReviewerSummaryDraft
from ..schemas.reviewer_handoff import CardJudgmentHandoff, ReviewerSummaryNarrative, SummaryRecheckTarget


class SummaryRecheckTool:
    name = "reviewer_recheck"
    description = "Show Evidence already selected for the specified EvidenceCard. MUST NOT search or issue a new card judgment."
    args_schema = SummaryRecheckTarget

    def __init__(self, verification, *, on_record=None):
        self.verification = verification
        self.on_record = on_record

    async def ainvoke(self, arguments, *, scope):
        record = self.verification.recheck(arguments)
        if self.on_record is not None:
            self.on_record(record)
        return ResearcherToolObservation(tool_name=self.name,
            arguments=arguments.model_dump(mode="json"), succeeded=True,
            payload={"targeted_verification": record})


class ReviewerSummaryPolicy:
    pending_instruction = "Point-level review is still in progress. Select ONLY a current option_id. MUST NOT supply or modify card judgments."

    def __init__(self, request, choices, verification, *, max_calls=6):
        self.max_calls = max_calls
        self.request, self.references, self.verification = request, choices, verification
        self.cards = {h["card_id"]: deepcopy(h) for h in choices.handoffs
                      if h["status"] == "completed" and h.get("review")}
        self.active = list(self.cards)
        self.discarded, self.decisions, self.observations = [], [], []
        self.prefix, self.version = uuid.uuid4().hex, 0
        self.stage, self.transitions = "select_judgments", ["select_judgments"]
        self.pending = None
        self.withheld = set()
        self.force_insufficient = False
        self._menu()

    @property
    def can_finish(self):
        return self.stage == "draft"

    def _stage(self, stage):
        self.stage = stage
        self.transitions.append(stage)

    def _set(self, actions):
        self.version += 1
        self.actions = {f"rs_{self.prefix}_{self.version}_{i}": action
                        for i, action in enumerate(actions)}

    def _retained(self, cid):
        return [c for c in self.cards[cid]["review"]["feature_comparisons"]
                if (cid, c["work_id"], c["feature_id"]) not in self.withheld]

    def _conflicts(self):
        groups = {}
        for cid in self.active:
            for c in self._retained(cid):
                key = (c["work_id"], c["feature_id"])
                groups.setdefault(key, set()).add((c["relation"], c["basis_type"], c["source_context"]))
        return [{"work_id": w, "feature_id": f} for (w, f), values in groups.items() if len(values) > 1]

    def _menu(self):
        conflict = bool(self._conflicts())
        actions = [("finish", None, "Use the remaining card judgments to draft the evidence rationale first. "
                    "Then decide whether to adjudicate the Novelty Point or report insufficient evidence.")]
        if not self.active or conflict:
            actions = [("insufficient", None, "Finish with insufficient Evidence. Preserve existing judgments and limitations from conflicts")]
        # Finish and draft need two calls. A recheck also needs its own disposition.
        remaining = self.max_calls - len(self.decisions)
        for cid in self.active:
            if remaining < 3:
                break
            label = self.references.choice("c", cid)
            actions.append(("discard", cid, f"Discard this card judgment: {label}"))
            if remaining < 4 or len(self.observations) >= self.verification.max_requests:
                continue
            review = CardJudgmentHandoff.model_validate(self.cards[cid]["review"])
            for wid, eid in work_only_evidence(review):
                quote = self.verification.sources[eid]
                chars = len(getattr(quote, "exact_quote", getattr(quote, "quote", "")))
                if 0 < chars <= self.verification.max_chars - self.verification.chars:
                    target = SummaryRecheckTarget(card_id=cid, work_id=wid, scope="work",
                        evidence_ids=[eid], question="Check the Work-level judgment and limitations. "
                        "Only keep or discard the original card judgment.")
                    work = self.references.choice("w", wid)
                    evidence = self.references.choice("e", eid)
                    actions.append(("recheck", target,
                        f"Work-level check for {label} / {work} / {evidence}"))
            for comparison in self._retained(cid):
                if not comparison["evidence_refs"]:
                    continue
                target = SummaryRecheckTarget(card_id=cid, work_id=comparison["work_id"],
                    feature_id=comparison["feature_id"], evidence_ids=comparison["evidence_refs"],
                    question="Check whether the selected Evidence supports this card's existing Technical Feature judgment. You may withhold this comparison, keep the card or discard it. MUST NOT rewrite its judgment.")
                # Do not offer a partial quote as if it were the full evidence.
                chars = sum(len(getattr(self.verification.sources[eid], "exact_quote",
                                       getattr(self.verification.sources[eid], "quote", "")))
                            for eid in target.evidence_ids)
                if 0 < chars <= self.verification.max_chars - self.verification.chars:
                    actions.append(("recheck", target, f"Recheck selected Evidence for {label} / {comparison['feature_id']}"))
        self._set(actions)

    def choices(self):
        return {key: action[2] for key, action in self.actions.items()}

    def selection(self, arguments, call_id):
        return ModelToolCall(id=call_id, name="choose_summary_action", arguments=arguments)

    def resolve(self, call):
        if (call.name != "choose_summary_action" or set(call.arguments) != {"option_id"}
                or not isinstance(call.arguments["option_id"], str)
                or call.arguments["option_id"] not in self.actions):
            raise ReviewerSelectionError("select a current summary option_id")
        kind, value, _ = self.actions[call.arguments["option_id"]]
        self.decisions.append({"stage": self.stage, "option_id": call.arguments["option_id"],
            "action": kind, "target": value.model_dump(mode="json") if kind in {"recheck", "withhold"} else value})
        if kind in {"finish", "insufficient"}:
            self.force_insufficient = kind == "insufficient"
            self._stage("draft")
            self._set([])
        elif kind in {"discard", "keep", "withhold"}:
            if kind == "withhold":
                self.withheld.add((value.card_id, value.work_id, value.feature_id))
            if kind == "discard":
                self.active.remove(value)
                self.discarded.append(value)
            self.pending = None
            self._stage("select_judgments")
            self._menu()
        else:
            self.pending = value
            self._stage("rechecking")
            self._set([])
            return ModelToolCall(id=call.id, name=SummaryRecheckTool.name,
                                 arguments=value.model_dump(mode="json"))
        return None

    def observe(self, call, observation):
        self.observations.append(observation)
        self._stage("decide_rechecked_card")
        cid = self.pending.card_id
        options = [("keep", cid, "Keep the original card judgment and continue selecting"),
                   ("discard", cid, "Discard this card judgment and continue selecting")]
        if observation.succeeded and self.pending.scope == "feature" and any((c["work_id"], c["feature_id"]) !=
                                         (self.pending.work_id, self.pending.feature_id)
                                         for c in self._retained(cid)):
            options.append(("withhold", self.pending,
                            "Withhold this feature comparison only. Retain the other judgments on this card."))
        self._set(options)

    def project_model_context(self, observation, context):
        if observation.succeeded:
            return self.references.project(observation.payload)
        return {"succeeded": False, "error": "This recheck is incomplete and cannot confirm the card judgment."}

    def snapshot(self):
        return deepcopy({"stage": self.stage, "transitions": self.transitions,
            "adopted_card_ids": self.active if self.stage in {"draft", "complete"} else [],
            "remaining_card_ids": self.active, "discarded_card_ids": self.discarded,
            "withheld_features": [list(x) for x in sorted(self.withheld)],
            "decisions": self.decisions, "force_insufficient": self.force_insufficient,
            "rechecks": [{"target": obs.arguments, "succeeded": obs.succeeded}
                         for obs in self.observations]})

    def draft_schema(self):
        from ..agents.reviewer_card import _strict_support_schema
        schema = _strict_support_schema(ReviewerSummaryNarrative.model_json_schema())
        if self.force_insufficient:
            schema["properties"]["status"] = {"type": "string", "enum": ["insufficient_evidence"]}
            schema["properties"]["verdict"] = {"type": "null"}
            schema["properties"]["confidence"] = {"type": "null"}
        return schema

    def final_options(self, options):
        return replace(options, tools=(), tool_choice="none", response_format={
            "type": "json_schema", "json_schema": {"name": "reviewer_summary_narrative",
                "strict": True, "schema": self.draft_schema()}})

    def model_context(self):
        # Do not project snapshot's internal control fields as model-authored IDs.
        result = {"summary_state": {"stage": self.stage,
            "remaining_card_choices": [self.references.choice("c", cid) for cid in self.active],
            "discarded_card_choices": [self.references.choice("c", cid) for cid in self.discarded],
            "conflicts": self.references.project(self._conflicts()),
            "withheld_features": [{"card": self.references.choice("c", cid),
                                   "work": self.references.choice("w", work), "feature": feature}
                                  for cid, work, feature in sorted(self.withheld)],
            "remaining_rechecks": self.verification.max_requests - len(self.observations),
            "remaining_recheck_chars": self.verification.max_chars - self.verification.chars,
            "instruction": "Write verdict_reason first. Only then decide status and verdict. Do not rely on withheld features or discarded cards."}}
        if self.can_finish:
            result["review_schema"] = self.draft_schema()
        return json.dumps(result, ensure_ascii=False)

    def assemble(self, payload):
        if not self.can_finish:
            raise ValueError("cannot assemble before summary choices finish")
        narrative = ReviewerSummaryNarrative.model_validate(payload)
        if self.force_insufficient and narrative.status is not ReviewStatus.INSUFFICIENT_EVIDENCE:
            raise ValueError("unresolved conflicts or no retained cards require insufficient evidence")
        if narrative.status is ReviewStatus.INSUFFICIENT_EVIDENCE and narrative.confidence is not None:
            raise ValueError("insufficient evidence requires null confidence")
        facts = {}
        for field in ("feature_comparisons", "highly_relevant_works"):
            entries = [entry for cid in self.active for entry in (
                self._retained(cid) if field == "feature_comparisons" else self.cards[cid]["review"][field])]
            # Only byte-equivalent structured facts collapse. Never merge or
            # pick between different judgments for the same Work/feature.
            facts[field] = list({json.dumps(entry, sort_keys=True, ensure_ascii=False): deepcopy(entry)
                                 for entry in entries}.values())
        return ReviewerSummaryDraft(novelty_point_id=self.request.novelty_point.point_id,
                                    **narrative.model_dump(), **facts)

    def comparison_origins(self, review):
        return [{"feature_id": f.feature_id, "work_id": f.work_id, "mode": "inherited",
                 "assembly": "harness_card_selection", "evidence_refs": f.evidence_refs,
                 "card_ids": [cid for cid in self.active
                              if f.model_dump(mode="json") in self._retained(cid)]}
                for f in review.feature_comparisons]

    def complete(self):
        if not self.can_finish:
            raise ValueError("cannot complete pending summary choices")
        self._stage("complete")
