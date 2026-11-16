"""Continuation memory is model-authored data, never execution state or evidence."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator


class MemoryModel(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)


class MemoryCitation(MemoryModel):
    source_ref: str = Field(min_length=1)
    quote: str = Field(min_length=1, max_length=480)


class MemoryItem(MemoryModel):
    kind: Literal["fact", "judgment", "unknown"]
    text: str = Field(min_length=1, max_length=300)
    citations: list[MemoryCitation] = Field(max_length=3)

    @model_validator(mode="after")
    def facts_have_sources(self):
        if self.kind == "fact" and not self.citations:
            raise ValueError("facts require original-text citations")
        return self


class SourceMemoryNote(MemoryItem):
    text: str = Field(min_length=1, max_length=160)
    citations: list[MemoryCitation] = Field(max_length=1)


class ContinuationMemory(MemoryModel):
    source_notes: dict[str, SourceMemoryNote]
    details: dict[str, list[MemoryItem]] = Field(default_factory=dict)
    findings: list[MemoryItem] = Field(max_length=8)
    unresolved: list[MemoryItem] = Field(max_length=8)
    contradictions: list[MemoryItem] = Field(max_length=4)
    unprocessed: list[str]
    next_information: list[str]


class IndexedFact(MemoryModel):
    text: str = Field(min_length=1, max_length=200)
    excerpt_refs: list[str] = Field(min_length=1, max_length=2)


class IndexedSourceNote(MemoryModel):
    method: IndexedFact
    conditions: IndexedFact | None
    results: IndexedFact | None
    limitations: IndexedFact | None
    unknowns: list[str] = Field(max_length=4)


class IndexedMemory(MemoryModel):
    source_notes: dict[str, IndexedSourceNote]
    next_information: list[str] = Field(max_length=8)


class ContextCompressionPolicy(MemoryModel):
    mode: Literal["off", "manual", "auto"] = "off"
    manual_turns: list[int] = Field(default_factory=list)
    trigger_total_tokens: int = Field(default=21000, gt=0)
    target_memory_tokens: int = Field(default=6000, gt=0)
    safety_margin: int = Field(default=1024, ge=0)
    max_compactions: int = Field(default=6, gt=0)
    timeout_seconds: float = Field(default=180.0, gt=0)

    @model_validator(mode="after")
    def valid_turns(self):
        if any(type(turn) is not int or turn < 2 for turn in self.manual_turns):
            raise ValueError("manual boundaries must follow a successful main response")
        if self.mode == "manual" and not self.manual_turns:
            raise ValueError("manual compression requires explicit boundaries")
        return self
