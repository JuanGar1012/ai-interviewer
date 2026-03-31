from __future__ import annotations

from dataclasses import dataclass

from app.evaluation.parser import (
    fallback_alignment_feedback,
    fallback_evaluator_feedback,
    fallback_recruiter_feedback,
    parse_model_json,
)
from app.prompts.alignment import alignment_system_prompt, alignment_user_prompt
from app.prompts.evaluator import evaluator_system_prompt, evaluator_user_prompt
from app.prompts.recruiter import recruiter_system_prompt, recruiter_user_prompt
from app.schemas.interview import AlignmentFeedback, EvaluatorFeedback, RecruiterFeedback
from app.services.ollama import OllamaService


@dataclass
class EvaluationBundle:
    evaluator: EvaluatorFeedback
    recruiter: RecruiterFeedback
    alignment: AlignmentFeedback | None


class EvaluationPipeline:
    def __init__(self, ollama_service: OllamaService) -> None:
        self.ollama_service = ollama_service

    async def evaluate(
        self,
        *,
        question: str,
        answer: str,
        role_track: str,
        retrieved_context: str,
        evaluator_model: str,
        recruiter_model: str,
        alignment_model: str,
        include_alignment: bool,
    ) -> EvaluationBundle:
        evaluator_raw = await self.ollama_service.chat(
            model=evaluator_model,
            system_prompt=evaluator_system_prompt(),
            user_prompt=evaluator_user_prompt(question, answer, role_track, retrieved_context),
            temperature=0.2,
            response_format="json",
        )
        recruiter_raw = await self.ollama_service.chat(
            model=recruiter_model,
            system_prompt=recruiter_system_prompt(),
            user_prompt=recruiter_user_prompt(question, answer, role_track),
            temperature=0.3,
            response_format="json",
        )

        alignment_feedback: AlignmentFeedback | None = None
        if include_alignment:
            alignment_raw = await self.ollama_service.chat(
                model=alignment_model,
                system_prompt=alignment_system_prompt(),
                user_prompt=alignment_user_prompt(question, answer, retrieved_context),
                temperature=0.2,
                response_format="json",
            )
            alignment_feedback = parse_model_json(
                alignment_raw,
                AlignmentFeedback,
                fallback_alignment_feedback(),
            )

        return EvaluationBundle(
            evaluator=parse_model_json(
                evaluator_raw,
                EvaluatorFeedback,
                fallback_evaluator_feedback(),
            ),
            recruiter=parse_model_json(
                recruiter_raw,
                RecruiterFeedback,
                fallback_recruiter_feedback(),
            ),
            alignment=alignment_feedback,
        )

