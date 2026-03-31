from __future__ import annotations

from fastapi import APIRouter

from app.core.config import get_settings
from app.schemas.settings import RuntimeSettingsResponse

router = APIRouter(tags=["settings"])


@router.get("/settings/runtime", response_model=RuntimeSettingsResponse)
def runtime_settings() -> RuntimeSettingsResponse:
    settings = get_settings()
    return RuntimeSettingsResponse(
        app_name=settings.app_name,
        environment=settings.app_env,
        ollama_base_url=settings.ollama_base_url,
        interviewer_model=settings.ollama_interviewer_model,
        evaluator_model=settings.ollama_evaluator_model,
        recruiter_model=settings.ollama_recruiter_model,
        alignment_model=settings.ollama_alignment_model,
        embeddings_model=settings.embeddings_model,
        retrieval_top_k=settings.retrieval_top_k,
        use_faiss_if_available=settings.use_faiss_if_available,
    )

