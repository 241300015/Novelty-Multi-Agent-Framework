"""网页发现与受限浏览工具的稳定数据契约。"""

from __future__ import annotations

import ipaddress
import json
import re
from datetime import date, datetime
from enum import StrEnum
from typing import Annotated, Any, Literal

from pydantic import Field, StringConstraints, field_validator, model_validator

from .domain import NoveltyPoint, ResearchTask, StrictModel
from .references import NonEmptyStr


class WebSearchToolArguments(StrictModel):
    query: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=1500)]
    max_results: int = Field(default=5, ge=1, le=10)
    topic: Literal["general", "news"] = "general"
    time_range: Literal["day", "week", "month", "year"] | None = None
    start_date: date | None = None
    end_date: date | None = None
    include_domains: list[NonEmptyStr] = Field(default_factory=list, max_length=10)
    exclude_domains: list[NonEmptyStr] = Field(default_factory=list, max_length=10)
    route_id: NonEmptyStr | None = None

    @field_validator("include_domains", "exclude_domains")
    @classmethod
    def valid_domains(cls, values: list[str]) -> list[str]:
        normalized: list[str] = []
        for raw in values:
            try:
                host = raw.rstrip(".").encode("idna").decode("ascii").lower()
            except UnicodeError as exc:
                raise ValueError(f"invalid domain {raw!r}") from exc
            if (
                len(host) > 253
                or "://" in host
                or any(char in host for char in "/*:@[]")
                or not re.fullmatch(r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)*[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", host)
            ):
                raise ValueError(f"invalid domain {raw!r}")
            try:
                ipaddress.ip_address(host)
            except ValueError:
                pass
            else:
                raise ValueError("IP literals are not allowed in domain filters")
            if host not in normalized:
                normalized.append(host)
        return normalized

    @model_validator(mode="after")
    def valid_dates(self) -> WebSearchToolArguments:
        if (self.start_date is None) != (self.end_date is None):
            raise ValueError("start_date and end_date must be provided together")
        if self.start_date and self.start_date > self.end_date:
            raise ValueError("start_date must not be after end_date")
        if self.time_range and self.start_date:
            raise ValueError("time_range cannot be combined with explicit dates")
        if set(self.include_domains) & set(self.exclude_domains):
            raise ValueError("a domain cannot be both included and excluded")
        return self


class WebSearchRequest(StrictModel):
    subject_paper_id: NonEmptyStr
    run_id: NonEmptyStr
    novelty_point: NoveltyPoint
    research_task: ResearchTask
    arguments: WebSearchToolArguments

    @model_validator(mode="after")
    def valid_scope(self) -> WebSearchRequest:
        if self.research_task.novelty_point_id != self.novelty_point.point_id:
            raise ValueError("research task and novelty point do not match")
        return self


class WebSearchProviderRequest(StrictModel):
    query: NonEmptyStr
    max_results: int = Field(ge=1, le=10)
    topic: Literal["general", "news"] = "general"
    time_range: Literal["day", "week", "month", "year"] | None = None
    start_date: date | None = None
    end_date: date | None = None
    include_domains: list[NonEmptyStr] = Field(default_factory=list)
    exclude_domains: list[NonEmptyStr] = Field(default_factory=list)


class WebSearchProviderHit(StrictModel):
    title: NonEmptyStr
    url: NonEmptyStr
    snippet: str = ""
    raw_content: str | None = None
    score: float | None = None
    published_at: datetime | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)

    @field_validator("metadata")
    @classmethod
    def json_metadata(cls, value: dict[str, Any]) -> dict[str, Any]:
        try:
            json.dumps(value, allow_nan=False)
        except (TypeError, ValueError) as exc:
            raise ValueError("metadata must be JSON-compatible") from exc
        return value


class WebSearchProviderResponse(StrictModel):
    provider_id: NonEmptyStr
    request_id: str | None = None
    hits: list[WebSearchProviderHit] = Field(default_factory=list)
    elapsed_ms: int = Field(default=0, ge=0)
    metadata: dict[str, Any] = Field(default_factory=dict)

    @field_validator("metadata")
    @classmethod
    def json_metadata(cls, value: dict[str, Any]) -> dict[str, Any]:
        return WebSearchProviderHit.json_metadata(value)


class WaitForAction(StrictModel):
    action: Literal["wait_for"]
    selector: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=500)]
    timeout_ms: int = Field(default=5000, ge=1, le=5000)


class ClickAction(StrictModel):
    action: Literal["click"]
    selector: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=500)]


class ScrollAction(StrictModel):
    action: Literal["scroll"]
    screens: int = Field(default=1, ge=1, le=3)


BrowserAction = Annotated[WaitForAction | ClickAction | ScrollAction, Field(discriminator="action")]


class BrowserToolArguments(StrictModel):
    source_record_id: NonEmptyStr
    actions: list[BrowserAction] = Field(default_factory=list, max_length=5)


class BrowserAcquisitionRequest(StrictModel):
    subject_paper_id: NonEmptyStr
    run_id: NonEmptyStr
    novelty_point: NoveltyPoint
    research_task: ResearchTask
    arguments: BrowserToolArguments

    @model_validator(mode="after")
    def valid_scope(self) -> BrowserAcquisitionRequest:
        if self.research_task.novelty_point_id != self.novelty_point.point_id:
            raise ValueError("research task and novelty point do not match")
        return self


class BrowserStatus(StrEnum):
    SUCCEEDED = "succeeded"
    PARTIAL = "partial"
    REQUIRES_HUMAN = "requires_human"
    FAILED = "failed"


class BrowserActionLog(StrictModel):
    action: NonEmptyStr
    selector_summary: str | None = None
    elapsed_ms: int = Field(default=0, ge=0)
    succeeded: bool
    error: str | None = None


class BrowserClientRequest(StrictModel):
    url: NonEmptyStr
    actions: list[BrowserAction] = Field(default_factory=list, max_length=5)


class BrowserClientResponse(StrictModel):
    initial_url: NonEmptyStr
    final_url: NonEmptyStr
    status_code: int | None = None
    title: str = ""
    content_type: str = "text/html"
    status: BrowserStatus
    html: str = ""
    text: str = ""
    action_log: list[BrowserActionLog] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    elapsed_ms: int = Field(default=0, ge=0)


class BrowserAcquisitionResult(StrictModel):
    source_record_id: NonEmptyStr
    initial_url: NonEmptyStr
    final_url: NonEmptyStr
    status_code: int | None = None
    title: str = ""
    content_type: str = "text/html"
    status: BrowserStatus
    artifact_ids: list[NonEmptyStr] = Field(default_factory=list)
    action_log: list[BrowserActionLog] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    elapsed_ms: int = Field(default=0, ge=0)
