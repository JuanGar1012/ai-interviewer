from __future__ import annotations

from datetime import datetime
from typing import Any

from sqlalchemy import DateTime, Float, ForeignKey, Integer, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.db import Base


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )


class SessionEntity(TimestampMixin, Base):
    __tablename__ = "sessions"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(255))
    mode: Mapped[str] = mapped_column(String(80), index=True)
    role_track: Mapped[str] = mapped_column(String(80), index=True)
    difficulty: Mapped[str] = mapped_column(String(40), default="standard")
    status: Mapped[str] = mapped_column(String(40), default="active")
    context_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    readiness_label: Mapped[str | None] = mapped_column(String(40), nullable=True)
    score_overall: Mapped[float | None] = mapped_column(Float, nullable=True)
    avg_technical_depth: Mapped[float | None] = mapped_column(Float, nullable=True)
    avg_clarity: Mapped[float | None] = mapped_column(Float, nullable=True)
    avg_relevance: Mapped[float | None] = mapped_column(Float, nullable=True)
    avg_seniority_signal: Mapped[float | None] = mapped_column(Float, nullable=True)
    metadata_json: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)

    turns: Mapped[list["InterviewTurnEntity"]] = relationship(
        back_populates="session",
        cascade="all, delete-orphan",
        order_by="InterviewTurnEntity.question_index",
    )


class InterviewTurnEntity(TimestampMixin, Base):
    __tablename__ = "interview_turns"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    session_id: Mapped[int] = mapped_column(ForeignKey("sessions.id"), index=True)
    question_index: Mapped[int] = mapped_column(Integer)
    category: Mapped[str] = mapped_column(String(80))
    question: Mapped[str] = mapped_column(Text)
    answer: Mapped[str | None] = mapped_column(Text, nullable=True)
    interviewer_notes: Mapped[str | None] = mapped_column(Text, nullable=True)
    score_overall: Mapped[float | None] = mapped_column(Float, nullable=True)
    score_technical_depth: Mapped[float | None] = mapped_column(Float, nullable=True)
    score_clarity: Mapped[float | None] = mapped_column(Float, nullable=True)
    score_relevance: Mapped[float | None] = mapped_column(Float, nullable=True)
    score_seniority_signal: Mapped[float | None] = mapped_column(Float, nullable=True)
    evaluation_json: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)
    recruiter_feedback_json: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)
    alignment_feedback_json: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)
    metadata_json: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)

    session: Mapped["SessionEntity"] = relationship(back_populates="turns")


class DocumentEntity(TimestampMixin, Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    kind: Mapped[str] = mapped_column(String(80), index=True)
    source: Mapped[str] = mapped_column(String(80), default="upload")
    status: Mapped[str] = mapped_column(String(40), default="indexed")
    content: Mapped[str] = mapped_column(Text)
    metadata_json: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)

    chunks: Mapped[list["DocumentChunkEntity"]] = relationship(
        back_populates="document",
        cascade="all, delete-orphan",
        order_by="DocumentChunkEntity.chunk_index",
    )


class DocumentChunkEntity(Base):
    __tablename__ = "document_chunks"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    document_id: Mapped[int] = mapped_column(ForeignKey("documents.id"), index=True)
    chunk_index: Mapped[int] = mapped_column(Integer)
    content: Mapped[str] = mapped_column(Text)
    metadata_json: Mapped[dict[str, Any] | None] = mapped_column(JSON, nullable=True)

    document: Mapped["DocumentEntity"] = relationship(back_populates="chunks")

