from app.evaluation.parser import fallback_evaluator_feedback, parse_model_json
from app.schemas.interview import EvaluatorFeedback


def test_parse_model_json_valid_payload() -> None:
    raw = """
    {
      "score_overall": 8.5,
      "score_technical_depth": 8.0,
      "score_clarity": 8.3,
      "score_relevance": 8.6,
      "score_seniority_signal": 8.1,
      "strengths": ["Clear architecture reasoning"],
      "weaknesses": ["Could mention evaluation metrics"],
      "follow_up_questions": ["How did you handle regressions?"],
      "improved_answer": "I would add more detail on evaluation loops.",
      "theme_tags": ["rag", "evaluation"]
    }
    """
    parsed = parse_model_json(raw, EvaluatorFeedback, fallback_evaluator_feedback())
    assert parsed.score_overall == 8.5
    assert parsed.malformed_output is False


def test_parse_model_json_fallback_for_invalid_payload() -> None:
    parsed = parse_model_json("not json", EvaluatorFeedback, fallback_evaluator_feedback())
    assert parsed.malformed_output is True
    assert parsed.score_overall == 4.0

