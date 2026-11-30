"""Prove final P2 runner through the production model client with in-process transport."""

from __future__ import annotations

import asyncio
from collections import Counter
from io import BytesIO
import json
import os
from pathlib import Path
import sqlite3
import tempfile
from types import SimpleNamespace
from unittest.mock import patch
import urllib.error
import urllib.request

import httpx

from . import frozen, ledger


async def verify_wire(*, unauthenticated=False):
    rows = [json.loads(line) for line in (frozen.EXP / "cells.jsonl").read_text().splitlines()]
    row = next(item for item in rows if (item["phase"], item["case_id"], item["strategy"],
               item["requested_K"], item["downstream_repeat"]) == ("P2", "dev-01", "A", 4, 1))
    run_id = row["physical_run_id"]
    researcher, reviewer = frozen._OfflineResearcher(), frozen._OfflineReviewer()
    counts = Counter()

    def replay(request, *, timeout):
        assert request.full_url == ledger.LUNA_ENDPOINT
        assert request.get_header("Authorization") == "Bearer offline-wire-fixture"
        if unauthenticated:
            raise urllib.error.HTTPError(request.full_url, 401, "Offline auth failure", {},
                                        BytesIO(b'{"error":{"code":"offline_fixture"}}'))
        wire = json.loads(request.data)
        schema = wire["response_format"]["json_schema"]
        opts = SimpleNamespace(response_format=wire["response_format"], tools=(), tool_choice="none")
        messages = [SimpleNamespace(**message) for message in wire["messages"]]
        role = ledger._ROLE.get()
        counts[f"{role}/{schema['name']}"] += 1
        service = researcher if role == "researcher" else reviewer
        text = asyncio.run(service.acomplete(messages, options=opts)).content
        if schema["schema"].get("required") == ["result"]:
            text = json.dumps({"result": json.loads(text)})
        receipt = {
            "id": "offline-example", "model": wire["model"],
            "usage": {"prompt_tokens": 20, "completion_tokens": 5, "total_tokens": 25},
            "choices": [{"message": {"content": text}}],
        }
        response = BytesIO(json.dumps(receipt).encode())
        response.status = 200
        response.headers = {"x-request-id": "offline-replay"}
        return response

    with tempfile.TemporaryDirectory(dir=frozen.ROOT / "outputs") as tmp:
        isolated = Path(tmp)
        row["raw_dir"] = str((isolated / run_id / "raw").relative_to(frozen.ROOT))
        (isolated / "cells.jsonl").write_text(json.dumps(row) + "\n", encoding="utf-8")
        with patch.object(frozen, "OUT", isolated), patch.object(frozen, "EXP", isolated), \
                patch.dict(os.environ, {"OPENAI_API_KEY": "offline-wire-fixture"}), \
                patch.object(urllib.request, "urlopen", replay), \
                patch.object(httpx.AsyncClient, "send", frozen._no_network), \
                patch.object(httpx.Client, "send", frozen._no_network), \
                ledger.run_budget(run_id, experiment_phase="P2", model="gpt-6-luna",
                                  max_calls=frozen.MAX_MODEL_CALLS, nominal_cells=[row["nominal_cell_id"]],
                                  private_root=isolated / "ledger"):
            outcome = await frozen.run_cell("dev-01", "A", 4, 1, "luna", run_id)
        with sqlite3.connect(isolated / "ledger" / "dispatch.sqlite3") as conn:
            calls = [json.loads(value) for value, in conn.execute("SELECT receipt FROM calls")]
        adopted = len(outcome["metrics"]["gate_accepted_adopted_work_ids"])
        if unauthenticated:
            assert outcome["status"] == "provider_failure", (outcome["status"], outcome["stop_reason"])
            assert not adopted and calls and all(call["http_status"] == 401 for call in calls)
        else:
            assert outcome["status"] == "completed" and adopted == 1
            assert len(calls) == sum(counts.values()) == 18
            assert all(call["transport_invoked"] and call["usage_state"] == "reported" for call in calls)
        return {"fixture_http_status": 401 if unauthenticated else 200,
                "physical_model_requests": 0, "simulated_wire_dispatches": len(calls),
                "outcome": outcome["status"], "stop_reason": outcome["stop_reason"],
                "gate_adopted_works": adopted, "schemas": dict(counts),
                "usage_states": dict(Counter(call["usage_state"] for call in calls))}


if __name__ == "__main__":
    print(json.dumps([asyncio.run(verify_wire()), asyncio.run(verify_wire(unauthenticated=True))],
                     ensure_ascii=False, indent=2, sort_keys=True))
