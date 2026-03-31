from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.schemas.interview import InterviewSessionDetail, InterviewSessionSummary
from app.services.container import get_container

router = APIRouter(prefix="/sessions", tags=["sessions"])


@router.get("", response_model=list[InterviewSessionSummary])
def list_sessions(db: Session = Depends(get_db)) -> list[InterviewSessionSummary]:
    return get_container().orchestrator.list_sessions(db)


@router.get("/{session_id}", response_model=InterviewSessionDetail)
def get_session(session_id: int, db: Session = Depends(get_db)) -> InterviewSessionDetail:
    session = get_container().orchestrator.get_session(db, session_id)
    if session is None:
        raise HTTPException(status_code=404, detail="Session not found")
    return session


@router.get("/{session_id}/export/markdown")
def export_markdown(session_id: int, db: Session = Depends(get_db)) -> Response:
    session = get_container().orchestrator.get_session(db, session_id)
    if session is None:
        raise HTTPException(status_code=404, detail="Session not found")
    content = get_container().exports.session_to_markdown(session)
    return Response(content=content, media_type="text/markdown")


@router.get("/{session_id}/export/json")
def export_json(session_id: int, db: Session = Depends(get_db)) -> InterviewSessionDetail:
    session = get_container().orchestrator.get_session(db, session_id)
    if session is None:
        raise HTTPException(status_code=404, detail="Session not found")
    return session

