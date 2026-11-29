"""Replay a frozen retrieval prefix through the official guided Researcher and point workflow."""
from __future__ import annotations

import dataclasses
import gzip
import hashlib
import json
from pathlib import Path
import tempfile

from backend.env import ModelToolCall
from novelty_agent_framework.config.factory import build_workflow
from novelty_agent_framework.config.loader import load_application_config
from novelty_agent_framework.persistence import _atomic_write_json
from novelty_agent_framework.schemas import TaskResearchRequest
from novelty_agent_framework.tools.researcher_registry import ResearcherToolRegistry
from novelty_agent_framework.workflows.research_reading_policy import ResearchReadingPolicy

from .frozen_retrieval import FrozenRetrieval

ROOT = Path(__file__).resolve().parents[2]
EXPERIMENT = ROOT / "docs/experiments/retrieval-return-count"
PROFILE = EXPERIMENT / "luna-profile.json"


def fingerprint(obj):
    encoded = json.dumps(obj, ensure_ascii=False, separators=(",",":"), sort_keys=True).encode()
    return hashlib.sha256(encoded).hexdigest()


class TraceRegistry(ResearcherToolRegistry):
    """Preserve production schema, menu and execution; append actual tool observations."""
    def __init__(self, tools, trace_path, role):
        super().__init__(tools)
        self.trace_path, self.role = trace_path, role

    async def execute_validated(self, tool_name, arguments, *, scope, started=None):
        obs = await super().execute_validated(tool_name, arguments, scope=scope, started=started)
        if self.trace_path:
            row = {"role":self.role,"tool":tool_name,"arguments":arguments.model_dump(mode="json"),
                   "observation":obs.model_dump(mode="json")}
            with gzip.open(self.trace_path, "at", encoding="utf8") as out:
                out.write(json.dumps(row,ensure_ascii=False,separators=(",",":"))+"\n")
        return obs


def assemble(pool, selected_ids, materials, store_dir, *, tool_trace=None):
    store_dir = Path(store_dir)
    if store_dir.exists() and any(store_dir.iterdir()):
        raise ValueError("Initial source namespace is not empty")
    store_dir.mkdir(parents=True,exist_ok=True)
    config = load_application_config(profile_path=PROFILE,environ={})
    if not (config.researcher.harness.guided_reading and config.reviewer.enabled):
        raise ValueError("Expected the formal reading workflow and Reviewer")
    for role in (config.researcher,config.reviewer):
        if config.models[role.model.alias].model != "gpt-6-luna" or role.model.reasoning_effort != "none":
            raise ValueError("Unexpected downstream deployment")
    workflow = build_workflow(config,output_root=store_dir)
    researcher = workflow.services.task_researcher
    target = pool["target_identity"]
    identity = {"title":target["title"],"identifiers":([{"namespace":"arxiv","value":target["arxiv_id"]}]
                 if target.get("arxiv_id") else [])}
    request = TaskResearchRequest(subject_paper_id=target.get("paper_id") or pool["case_id"],
        run_id="frozen-"+pool["case_id"]+"-"+pool["strategy"], novelty_point=pool["novelty_point"],
        research_task=pool["research_task"], search_plan=pool["plan"], target_identity=identity)
    if not request.search_plan.is_independent_routes:
        raise ValueError("Frozen strategy must remain a single independent-routes research round")
    database = researcher.tools.get("database_search")
    frozen = FrozenRetrieval(request,pool,selected_ids,materials,database.reference_store)
    database.tools_by_source = {"arxiv":frozen}
    if set(researcher.tools.names) != {"reference_search","database_search","reader"}:
        raise ValueError(f"Unfrozen Researcher capability: {researcher.tools.names}")
    for service, role in [(researcher,"researcher"),(workflow.services.reviewer,"reviewer")]:
        registry = TraceRegistry([service.tools.get(n) for n in service.tools.names],tool_trace,role)
        service.tools = registry
        service.harness.registry = registry
    return config,workflow,request,frozen


def executable_hash():
    # Include production behavior and prompt text plus the experiment-only execution adapters.
    files = []
    for parent in (ROOT/"backend/env", ROOT/"backend/src/novelty_agent_framework"):
        files.extend(sorted(p for p in parent.rglob("*") if p.is_file() and p.suffix in {".py",".md",".json"}))
    files.extend(sorted((ROOT/"scripts/return_count"/name) for name in
        ["adjudicate.py","budget.py","downstream.py","frozen_retrieval.py","materials.py"]))
    return fingerprint([(p.relative_to(ROOT).as_posix(),hashlib.sha256(p.read_bytes()).hexdigest()) for p in files])


