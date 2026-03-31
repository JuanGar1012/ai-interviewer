from __future__ import annotations

from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.models.entities import DocumentChunkEntity, DocumentEntity
from app.retrieval.chunking import chunk_text
from app.retrieval.pipeline import RetrievalPipeline
from app.schemas.document import DocumentCreate, DocumentResponse, SearchResult
from app.storage.repositories import DocumentRepository


class DocumentService:
    def __init__(self, retrieval_pipeline: RetrievalPipeline) -> None:
        self.retrieval_pipeline = retrieval_pipeline

    def list_documents(self, db: Session) -> list[DocumentResponse]:
        documents = DocumentRepository(db).list_documents()
        return [self._to_response(doc) for doc in documents]

    def create_document(self, db: Session, payload: DocumentCreate) -> DocumentResponse:
        repository = DocumentRepository(db)
        document = repository.create_document(
            DocumentEntity(
                name=payload.name,
                kind=payload.kind,
                source=payload.source,
                content=payload.content,
                metadata_json=payload.metadata,
            )
        )

        settings = get_settings()
        chunks = chunk_text(payload.content, settings.chunk_size, settings.chunk_overlap)
        repository.replace_chunks(
            document,
            [
                DocumentChunkEntity(
                    chunk_index=index,
                    content=chunk,
                    metadata_json={"kind": payload.kind},
                )
                for index, chunk in enumerate(chunks)
            ],
        )
        self.retrieval_pipeline.rebuild(db)
        return self._to_response(repository.get_document(document.id))

    def search(self, db: Session, query: str, top_k: int) -> list[SearchResult]:
        return self.retrieval_pipeline.search(query=query, db=db, top_k=top_k)

    @staticmethod
    def _to_response(document: DocumentEntity | None) -> DocumentResponse:
        assert document is not None
        return DocumentResponse(
            id=document.id,
            name=document.name,
            kind=document.kind,
            source=document.source,
            status=document.status,
            content_preview=document.content[:180],
            chunk_count=len(document.chunks),
            created_at=document.created_at,
            metadata=document.metadata_json or {},
        )

