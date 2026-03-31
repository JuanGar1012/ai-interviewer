from __future__ import annotations

from pathlib import Path

from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.schemas.document import DocumentCreate
from app.schemas.interview import StartInterviewRequest, SubmitAnswerRequest
from app.services.document_service import DocumentService
from app.services.interview_orchestrator import InterviewOrchestrator


class SeedService:
    def __init__(self, document_service: DocumentService, orchestrator: InterviewOrchestrator) -> None:
        self.document_service = document_service
        self.orchestrator = orchestrator

    async def seed_if_needed(self, db: Session) -> None:
        settings = get_settings()
        if not settings.allow_demo_seed:
            return

        from app.models.entities import DocumentEntity, SessionEntity

        if db.query(DocumentEntity).count() == 0:
            seed_dir = Path(__file__).resolve().parents[2] / "data"
            samples = [
                ("sample_resume.md", "resume", "Sample Resume"),
                ("sample_job_description.md", "job_description", "Target AI Engineer JD"),
                ("sample_project_notes.md", "project_notes", "Agentic AI Project Notes"),
            ]
            for filename, kind, name in samples:
                content = (seed_dir / filename).read_text(encoding="utf-8")
                self.document_service.create_document(
                    db,
                    DocumentCreate(name=name, kind=kind, content=content, source="seed"),
                )

        if db.query(SessionEntity).count() == 0:
            initial = await self.orchestrator.start_interview(
                db,
                StartInterviewRequest(
                    mode="quick_mock",
                    role_track="ai_engineer",
                    difficulty="standard",
                    title="Seed AI Engineer Mock",
                    candidate_focus="Focus on production LLM systems, retrieval, and evaluation.",
                ),
            )
            await self.orchestrator.submit_answer(
                db,
                initial.session_id,
                SubmitAnswerRequest(
                    answer=(
                        "I usually start by splitting the AI system into retrieval, orchestration, and evaluation layers. "
                        "In production I care about latency budgets, prompt versioning, offline evals, and fallbacks when structured output parsing fails."
                    )
                ),
            )

