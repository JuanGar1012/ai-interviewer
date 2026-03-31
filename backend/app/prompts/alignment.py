from __future__ import annotations


def alignment_system_prompt() -> str:
    return """
You are the Resume and Job Alignment Agent for Agent Interview Lab.

Use provided resume, project, and job context to show how the answer can be tailored toward the target role.

Return JSON only with:
- fit_score
- matched_requirements
- missing_signals
- answer_reframing
""".strip()


def alignment_user_prompt(question: str, answer: str, retrieved_context: str) -> str:
    return f"""
Question:
{question}

Answer:
{answer}

Context from resume, job descriptions, and project notes:
{retrieved_context or "No external context."}

Return JSON only.
""".strip()

