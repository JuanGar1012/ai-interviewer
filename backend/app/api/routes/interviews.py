from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.schemas.interview import (
    InterviewModesResponse,
    InterviewQuestionResponse,
    StartInterviewRequest,
    SubmitAnswerRequest,
    SubmitAnswerResponse,
)
from app.services.container import get_container

router = APIRouter(prefix="/interviews", tags=["interviews"])


@router.get("/modes", response_model=InterviewModesResponse)
def list_modes() -> InterviewModesResponse:
    return InterviewModesResponse(
        modes=[
            {"id": "quick_mock", "label": "Quick Mock Interview"},
            {"id": "full_session", "label": "Full Interview Session"},
            {"id": "behavioral", "label": "Behavioral Round"},
            {"id": "system_design", "label": "AI System Design Round"},
            {"id": "resume_based", "label": "Resume-Based Interview"},
            {"id": "job_based", "label": "Job Description-Based Interview"},
        ]
    )


@router.post("/start", response_model=InterviewQuestionResponse)
async def start_interview(payload: StartInterviewRequest, db: Session = Depends(get_db)) -> InterviewQuestionResponse:
    return await get_container().orchestrator.start_interview(db, payload)


@router.post("/{session_id}/answer", response_model=SubmitAnswerResponse)
async def submit_answer(
    session_id: int,
    payload: SubmitAnswerRequest,
    db: Session = Depends(get_db),
) -> SubmitAnswerResponse:
    try:
        return await get_container().orchestrator.submit_answer(db, session_id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc

