from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from pydantic import Field, computed_field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    app_name: str = "Agent Interview Lab"
    api_v1_prefix: str = "/api/v1"
    sqlite_path: str = "backend/data/runtime/agent_interview_lab.db"
    ollama_base_url: str = "http://localhost:11434"
    ollama_interviewer_model: str = "llama3.1:8b"
    ollama_evaluator_model: str = "llama3.1:8b"
    ollama_recruiter_model: str = "llama3.1:8b"
    ollama_alignment_model: str = "llama3.1:8b"
    embeddings_model: str = "sentence-transformers/all-MiniLM-L6-v2"
    retrieval_top_k: int = 5
    chunk_size: int = 900
    chunk_overlap: int = 120
    use_faiss_if_available: bool = False
    allow_demo_seed: bool = True
    cors_origins: list[str] = Field(default_factory=lambda: ["http://localhost:5173"])

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: object) -> object:
        if isinstance(value, str) and not value.strip().startswith("["):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

    @computed_field
    @property
    def sqlite_url(self) -> str:
        db_path = Path(self.sqlite_path)
        if not db_path.is_absolute():
            db_path = Path.cwd().parent / db_path if Path.cwd().name == "backend" else Path.cwd() / db_path
        return f"sqlite:///{db_path.resolve().as_posix()}"


@lru_cache
def get_settings() -> Settings:
    return Settings()
