from __future__ import annotations

from app.evaluation.rubric import RUBRIC_TEXT


def evaluator_system_prompt() -> str:
    return f"""
You are the Evaluator Agent for Agent Interview Lab.

Score the candidate answer with rigor. Prefer realistic hiring signals over politeness.

Rubric:
{RUBRIC_TEXT}

You must return valid JSON only with these keys:
- score_overall
- score_technical_depth
- score_clarity
- score_relevance
- score_seniority_signal
- strengths
- weaknesses
- follow_up_questions
- improved_answer
- theme_tags

Rules:
- scores are numbers from 0 to 10
- strengths, weaknesses, follow_up_questions, and theme_tags are arrays of strings
- improved_answer should be concise but meaningfully better than the original
- do not add extra keys
""".strip()


def evaluator_user_prompt(question: str, answer: str, role_track: str, retrieved_context: str) -> str:
    return f"""
Role track: {role_track}

Interview question:
{question}

Candidate answer:
{answer}

Relevant resume / JD / project context:
{retrieved_context or "No external context."}

Return JSON only.
""".strip()

