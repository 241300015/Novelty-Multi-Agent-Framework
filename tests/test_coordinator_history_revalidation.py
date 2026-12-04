"""A previously successful supplement read can lose its grant before reuse."""
from pathlib import Path

import pytest

from novelty_agent_framework.core import coordinator_standard
from novelty_agent_framework.schemas.failures import FailureCode as C
from novelty_agent_framework.tools.coordinator_reader import CoordinatorReaderTool
from test_standard_coordinator import NativeClient, _plan, _read, _run


@pytest.mark.parametrize("change", ["content", "escape", "removed", "rebound", "eof", "unchanged"])
def test_supplement_rechecks_successful_reads_without_dispatch(tmp_path, monkeypatch, change):
    monkeypatch.chdir(tmp_path)
    receipts = []
    invoke = CoordinatorReaderTool.ainvoke
    original = coordinator_standard.verify_read

    async def counted(tool, arguments, *, scope):
        result = await invoke(tool, arguments, scope=scope)
        receipts.append(result.payload["read_result"]["read_id"])
        return result

    def verified(state, name, args, observation):
        result = original(state, name, args, observation)
        ref = next(m for m in state.scope.material_index if m.material_id == args.material_id)
        if change in {"content", "eof"}:
            (Path("outputs") / ref.path).write_text("changed", encoding="utf-8")
        elif change == "escape":
            path = Path("outputs") / ref.path
            outside = tmp_path / "outside.json"
            path.rename(outside)
            path.symlink_to(outside)
        elif change == "removed":
            state.scope.material_index.remove(ref)
        elif change == "rebound":
            ref.json_pointer = "/full_text"
        return result

    monkeypatch.setattr(CoordinatorReaderTool, "ainvoke", counted)
    monkeypatch.setattr(coordinator_standard, "verify_read", verified)
    client = NativeClient([_read(char_start=10**6 if change == "eof" else 0, max_chars=3)], _plan())
    result, (audit,) = _run(client)
    assert len(receipts) == audit["tool_calls_used"] == 1
    assert audit["trace"][0]["read_result"]["read_id"] == receipts[0]
    assert audit["read_chars"] == (0 if change == "eof" else 3)
    if change == "unchanged":
        assert len(client.calls) == 2 and result["research_tasks"]
    else:
        assert len(client.calls) == 1 and not result["research_tasks"]
        assert audit["failure_code"] == C.READER_VERIFICATION_FAILED.value
