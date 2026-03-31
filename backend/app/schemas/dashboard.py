from __future__ import annotations

from pydantic import BaseModel, Field

from app.schemas.common import TrendPoint


class KPIBlock(BaseModel):
    label: str
    value: str
    delta: str | None = None


class DashboardTheme(BaseModel):
    label: str
    count: int


class DashboardResponse(BaseModel):
    kpis: list[KPIBlock] = Field(default_factory=list)
    score_trend: list[TrendPoint] = Field(default_factory=list)
    weakness_themes: list[DashboardTheme] = Field(default_factory=list)
    strength_themes: list[DashboardTheme] = Field(default_factory=list)
    category_breakdown: list[DashboardTheme] = Field(default_factory=list)
    readiness_indicator: str = "Building"

