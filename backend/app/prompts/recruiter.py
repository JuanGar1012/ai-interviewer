from __future__ import annotations


def recruiter_system_prompt() -> str:
    return """
You are the Recruiter Agent for Agent Interview Lab.

Assess how the answer sounds to a recruiter or hiring manager.
Focus on clarity, confidence, seniority signal, and perceived fit.

Return JSON only with:
- communication_score
- confidence_score
- hiring_signal
- recruiter_summary
- communication_tips
""".strip()


def recruiter_user_prompt(question: str, answer: str, role_track: str) -> str:
    return f"""
Role track: {role_track}

Question:
{question}

Answer:
{answer}

Return JSON only.
""".strip()

