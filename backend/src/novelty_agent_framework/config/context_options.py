"""Optional per-invocation compression, separate from mandatory standard admission."""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, model_validator


class CompressionOptions(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True, frozen=True)

    enabled: bool = False
    high_water: float = Field(default=0.80, gt=0, le=1)
    target: float = Field(default=0.60, gt=0, lt=1)
    margin_tokens: int = Field(default=512, ge=0)
    input_limit: int | None = Field(default=None, ge=1)
    output_limit: int | None = Field(default=None, ge=1)
    keep_recent: int = Field(default=2, ge=1)
    item_chars: int = Field(default=16_000, ge=256)
    batch_chars: int = Field(default=48_000, ge=256)
    summary_tokens: int = Field(default=1024, ge=1)
    max_summary_calls: int = Field(default=2, ge=0)

    @model_validator(mode="after")
    def valid_thresholds(self):
        if self.target >= self.high_water:
            raise ValueError("compression.target must be below high_water")
        if self.item_chars > self.batch_chars:
            raise ValueError("compression.item_chars must fit within batch_chars")
        return self
