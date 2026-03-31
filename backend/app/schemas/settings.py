from __future__ import annotations

from pydantic import BaseModel


class RuntimeSettingsResponse(BaseModel):
    app_name: str
    environment: str
    ollama_base_url: str
    interviewer_model: str
    evaluator_model: str
    recruiter_model: str
    alignment_model: str
    embeddings_model: str
    retrieval_top_k: int
    use_faiss_if_available: bool

