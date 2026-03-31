from datetime import datetime

from app.models.entities import InterviewTurnEntity, SessionEntity
from app.services.dashboard_service import DashboardService


class FakeSessionQuery:
    def __init__(self, sessions):
        self._sessions = sessions

    def list_sessions(self):
        return self._sessions


class FakeDB:
    pass


def test_dashboard_builds_readiness_signal(monkeypatch) -> None:
    session = SessionEntity(
        id=1,
        title="Mock",
        mode="quick_mock",
        role_track="ai_engineer",
        difficulty="standard",
        status="completed",
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow(),
        score_overall=7.8,
    )
    session.turns = [
        InterviewTurnEntity(
            question_index=1,
            category="rag",
            question="How would you evaluate a RAG system?",
            score_overall=7.8,
            evaluation_json={
                "strengths": ["Clear structure"],
                "weaknesses": ["Needed more metrics"],
            },
        )
    ]

    monkeypatch.setattr("app.services.dashboard_service.SessionRepository", lambda _: FakeSessionQuery([session]))
    dashboard = DashboardService().build(FakeDB())
    assert dashboard.readiness_indicator == "Interview-ready"
    assert dashboard.kpis[0].value == "1"