async def verify(pool, selected_ids, materials, summary_input_date):
    """Fingerprint effective model-visible state and prove K-bounded formal discovery offline."""
    if summary_input_date != pool["summary_input_date"]:
        raise ValueError("Reviewer date differs from frozen input date")
    selected_ids = list(selected_ids)
    with tempfile.TemporaryDirectory() as tmp:
        cfg,wf,req,frozen = assemble(pool,selected_ids,materials,Path(tmp))
        researcher = wf.services.task_researcher
        registry = researcher.tools
        policy = researcher.harness.action_policy_factory(registry,req)
        if policy.budget_scope_count != 1:
            raise ValueError("Independent routes unexpectedly multiplied the reading budget")
        db_call = ModelToolCall(id="offline-replay",name="database_search",arguments={"source_id":"arxiv"})
        effective = {"code":executable_hash(),"application":cfg.model_dump(mode="json"),
            "request":req.model_dump(mode="json"),"summary_date":summary_input_date,
            "cost_and_admission":{k:v for k,v in json.loads((EXPERIMENT/"budget_protocol.json").read_text()).items()
                  if k in {"max_request_bytes","max_output_tokens","max_attempts_per_run","pricing_hash",
                           "reservation_rule","user_cap","ceilings","requested_service_tier"}},
            "researcher_messages":researcher._render_prompt(req,tool_names=registry.names),
            "researcher_tools":registry.descriptions(),"reviewer_tools":wf.services.reviewer.tools.descriptions(),
            "initial_menu":policy.choices(),"initial_definitions":[dataclasses.asdict(v) for v in policy.definitions()],
            "researcher_limits":dataclasses.asdict(researcher.harness.config),
            "reviewer_limits":dataclasses.asdict(wf.services.reviewer.harness.config),
            "source_cache_at_start":"empty","history_receipts":[x.parameters["receipt_sha256"] for x in frozen.executions]}
        obs = await registry.execute("database_search",db_call.arguments,scope=policy.execution_scope(db_call))
        observed = obs.payload.get("database_search_result",{}).get("results",[])
        if not obs.succeeded or [x["work_id"] for x in observed] != [frozen.works[i].work_id for i in selected_ids]:
            raise ValueError(f"Frozen discovery failed or reordered records: {obs.error}")
        if obs.payload["execution_summary"]["total"] != len(pool["queries"]):
            raise ValueError("Formal discovery dropped its historical search executions")
        policy.observe(db_call,obs)
        effective.update(discovery=registry.project_model_context("database_search",obs),
                         candidate_menu=policy.choices(),
                         candidate_definitions=[dataclasses.asdict(v) for v in policy.definitions()],
                         candidate_bindings=[frozen.records[i].model_dump(mode="json") for i in selected_ids],
                         permitted_materials=[materials[i] for i in selected_ids],
                         validator_metadata=[{"work":pool["works"][i],"receipts":[q["receipt"]["sha256"] for q in pool["queries"] if i in q["hits"]]} for i in selected_ids])
        outside = set(pool["ranked"]) - set(selected_ids)
        if outside:
            from novelty_agent_framework.tools.database_search.structured_retrieval import StructuredRetrievalAdapter
            bad_record = StructuredRetrievalAdapter.stable_id("src","arxiv",sorted(outside)[0]+"v1")
        else:
            bad_record = "src_outside_frozen_prefix"
        denied = await registry.execute("database_search",{"source_id":"arxiv",
            "full_text_source_record_ids":[bad_record]},scope=req)
        if denied.succeeded:
            raise ValueError("Cross-prefix full-text access was accepted")
        read = await registry.execute("reader",{"candidate":{"source_record_id":bad_record,"part":"abstract"},
                                                "max_chars":128},scope=req)
        if read.succeeded:
            raise ValueError("A source record outside K was readable")
        from novelty_agent_framework.persistence import SubjectReferenceStore
        subject = SubjectReferenceStore(tmp)
        try:
            subject_manifest = subject.load_manifest(req.subject_paper_id)
        except FileNotFoundError:
            subject_manifest = None
        if subject_manifest and (subject_manifest.works or subject_manifest.artifacts):
            raise ValueError("Subject-reference namespace is not isolated")
        return {"fingerprint":fingerprint(effective),"observed_works":selected_ids,
                "projected_discovery_sha256":fingerprint(effective["discovery"]),
                "candidate_menu_sha256":fingerprint(effective["candidate_menu"]),
                "allowed_materials_sha256":fingerprint(effective["permitted_materials"]),
                "executable_sha256":effective["code"],"archived_executions":len(frozen.executions),
                "research_rounds":1, "outside_fulltext_denied":True,"outside_reader_denied":True}


