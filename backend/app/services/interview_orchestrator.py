from __future__ import annotations

from statistics import mean

from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.evaluation.pipeline import EvaluationPipeline
from app.models.entities import InterviewTurnEntity, SessionEntity
from app.prompts.interviewer import interviewer_system_prompt, interviewer_user_prompt
from app.retrieval.pipeline import RetrievalPipeline
from app.schemas.interview import (
    InterviewQuestionResponse,
    InterviewSessionDetail,
    InterviewSessionSummary,
    StartInterviewRequest,
    SubmitAnswerRequest,
    SubmitAnswerResponse,
)
from app.storage.repositories import SessionRepository
from app.services.ollama import OllamaService


class InterviewOrchestrator:
    def __init__(
        self,
        ollama_service: OllamaService,
        evaluation_pipeline: EvaluationPipeline,
        retrieval_pipeline: RetrievalPipeline,
    ) -> None:
        self.ollama_service = ollama_service
        self.evaluation_pipeline = evaluation_pipeline
        self.retrieval_pipeline = retrieval_pipeline

    async def start_interview(self, db: Session, payload: StartInterviewRequest) -> InterviewQuestionResponse:
        title = payload.title or f"{payload.role_track.replace('_', ' ').title()} {payload.mode.replace('_', ' ').title()}"
        session = SessionRepository(db).create_session(
            SessionEntity(
                title=title,
                mode=payload.mode,
                role_track=payload.role_track,
                difficulty=payload.difficulty,
                context_summary=payload.candidate_focus,
                metadata_json={"target_documents": payload.target_documents},
            )
        )
        turn = await self._generate_question(db, session)
        return self._turn_to_question_response(session.id, turn)

    async def submit_answer(
        self,
        db: Session,
        session_id: int,
        payload: SubmitAnswerRequest,
    ) -> SubmitAnswerResponse:
        repository = SessionRepository(db)
        session = repository.get_session(session_id)
        if session is None or not session.turns:
            raise ValueError("Session not found or has no active question.")

        turn = session.turns[-1]
        turn.answer = payload.answer

        retrieved = self.retrieval_pipeline.search(
            query=f"{turn.question}\n{payload.answer}",
            db=db,
            top_k=get_settings().retrieval_top_k,
        )
        combined_context = self.retrieval_pipeline.combine_context(retrieved)

        settings = get_settings()
        bundle = await self.evaluation_pipeline.evaluate(
            question=turn.question,
            answer=payload.answer,
            role_track=session.role_track,
            retrieved_context=combined_context,
            evaluator_model=settings.ollama_evaluator_model,
            recruiter_model=settings.ollama_recruiter_model,
            alignment_model=settings.ollama_alignment_model,
            include_alignment=payload.use_alignment_context,
        )

        turn.score_overall = bundle.evaluator.score_overall
        turn.score_technical_depth = bundle.evaluator.score_technical_depth
        turn.score_clarity = bundle.evaluator.score_clarity
        turn.score_relevance = bundle.evaluator.score_relevance
        turn.score_seniority_signal = bundle.evaluator.score_seniority_signal
        turn.evaluation_json = bundle.evaluator.model_dump()
        turn.recruiter_feedback_json = bundle.recruiter.model_dump()
        turn.alignment_feedback_json = bundle.alignment.model_dump() if bundle.alignment else None

        scored_turns = [item for item in session.turns if item.score_overall is not None]
        session.score_overall = mean([item.score_overall or 0 for item in scored_turns])
        session.avg_technical_depth = mean([item.score_technical_depth or 0 for item in scored_turns])
        session.avg_clarity = mean([item.score_clarity or 0 for item in scored_turns])
        session.avg_relevance = mean([item.score_relevance or 0 for item in scored_turns])
        session.avg_seniority_signal = mean([item.score_seniority_signal or 0 for item in scored_turns])
        session.readiness_label = self._readiness_label(session.score_overall or 0)
        repository.save()

        next_question = None
        if len(scored_turns) < self._target_turn_count(session.mode):
            next_turn = await self._generate_question(db, session)
            next_question = self._turn_to_question_response(session.id, next_turn)
        else:
            session.status = "completed"
            session.summary = self._build_session_summary(session)
            repository.save()

        session_detail = self._to_detail(repository.get_session(session_id))
        return SubmitAnswerResponse(
            session=session_detail,
            evaluation=bundle.evaluator,
            recruiter_feedback=bundle.recruiter,
            alignment_feedback=bundle.alignment,
            next_question=next_question,
        )

    def list_sessions(self, db: Session) -> list[InterviewSessionSummary]:
        return [self._to_summary(session) for session in SessionRepository(db).list_sessions()]

    def get_session(self, db: Session, session_id: int) -> InterviewSessionDetail | None:
        session = SessionRepository(db).get_session(session_id)
        return self._to_detail(session) if session else None

    async def _generate_question(self, db: Session, session: SessionEntity) -> InterviewTurnEntity:
        question_index = len(session.turns) + 1
        retrieved = self.retrieval_pipeline.search(
            query=f"{session.role_track} {session.mode} interview focus {session.context_summary or ''}",
            db=db,
            top_k=get_settings().retrieval_top_k,
        )
        combined_context = self.retrieval_pipeline.combine_context(retrieved)
        prior_turns = "\n".join(
            f"Q{turn.question_index}: {turn.question}\nA: {turn.answer or '[pending]'}"
            for turn in session.turns[-3:]
        )

        raw = await self.ollama_service.chat(
            model=get_settings().ollama_interviewer_model,
            system_prompt=interviewer_system_prompt(session.role_track, session.mode, session.difficulty),
            user_prompt=interviewer_user_prompt(
                session_title=session.title,
                role_track=session.role_track,
                mode=session.mode,
                question_index=question_index,
                context_summary=session.context_summary,
                retrieved_context=combined_context,
                prior_turns=prior_turns,
            ),
            temperature=0.5,
        )
        category, question, notes = self._parse_question_block(raw, session)
        turn = SessionRepository(db).add_turn(
            InterviewTurnEntity(
                session_id=session.id,
                question_index=question_index,
                category=category,
                question=question,
                interviewer_notes=notes,
            )
        )
        return turn

    @staticmethod
    def _parse_question_block(raw: str, session: SessionEntity) -> tuple[str, str, str]:
        category = session.role_track.replace("_", " ")
        question = raw.strip() or "Tell me about a production AI system you built and the hardest tradeoff you had to make."
        notes = "A strong answer should balance architecture, tradeoffs, and measurable impact."
        for line in raw.splitlines():
            if line.lower().startswith("category:"):
                category = line.split(":", 1)[1].strip() or category
            elif line.lower().startswith("question:"):
                question = line.split(":", 1)[1].strip() or question
            elif line.lower().startswith("notes:"):
                notes = line.split(":", 1)[1].strip() or notes
        return category, question, notes

    @staticmethod
    def _turn_to_question_response(session_id: int, turn: InterviewTurnEntity) -> InterviewQuestionResponse:
        return InterviewQuestionResponse(
            session_id=session_id,
            turn_id=turn.id,
            question_index=turn.question_index,
            category=turn.category,
            question=turn.question,
            interviewer_notes=turn.interviewer_notes,
        )

    def _to_summary(self, session: SessionEntity) -> InterviewSessionSummary:
        return InterviewSessionSummary(
            id=session.id,
            title=session.title,
            mode=session.mode,
            role_track=session.role_track,
            difficulty=session.difficulty,
            status=session.status,
            score_overall=session.score_overall,
            readiness_label=session.readiness_label,
            created_at=session.created_at,
            updated_at=session.updated_at,
            turn_count=len(session.turns),
        )

    def _to_detail(self, session: SessionEntity | None) -> InterviewSessionDetail:
        assert session is not None
        return InterviewSessionDetail(
            **self._to_summary(session).model_dump(),
            summary=session.summary,
            context_summary=session.context_summary,
            metadata=session.metadata_json or {},
            turns=[
                {
                    "id": turn.id,
                    "question_index": turn.question_index,
                    "category": turn.category,
                    "question": turn.question,
                    "answer": turn.answer,
                    "interviewer_notes": turn.interviewer_notes,
                    "evaluation": turn.evaluation_json,
                    "recruiter_feedback": turn.recruiter_feedback_json,
                    "alignment_feedback": turn.alignment_feedback_json,
                    "created_at": turn.created_at,
                }
                for turn in session.turns
            ],
        )

    @staticmethod
    def _target_turn_count(mode: str) -> int:
        return {
            "quick_mock": 3,
            "full_session": 6,
            "behavioral": 4,
            "system_design": 4,
            "resume_based": 4,
            "job_based": 4,
        }.get(mode, 3)

    @staticmethod
    def _readiness_label(score: float) -> str:
        if score >= 8:
            return "Strong signal"
        if score >= 6.5:
            return "Near ready"
        if score >= 5:
            return "Developing"
        return "Needs depth"

    @staticmethod
    def _build_session_summary(session: SessionEntity) -> str:
        return (
            f"{session.title} finished with an average score of {session.score_overall or 0:.1f}/10. "
            f"Top readiness label: {session.readiness_label or 'Developing'}."
        )

