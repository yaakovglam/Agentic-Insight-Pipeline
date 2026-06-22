from datetime import datetime, timezone
from enum import StrEnum
from typing import Any
from uuid import uuid4

from pydantic import BaseModel, Field, HttpUrl


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


class Sentiment(StrEnum):
    positive = "positive"
    negative = "negative"
    neutral = "neutral"
    unknown = "unknown"


class RecommendedAction(StrEnum):
    ignore = "ignore"
    monitor = "monitor"
    investigate = "investigate"
    escalate = "escalate"


class FactCheckStatus(StrEnum):
    unverified = "unverified"
    partially_verified = "partially_verified"
    verified = "verified"
    contradicted = "contradicted"


class RawEvent(BaseModel):
    id: str = Field(default_factory=lambda: f"evt_{uuid4().hex}")
    source: str
    company: str | None = None
    text: str
    url: HttpUrl | None = None
    created_at: datetime = Field(default_factory=utc_now)
    metadata: dict[str, Any] = Field(default_factory=dict)


class CleanEvent(BaseModel):
    id: str
    source: str
    company: str | None = None
    text: str
    normalized_text: str
    url: HttpUrl | None = None
    created_at: datetime
    cleaned_at: datetime = Field(default_factory=utc_now)
    metadata: dict[str, Any] = Field(default_factory=dict)


class FactCheckResult(BaseModel):
    status: FactCheckStatus = FactCheckStatus.unverified
    confidence: float = Field(default=0.0, ge=0.0, le=1.0)
    sources: list[str] = Field(default_factory=list)
    notes: str | None = None


class AnalyzedInsight(BaseModel):
    event_id: str
    company: str | None = None
    sentiment: Sentiment = Sentiment.unknown
    severity: float = Field(default=0.0, ge=0.0, le=1.0)
    entities: list[str] = Field(default_factory=list)
    fact_check: FactCheckResult = Field(default_factory=FactCheckResult)
    summary: str
    recommended_action: RecommendedAction = RecommendedAction.monitor
    critical: bool = False
    created_at: datetime = Field(default_factory=utc_now)
    metadata: dict[str, Any] = Field(default_factory=dict)