def terminal_state(result, outcome):
    failures = list(result.execution_failures)
    if result.card_correction_failure:
        failures.append(result.card_correction_failure)
    codes = [f.code.value for f in failures]
    card_reasons = [(r.get("review") or {}).get("incomplete_reason") for r in outcome["review_card_results"]]
    reasons = [*card_reasons, outcome["metrics"]["reviewer_incomplete_reason"]]
    if any("budget" in code for code in codes) or "budget_exhausted" in reasons:
        return "budget_truncated", "model, tool, reading or review budget reached"
    if any("context" in code for code in codes):
        return "context_limited", ", ".join(codes)
    if any(code.startswith(("provider.","model.transport","model.timeout")) for code in codes):
        return "provider_failure", ", ".join(codes)
    if any(code.startswith("model.") for code in codes) or "technical_error" in reasons:
        return "model_error", ", ".join(codes) or "technical Reviewer or summary failure"
    if result.status.value != "completed":
        return "execution_error", ", ".join(codes) or f"Researcher returned {result.status.value}"
    if outcome["metrics"]["gate_accepted_adopted_work_ids"]:
        return "completed", "reviewed evidence passed final gate"
    return "completed", "completed without final adopted evidence"


async def execute(pool, selected_ids, materials, run_dir, summary_input_date):
    """One actual physical run. The caller owns the cumulative model-budget context."""
    from .adjudicate import adjudicate
    from .budget import phase, Ledger
    from backend.env.model_client import _model_call_budget
    guard = _model_call_budget.get()
    if not isinstance(guard, Ledger) and not isinstance(getattr(guard,"__self__",None),Ledger):
        raise RuntimeError("No experiment-wide dispatch ledger installed")
    if summary_input_date != pool["summary_input_date"]:
        raise ValueError("Reviewer date differs from frozen input date")
    selected_ids = list(selected_ids)
    if not selected_ids:
        raise ValueError("Empty pools are deterministic cells, do not dispatch a model")
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True,exist_ok=True)
    if (run_dir/"task-request.json").exists():
        raise FileExistsError("Existing physical attempt must be resumed through the experiment ledger")
    store_dir = ROOT/"outputs/return-count-stores"/run_dir.name
    _,wf,request,frozen = assemble(pool,selected_ids,materials,store_dir,tool_trace=run_dir/"tools.jsonl.gz")
    _atomic_write_json(run_dir/"task-request.json",request.model_dump(mode="json"))
    researcher = wf.services.task_researcher
    builder = researcher.evidence_builder
    build = builder.build
    drafts = []

    def record_draft(draft, **kwargs):
        drafts.append(draft.model_dump(mode="json"))
        _atomic_write_json(run_dir/"card-drafts.json",drafts)
        return build(draft, **kwargs)

    builder.build = record_draft
    with phase("researcher"):
        result = await wf.services.task_researcher.ainvoke(request)
    _atomic_write_json(run_dir/"research-result.json",result.model_dump(mode="json"))
    allowed = {w.work_id for w in frozen.works.values()}
    if (any(r.work_id not in allowed for r in result.read_results)
            or any(e.work_id not in allowed for e in result.evidence)):
        raise ValueError("Researcher crossed the allowed material boundary")
    with phase("reviewer"):
        outcome = await adjudicate(wf,request,result,store_dir,summary_input_date,
                                   frozen.materials,run_dir,pool=pool)
    _atomic_write_json(run_dir/"adjudication.json",outcome)
    if _model_call_budget.get() is not guard:
        raise RuntimeError("Production workflow changed the experiment-wide dispatch ledger")
    status, reason = terminal_state(result,outcome)
    metrics = {"researcher_status":result.status.value,"steps_used":result.steps_used,
               "discovery_observed":frozen.discovered,"actual_n":len(selected_ids),
               "draft_cards":len(drafts[0]["cards"]) if drafts else None,
               "correction_draft_cards":sum(len(d["cards"]) for d in drafts[1:]),**outcome["metrics"]}
    return {"status":status,"stop_reason":reason,"metrics":metrics}
