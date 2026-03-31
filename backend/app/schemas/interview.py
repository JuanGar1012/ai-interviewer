from __future__ import annotations

from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field, field_validator


InterviewMode = Literal[
    "quick_mock",
    "full_session",
    "behavioral",
    "system_design",
    "resume_based",
    "job_based",
]
RoleTrack = Literal[
    "ai_engineer",
    "generative_ai",
    "agentic_ai",
    "backend_system_design",
    "behavioral",
]


class StartInterviewRequest(BaseModel):
    title: str | None = None
    mode: InterviewMode
    role_track: RoleTrack
    difficulty: Literal["warmup", "standard", "hard"] = "standard"
    include_document_context: bool = True
    target_documents: list[int] = Field(default_factory=list)
    candidate_focus: str | None = None


class SubmitAnswerRequest(BaseModel):
    answer: str = Field(min_length=10)
    use_alignment_context: bool = True


class EvaluatorFeedback(BaseModel):
    score_overall: float = Field(ge=0, le=10)
    score_technical_depth: float = Field(ge=0, le=10)
    score_clarity: float = Field(ge=0, le=10)
    score_relevance: float = Field(ge=0, le=10)
    score_seniority_signal: float = Field(ge=0, le=10)
    strengths: list[str] = Field(default_factory=list)
    weaknesses: list[str] = Field(default_factory=list)
    follow_up_questions: list[str] = Field(default_factory=list)
    improved_answer: str
    theme_tags: list[str] = Field(default_factory=list)
    malformed_output: bool = False

    @field_validator("strengths", "weaknesses", "follow_up_questions", "theme_tags")
    @classmethod
    def trim_list(cls, value: list[str]) -> list[str]:
        return [item.strip() for item in value if item and item.strip()]


class RecruiterFeedback(BaseModel):
    communication_score: float = Field(ge=0, le=10)
    confidence_score: float = Field(ge=0, le=10)
    hiring_signal: Literal["weak", "mixed", "strong"]
    recruiter_summary: str
    communication_tips: list[str] = Field(default_factory=list)


class AlignmentFeedback(BaseModel):
    fit_score: float = Field(ge=0, le=10)
    matched_requirements: list[str] = Field(default_factory=list)
    missing_signals: list[str] = Field(default_factory=list)
    answer_reframing: str


class InterviewQuestionResponse(BaseModel):
    session_id: int
    turn_id: int
    question_index: int
    category: str
    question: str
    interviewer_notes: str | None = None


class InterviewTurnDetail(BaseModel):
    id: int
    question_index: int
    category: str
    question: str
    answer: str | None = None
    interviewer_notes: str | None = None
    evaluation: EvaluatorFeedback | None = None
    recruiter_feedback: RecruiterFeedback | None = None
    alignment_feedback: AlignmentFeedback | None = None
    created_at: datetime


class InterviewSessionSummary(BaseModel):
    id: int
    title: str
    mode: InterviewMode
    role_track: RoleTrack
    difficulty: str
    status: str
    score_overall: float | None = None
    readiness_label: str | None = None
    created_at: datetime
    updated_at: datetime
    turn_count: int


class InterviewSessionDetail(InterviewSessionSummary):
    summary: str | None = None
    context_summary: str | None = None
    metadata: dict[str, Any] = Field(default_factory=dict)
    turns: list[InterviewTurnDetail] = Field(default_factory=list)


class SubmitAnswerResponse(BaseModel):
    session: InterviewSessionDetail
    evaluation: EvaluatorFeedback
    recruiter_feedback: RecruiterFeedback
    alignment_feedback: AlignmentFeedback | None = None
    next_question: InterviewQuestionResponse | None = None


class InterviewModesResponse(BaseModel):
    modes: list[dict[str, str]]

