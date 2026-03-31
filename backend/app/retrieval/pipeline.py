from __future__ import annotations

import threading
from collections.abc import Iterable

from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.entities import DocumentChunkEntity
from app.retrieval.embeddings import EmbeddingsClient, build_embeddings_client
from app.retrieval.index import NumpyVectorIndex
from app.schemas.document import SearchResult


class RetrievalPipeline:
    def __init__(self) -> None:
        settings = get_settings()
        self.embedder: EmbeddingsClient = build_embeddings_client(settings.embeddings_model)
        self.index = NumpyVectorIndex()
        self._lock = threading.Lock()

    def rebuild(self, db: Session) -> None:
        chunks = db.query(DocumentChunkEntity).all()
        texts = [chunk.content for chunk in chunks]
        embeddings = self.embedder.embed_documents(texts)
        ids = [chunk.id for chunk in chunks]
        metadata = [
            {
                "document_id": chunk.document_id,
                "document_name": chunk.document.name,
                "kind": chunk.document.kind,
                "content": chunk.content,
            }
            for chunk in chunks
        ]
        with self._lock:
            self.index.build(embeddings, ids, metadata)

    def search(self, query: str, db: Session, top_k: int | None = None) -> list[SearchResult]:
        settings = get_settings()
        requested_top_k = top_k or settings.retrieval_top_k
        with self._lock:
            if not self.index.ids:
                self.rebuild(db)
            hits = self.index.search(self.embedder.embed_query(query), requested_top_k)

        return [
            SearchResult(
                document_id=hit.metadata["document_id"],
                document_name=hit.metadata["document_name"],
                kind=hit.metadata["kind"],
                chunk_id=hit.item_id,
                score=round(hit.score, 4),
                content=hit.metadata["content"],
            )
            for hit in hits
        ]

    @staticmethod
    def combine_context(results: Iterable[SearchResult]) -> str:
        return "\n\n".join(
            f"[{result.kind}] {result.document_name}: {result.content}"
            for result in results
        )

