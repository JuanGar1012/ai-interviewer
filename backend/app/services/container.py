from __future__ import annotations

from functools import lru_cache

from app.evaluation.pipeline import EvaluationPipeline
from app.retrieval.pipeline import RetrievalPipeline
from app.services.dashboard_service import DashboardService
from app.services.document_service import DocumentService
from app.services.export_service import ExportService
from app.services.interview_orchestrator import InterviewOrchestrator
from app.services.ollama import OllamaService
from app.services.seed_service import SeedService


class ServiceContainer:
    def __init__(self) -> None:
        self.ollama = OllamaService()
        self.retrieval = RetrievalPipeline()
        self.evaluation = EvaluationPipeline(self.ollama)
        self.documents = DocumentService(self.retrieval)
        self.dashboard = DashboardService()
        self.orchestrator = InterviewOrchestrator(self.ollama, self.evaluation, self.retrieval)
        self.exports = ExportService()
        self.seed = SeedService(self.documents, self.orchestrator)


@lru_cache
def get_container() -> ServiceContainer:
    return ServiceContainer()

