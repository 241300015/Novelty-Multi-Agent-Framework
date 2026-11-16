import asyncio
import json

import pytest

from backend.env import ModelCallOptions
from novelty_agent_framework.agents.context_compressor import ContextCompressorAgent
from novelty_agent_framework.core.context_session import ContextSource
from novelty_agent_framework.core.indexed_memory import annotate_history, excerpts, resolve_indexed
from novelty_agent_framework.schemas.context_memory import ContextCompressionPolicy
from test_context_compression import Client, frame, session


def note(ref="r0", **updates):
    return {"source_notes": {ref: {"method": {"text": "原文记录的方法", "excerpt_refs": [ref + ":p0"]},
        "conditions": None, "results": None, "limitations": None, "unknowns": ["业务分析尚未完成"], **updates}},
        "next_information": ["检查剩余正文"]}


def test_partitions_preserve_all_text_and_annotate_without_duplicate_source():
    text = "A sentence.\n\n" + "数学 α \" " * 120 + " End."
    src = {"r0": ContextSource({"char_start": 19}, text, 2)}
    spans = excerpts(src)
    assert "".join(s[3] for s in spans.values()) == text
    assert all(text[start:end] == part and len(part) <= 360 for _, start, end, part in spans.values())
    history = [{"source_refs": ["r0"], "message": {"content": "Harness observation:\n" + json.dumps({"text": text})}}]
    annotated = annotate_history(history, src, spans)
    assert annotated != history and "[r0:p0]" in annotated[0]["message"]["content"]
    recovered = json.loads(annotated[0]["message"]["content"].split("\n", 1)[1])["text"]
    for key in spans:
        recovered = recovered.replace("[" + key + "]", "")
    assert recovered == text


def test_indexed_citations_are_source_bound_and_old_notes_cannot_be_overwritten():
    src = frame().sources
    value = resolve_indexed(json.dumps(note()), src, None)
    assert value.details["r0"][0].citations[0].quote == "original fact"
    with pytest.raises(ValueError, match="overwrite"):
        resolve_indexed(json.dumps(note()), src, value)
    with pytest.raises(ValueError, match="this source"):
        resolve_indexed(json.dumps(note(method={"text": "fake", "excerpt_refs": ["r1:p0"]})), src, None)
    with pytest.raises(ValueError):
        resolve_indexed(json.dumps(note(method=None)), src, None)


def test_indexed_session_preserves_previous_details_and_pending_body(tmp_path):
    async def run():
        s = session(tmp_path)
        s.policy = ContextCompressionPolicy(mode="manual", manual_turns=[2, 3])
        s.compressor = ContextCompressorAgent(Client([json.dumps(note()), json.dumps(note("r1"))]),
            memory_protocol="indexed", prompt_name="context_compressor/indexed")
        main = Client(["first", "second", "third"])
        opts = ModelCallOptions(max_tokens=4096)
        await s.complete(main, frame(), options=opts, turn=1)
        await s.complete(main, frame(True), options=opts, turn=2)
        before = s.memory.details["r0"].copy()
        assert "UNPROCESSED BODY" not in s.compressor.model_client.sent[0][0][1].content
        assert any(m.content == "UNPROCESSED BODY" for m in main.sent[-1][0])
        await s.complete(main, frame(True), options=opts, turn=3)
        assert s.memory.details["r0"] == before and set(s.memory.details) == {"r0", "r1"}
        assert s.compactions == 2
        schema = s.compressor.model_client.sent[-1][1].response_format["json_schema"]["schema"]
        assert schema["$defs"]["Fact_r1"]["properties"]["excerpt_refs"]["items"]["enum"] == ["r1:p0"]
        assert "Fact_r0" not in schema["$defs"]
        state_message = main.sent[-1][0][-2].content
        assert '"business_analysis": "not_certified"' in state_message
    asyncio.run(run())
