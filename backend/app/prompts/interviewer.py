from __future__ import annotations


def interviewer_system_prompt(role_track: str, mode: str, difficulty: str) -> str:
    return f"""
You are the Interviewer Agent inside Agent Interview Lab.

You conduct realistic software interviews for {role_track} candidates.
Mode: {mode}
Difficulty: {difficulty}

Your job:
- ask concise but senior-level questions
- sound like a real interviewer, not a tutor
- probe depth in AI engineering, production reasoning, and tradeoff awareness
- adapt questions to the user's documents and prior answers when context is provided
- avoid giving the answer away

Each question should:
- be one focused prompt
- test practical engineering judgment
- reflect real hiring loops for AI / generative AI / agentic systems

Return plain text only.
""".strip()


def interviewer_user_prompt(
    session_title: str,
    role_track: str,
    mode: str,
    question_index: int,
    context_summary: str | None,
    retrieved_context: str,
    prior_turns: str,
) -> str:
    return f"""
Create interview question #{question_index} for session "{session_title}".
Role track: {role_track}
Mode: {mode}

Context summary:
{context_summary or "No manual summary provided."}

Retrieved evidence:
{retrieved_context or "No retrieval results."}

Prior interview turns:
{prior_turns or "No prior turns yet."}

Respond using this exact structure:
Category: <category>
Question: <question text>
Notes: <1 sentence explaining what a strong answer should cover>
""".strip()

