from __future__ import annotations

from app.schemas.interview import InterviewSessionDetail


class ExportService:
    @staticmethod
    def session_to_markdown(session: InterviewSessionDetail) -> str:
        lines = [
            f"# {session.title}",
            "",
            f"- Mode: {session.mode}",
            f"- Role Track: {session.role_track}",
            f"- Difficulty: {session.difficulty}",
            f"- Status: {session.status}",
            f"- Overall Score: {session.score_overall or 'n/a'}",
            f"- Readiness: {session.readiness_label or 'n/a'}",
            "",
        ]
        if session.summary:
            lines.extend(["## Summary", "", session.summary, ""])

        for turn in session.turns:
            lines.extend(
                [
                    f"## Question {turn.question_index}",
                    "",
                    f"**Category:** {turn.category}",
                    "",
                    f"**Question:** {turn.question}",
                    "",
                    f"**Answer:** {turn.answer or '_No answer recorded._'}",
                    "",
                ]
            )
            if turn.evaluation:
                lines.extend(
                    [
                        f"**Overall Score:** {turn.evaluation.score_overall}",
                        "",
                        "**Strengths:**",
                        *[f"- {item}" for item in turn.evaluation.strengths],
                        "",
                        "**Weaknesses:**",
                        *[f"- {item}" for item in turn.evaluation.weaknesses],
                        "",
                        "**Improved Answer:**",
                        turn.evaluation.improved_answer,
                        "",
                    ]
                )
        return "\n".join(lines)

