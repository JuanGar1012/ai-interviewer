from __future__ import annotations

from collections import Counter

from sqlalchemy.orm import Session

from app.schemas.common import TrendPoint
from app.schemas.dashboard import DashboardResponse, DashboardTheme, KPIBlock
from app.storage.repositories import SessionRepository


class DashboardService:
    def build(self, db: Session) -> DashboardResponse:
        sessions = SessionRepository(db).list_sessions()
        completed = [session for session in sessions if session.turns]

        avg_score = (
            sum(turn.score_overall or 0 for session in completed for turn in session.turns) / max(1, sum(len(session.turns) for session in completed))
        )
        trend = [
            TrendPoint(label=session.created_at.strftime("%m/%d"), score=round(session.score_overall or 0, 1))
            for session in completed[:7][::-1]
        ]

        weakness_counter: Counter[str] = Counter()
        strength_counter: Counter[str] = Counter()
        category_counter: Counter[str] = Counter()
        for session in completed:
            for turn in session.turns:
                category_counter[turn.category] += 1
                evaluation = turn.evaluation_json or {}
                weakness_counter.update(evaluation.get("weaknesses", []))
                strength_counter.update(evaluation.get("strengths", []))

        readiness_indicator = "Building"
        if avg_score >= 8:
            readiness_indicator = "Staff-leaning"
        elif avg_score >= 6.5:
            readiness_indicator = "Interview-ready"
        elif avg_score >= 5:
            readiness_indicator = "Emerging"

        return DashboardResponse(
            kpis=[
                KPIBlock(label="Sessions", value=str(len(sessions))),
                KPIBlock(label="Questions Answered", value=str(sum(len(session.turns) for session in sessions))),
                KPIBlock(label="Average Score", value=f"{avg_score:.1f}/10"),
                KPIBlock(label="Readiness", value=readiness_indicator),
            ],
            score_trend=trend,
            weakness_themes=[DashboardTheme(label=label, count=count) for label, count in weakness_counter.most_common(5)],
            strength_themes=[DashboardTheme(label=label, count=count) for label, count in strength_counter.most_common(5)],
            category_breakdown=[DashboardTheme(label=label, count=count) for label, count in category_counter.most_common(6)],
            readiness_indicator=readiness_indicator,
        )

