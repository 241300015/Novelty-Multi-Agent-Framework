"""Validated settings for the optional Harness decision status."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, field_validator

StatusField = Literal["progress", "search", "evidence", "semantics"]
StatusMode = Literal["off", "status_only", "status_and_protocol"]


class HarnessStatusConfig(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)

    mode: StatusMode = "status_and_protocol"
    planner_fields: tuple[StatusField, ...] = ("progress", "search")
    researcher_fields: tuple[StatusField, ...] = ("progress", "search", "evidence")

    @field_validator("planner_fields", "researcher_fields")
    @classmethod
    def unique_fields(cls, fields: tuple[StatusField, ...]) -> tuple[StatusField, ...]:
        if len(fields) != len(set(fields)):
            raise ValueError("status fields must be unique")
        return fields

    @property
    def enabled(self) -> bool:
        return self.mode != "off"
