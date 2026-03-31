from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    app_name: str
    environment: str
    timestamp: datetime


class ApiMessage(BaseModel):
    message: str


class TrendPoint(BaseModel):
    label: str
    score: float

