"""A tool-free peer role. The runtime owns all history, sources and state."""
import json
from dataclasses import replace
from pathlib import Path

from backend.env import ChatMessage, ModelCallOptions, PromptLibrary

from ..schemas.context_memory import ContinuationMemory, IndexedMemory
from ..response_language import with_chinese_explanations


class ContextCompressorAgent:
    def __init__(self, model_client, *, prompts=None, prompt_name="context_compressor/continue",
                 options=None, memory_protocol="quotes"):
        self.memory_protocol = memory_protocol
        self.model_client = model_client
        self.prompts = prompts or PromptLibrary(Path(__file__).resolve().parents[1] / "prompts")
        self.prompt_name = prompt_name
        self.options = options or ModelCallOptions(temperature=0.0, max_tokens=4096,
                                                   timeout_seconds=180)

    def prepare(self, *, task, history, state, sources, previous_memory, target_tokens, excerpt_ids=None):
        indexed = self.memory_protocol == "indexed"
        schema = (IndexedMemory if indexed else ContinuationMemory).model_json_schema()
        refs = list(sources)
        ref_schema = ({"type": "string", "enum": refs} if refs else {"type": "string"})
        if not indexed:
            schema["$defs"]["MemoryCitation"]["properties"]["source_ref"] = ref_schema
        schema["properties"]["source_notes"] = {"type": "object", "additionalProperties": False,
            "properties": {ref: {"$ref": "#/$defs/IndexedSourceNote" if indexed else "#/$defs/SourceMemoryNote"} for ref in refs}, "required": refs}
        if indexed:
            for ref in refs:
                fact = json.loads(json.dumps(schema["$defs"]["IndexedFact"]))
                fact["properties"]["excerpt_refs"]["items"] = {"type": "string", "enum": excerpt_ids[ref]}
                schema["$defs"][f"Fact_{ref}"] = fact
                schema["$defs"][f"Note_{ref}"] = json.loads(json.dumps(
                    schema["$defs"]["IndexedSourceNote"]).replace("#/$defs/IndexedFact", f"#/$defs/Fact_{ref}"))
                schema["properties"]["source_notes"]["properties"][ref] = {"$ref": f"#/$defs/Note_{ref}"}
        rendered = self.prompts.render(self.prompt_name, input_json=json.dumps({
            "task_and_constraints": task, "complete_history_segment": history,
            "trusted_current_state": state, "source_index": sources,
            "previous_memory": previous_memory,
            "target_memory_tokens": min(target_tokens, (self.options.max_tokens or target_tokens) - 512),
        }, ensure_ascii=False))
        return [ChatMessage(role="system", content=with_chinese_explanations(rendered.system)),
                ChatMessage(role="user", content=rendered.user)], replace(
            self.options, tools=(), tool_choice="none", response_format={
                "type": "json_schema", "json_schema": {
                    "name": "continuation_memory", "strict": True, "schema": schema}})

    async def compress(self, messages, *, options):
        # Deliberately invokes the unified client directly, never a context session.
        response = await self.model_client.acomplete(messages, options=options)
        if response.tool_calls:
            raise ValueError("compressor attempted a tool call")
        return response
