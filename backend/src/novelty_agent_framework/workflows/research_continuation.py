"""Opt-in continuation of public, paired Researcher tool groups.

The runtime owns the trusted trajectory head, expiry, one-use grant and shared
transport budgets. This layer owns material access, task budgets and receipts.
No conversation payload is written to the business journal.
"""

from __future__ import annotations

from dataclasses import asdict

from backend.env import ChatMessage, ModelToolCall

from ..core.evidence_log import digest
from ..core.runtime_artifacts import current_runtime_artifacts
from ..core.standard_evidence import EvidenceLedger
from ..core.standard_loop import CallRecord, LoopState, validate_resume_state
from ..schemas import ResearcherToolObservation
from .research_recovery import ResearchJournal, _History, _budget, _pair


def _eligible(runtime, workflow, request):
    options = workflow.config.standard
    return (
        runtime is not None and runtime.public_resume_enabled
        and (runtime.paper_id, runtime.run_id) == (request.subject_paper_id, request.run_id)
        and options.status_mode == "off" and not options.compression.enabled and not options.todos_enabled
    )


def _deployment(workflow):
    """Fingerprint the public client configuration. Credentials do not enter a continuation."""
    client = workflow.model_client
    profile = getattr(client, "profile", None)
    if profile is None or getattr(client, "continuation_allowed", False) is not True:
        return None
    chat = profile.chat or {}
    if chat.get("history_rule") != "public" or chat.get("prefix_bound"):
        return None
    return digest({
        "provider": profile.provider, "endpoint": profile.base_url, "model": profile.model,
        "chat": chat, "context_window": profile.context_window,
        "context_admission": asdict(profile.context_admission),
        "supported_params": sorted(profile.supported_params), "defaults": profile.defaults,
        "options": asdict(workflow.config.model_options),
    })


def _message(message):
    if message.native_ref is not None or not (message.content is None or isinstance(message.content, str)):
        raise ValueError("only public textual message groups can be continued")
    return {
        "role": message.role, "content": message.content, "tool_call_id": message.tool_call_id,
        "tool_calls": [asdict(call) for call in message.tool_calls],
    }


def _record(row):
    return {
        "call": asdict(row.call), "arguments": row.arguments, "view": row.view,
        "observation": row.observation.model_dump(mode="json") if row.observation else None,
        "dispatched": row.dispatched, "version": row.version, "request_id": row.request_id,
    }


def _binding(session, deployment):
    return {"schema_version": 1, "invocation_id": session.invocation_id,
            "version": session.version, "deployment_sha256": deployment, "continuation_allowed": True}


def boundary_callback(workflow, session):
    runtime = current_runtime_artifacts()
    if not _eligible(runtime, workflow, session.request) or session.limits.timeout_seconds is not None:
        return None
    deployment = _deployment(workflow)
    if not deployment:
        return None

    def save(state):
        # The last call may have invalidated the deployment's token counter.
        if state.history_binding is None or _deployment(workflow) != deployment:
            return
        try:
            session.revalidate_history(state)
        except (PermissionError, ValueError):
            # The next request guard will stop the invocation. Never publish
            # a portable copy of a group whose authority has already changed.
            return
        # The manager may decline retention. The normal invocation continues.
        runtime.save_continuation({
            **_binding(session, deployment), "position": session.ledger.checkpoint,
            "history_binding": list(state.history_binding),
            "messages": [_message(m) for m in state.messages],
            "records": [_record(row) for row in state.records],
        })

    return save


def _restore_state(session, payload, history):
    try:
        messages = tuple(ChatMessage(
            role=m["role"], content=m["content"], tool_call_id=m["tool_call_id"],
            tool_calls=tuple(ModelToolCall(**call) for call in m["tool_calls"]),
        ) for m in payload["messages"])
        records = tuple(CallRecord(
            call=ModelToolCall(**r["call"]), arguments=r["arguments"], view=r["view"],
            observation=ResearcherToolObservation.model_validate(r["observation"]) if r["observation"] else None,
            dispatched=r["dispatched"], version=r["version"], request_id=r["request_id"],
        ) for r in payload["records"])
        state = LoopState(
            scope=session.request, limits=session.limits, messages=messages, records=records,
            turns_used=history.budget["turns"], tool_counts=history.budget["tools"],
            read_chars=history.budget["read_chars"], history_binding=tuple(payload["history_binding"]),
        )
    except (TypeError, KeyError, ValueError) as exc:
        raise ValueError("invalid public Researcher continuation") from exc
    if (history.phase != "tool.paired" or history.pending or history.closed or history.repaired
            or state.turns_used >= session.limits.max_turns or _budget(state) != history.budget
            or [_pair(row) for row in records] != history.pairs
            or [_message(m) for m in messages] != payload["messages"]
            or [_record(row) for row in records] != payload["records"]):
        raise ValueError("continuation differs from the last complete Researcher tool group")
    return state


def _restore_tools(session, state):
    skills = []
    for row in state.records:
        if not row.dispatched:
            continue
        if row.version != session.version or row.call.name not in session.registry.names:
            raise PermissionError("continued operation outside the current tool catalog")
        observation = row.observation
        if not observation.succeeded:
            continue
        if row.call.name == "load_skill":
            skills.append(observation)
        elif row.call.name == "web_search":
            session.web_records.update(r["source_record_id"] for r in observation.payload.get("source_records", ()))
    if skills:
        session.registry.get("load_skill").restore_visible(skills)


async def resume(workflow, request, invocation_id):
    from .standard_research import ResearchSession, drive_research

    request = request.model_copy(deep=True)
    runtime = current_runtime_artifacts()
    if runtime is None:
        raise ValueError("active continuation requires the approved original public single-task runtime")
    deployment = _deployment(workflow)
    if not deployment:
        raise ValueError("no portable public model deployment")
    task = request.research_task
    with runtime.invocation(invocation_id, point_id=task.novelty_point_id, task_id=task.task_id, attempt=task.attempt):
        if not _eligible(runtime, workflow, request):
            raise ValueError("active continuation requires the approved original public single-task runtime")
        payload = runtime.take_continuation(invocation_id=invocation_id)
        session = ResearchSession(workflow, request, invocation_id, readonly=True)
        binding = _binding(session, deployment)
        if any(payload.get(k) != v for k, v in binding.items()):
            raise ValueError("Researcher deployment, scope or contract changed")
        builder = workflow.evidence_builder
        options = dict(invocation_id=invocation_id, permission_version=session.version,
                       publication_cutoff_year=session.publication_cutoff_year)
        position, events = EvidenceLedger.read_progress(builder, request, **options)
        if position != payload.get("position"):
            raise ValueError("a later business operation invalidates the continuation")
        history = _History(session, events)
        state = _restore_state(session, payload, history)
        messages = session.messages()
        validate_resume_state(request, session.limits, state, messages=messages)
        history.restore_reader()
        _restore_tools(session, state)

        # Recheck every original, receipt and the exact authenticated head. The
        # resume event atomically claims this journal position before dispatch.
        session.ledger = EvidenceLedger.restore(
            builder, request, **options, reopen=session.reader.reopen, revalidate=session.reader.revalidate,
            _expected_checkpoint=position, _resume=True,
        )
        session.registry.get("submit_evidence").ledger = session.ledger
        session.reader.issue_spans = session.ledger.issue_spans
        session.journal = ResearchJournal(session, resumed=(state, history))
        return await drive_research(workflow, session, messages=messages, resume_state=state)
