"""Verify money, stage and wire admission offline via the formal ModelClient."""
import argparse
import hashlib
import io
import json
import tempfile
from pathlib import Path
from urllib.error import URLError
from unittest.mock import patch

from backend.env.model_client import (
    ChatMessage, ModelCallBudgetExceeded, ModelCallOptions, ModelClientError,
    ModelProfile, OpenAICompatibleChatClient,
)
from scripts.evidence_loss import budget
from scripts.return_count import budget as accounting


class FakeResponse(io.BytesIO):
    status = 200
    headers = {"x-request-id":"offline-test"}


def _client():
    profile = ModelProfile(
        alias="test-luna", model=accounting.MODEL, base_url="https://api.openai.com/v1", api_key="offline-test",
        supported_params=frozenset({"reasoning_effort","service_tier"}),
        defaults={"reasoning_effort":"none","service_tier":"default"},
    )
    return OpenAICompatibleChatClient(profile, fallback_profiles=())


def _event(root, run, step="draft", *, text="测试", stage="terminal"):
    with budget.run_budget(root, run, [run], 1, stage=stage), budget.model_step(step):
        return _client().complete([ChatMessage("user",text)],options=ModelCallOptions(max_tokens=4096))


def _blocked(function, reason):
    try:
        function()
    except (ModelCallBudgetExceeded, ValueError) as exc:
        if reason not in str(exc):
            raise
    else:
        raise AssertionError(f"{reason} did not prevent dispatch")


def verify():
    usage = {"prompt_tokens":100,"completion_tokens":20,"prompt_tokens_details":{"cached_tokens":40,"cache_write_tokens":50},
             "completion_tokens_details":{"reasoning_tokens":10}}
    body = {"id":"offline","model":accounting.MODEL,"service_tier":"default","usage":usage,
            "choices":[{"message":{"content":"{}"},"finish_reason":"stop"}]}
    requests = []
    def fake(req, **options):
        requests.append(req.data)
        return FakeResponse(json.dumps(body).encode())
    with tempfile.TemporaryDirectory() as temporary, patch("urllib.request.urlopen", side_effect=fake):
        root = Path(temporary)
        assert budget.initialize(root)["user_cap"] in {"absent"} or budget.existing_cap()[0] is not None
        _blocked(lambda:_event(root,"approval-missing",stage="task"),"No positive")
        _blocked(lambda:_event(root,"checkpoint-missing",stage="reviewer_recovery"),"checkpoint")
        for i in range(12):
            run = f"offline-{i}"
            for step in budget.TERMINAL_STEPS:
                _event(root,run,step)
        _blocked(lambda:_event(root,"extra","draft"),"stage_call_cap")
        rows=accounting.load_rows(root)
        sent=[row for row in rows if row["transport_invoked"]]
        assert len(requests)==len(sent)==36 and len(rows)==37
        assert next(row for row in rows if row["stop_reason"] is not None and not row["transport_invoked"])["actual_bill"] is None
        assert all(row["request_hash"]==hashlib.sha256(data).hexdigest() for row,data in zip(sent,requests,strict=True))
        assert all(row["usage_estimated_charge"]==0.00012708 and row["reasoning_tokens"]==10 for row in sent)
        assert all(row["cache_write_input_tokens"]==50 for row in sent)
        assert round(budget.totals(root)["known_charge"],8)==0.00457488
    opened=[]
    def failed(req, **options):
        opened.append(req.data)
        raise URLError("Offline simulated SSL EOF")
    with tempfile.TemporaryDirectory() as temporary, patch("urllib.request.urlopen", side_effect=failed):
        root=Path(temporary)
        for run in ("net-1","net-2"):
            try:
                _event(root,run)
            except ModelClientError as exc:
                assert exc.failure_reason=="model.transport"
            else:
                raise AssertionError("Expected transport error")
        _blocked(lambda:_event(root,"net-3"),"consecutive_transport_failure_stop")
        out=budget.totals(root)
        assert len(opened)==out["dispatched"]==out["unknown_charge_calls"]==2
        assert out["reserved_charge"]>0 and out["known_charge"]==0
        assert out["not_dispatched"]==1
    return {"remote_requests":0,"logical_and_physical_terminal_call_cap_verified":36,
            "exact_wire_hash_verified":True,"cached_read_write_cost_verified":True,
            "same_transport_outage_stopped_after":2,"unknown_failed_calls_reserved":2,
            "unauthorized_task_and_recovery_blocked":True}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record",type=Path)
    opts=parser.parse_args()
    data=verify()
    if opts.record:
        accounting.save(opts.record,data)
    print(json.dumps(data))
