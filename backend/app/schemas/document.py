from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field


DocumentKind = Literal["resume", "job_description", "project_notes", "story_bank", "general_notes"]


class DocumentCreate(BaseModel):
    name: str
    kind: DocumentKind
    content: str = Field(min_length=20)
    source: str = "manual"
    metadata: dict[str, Any] = Field(default_factory=dict)


class DocumentResponse(BaseModel):
    id: int
    name: str
    kind: DocumentKind
    source: str
    status: str
    content_preview: str
    chunk_count: int
    created_at: datetime
    metadata: dict[str, Any] = Field(default_factory=dict)


class SearchRequest(BaseModel):
    query: str
    top_k: int = 5


class SearchResult(BaseModel):
    document_id: int
    document_name: str
    kind: str
    chunk_id: int
    score: float
    content: str

