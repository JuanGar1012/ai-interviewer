from __future__ import annotations

import json
import re
from typing import TypeVar

from pydantic import BaseModel, ValidationError

from app.schemas.interview import AlignmentFeedback, EvaluatorFeedback, RecruiterFeedback

ModelT = TypeVar("ModelT", bound=BaseModel)


def _extract_json_blob(raw_text: str) -> str:
    raw_text = raw_text.strip()
    if raw_text.startswith("{") and raw_text.endswith("}"):
        return raw_text

    match = re.search(r"\{.*\}", raw_text, re.DOTALL)
    if match:
        return match.group(0)
    raise ValueError("No JSON object detected in model response.")


def parse_model_json(raw_text: str, schema: type[ModelT], fallback: ModelT) -> ModelT:
    try:
        data = json.loads(_extract_json_blob(raw_text))
        return schema.model_validate(data)
    except (ValueError, ValidationError, json.JSONDecodeError):
        return fallback


def fallback_evaluator_feedback() -> EvaluatorFeedback:
    return EvaluatorFeedback(
        score_overall=4.0,
        score_technical_depth=4.0,
        score_clarity=4.5,
        score_relevance=4.5,
        score_seniority_signal=3.5,
        strengths=["The answer attempted to address the prompt."],
        weaknesses=["Structured evaluator output could not be parsed from the local model response."],
        follow_up_questions=["Can you answer again with a concrete example and clearer tradeoffs?"],
        improved_answer="I would restate the answer with explicit architecture choices, tradeoffs, and a concrete production example.",
        theme_tags=["fallback", "parsing"],
        malformed_output=True,
    )


def fallback_recruiter_feedback() -> RecruiterFeedback:
    return RecruiterFeedback(
        communication_score=4.5,
        confidence_score=4.0,
        hiring_signal="mixed",
        recruiter_summary="The answer has some relevant intent, but it needs a more executive, concise narrative.",
        communication_tips=[
            "Lead with the decision you made.",
            "Add one metric or outcome.",
            "State the tradeoff you chose and why.",
        ],
    )


def fallback_alignment_feedback() -> AlignmentFeedback:
    return AlignmentFeedback(
        fit_score=4.0,
        matched_requirements=[],
        missing_signals=["No reliable alignment output was produced from the local model."],
        answer_reframing="Tie the answer more directly to the target role, resume evidence, and measurable impact.",
    )

