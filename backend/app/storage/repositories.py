from __future__ import annotations

from sqlalchemy.orm import Session, joinedload

from app.models.entities import DocumentChunkEntity, DocumentEntity, InterviewTurnEntity, SessionEntity


class SessionRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_sessions(self) -> list[SessionEntity]:
        return (
            self.db.query(SessionEntity)
            .options(joinedload(SessionEntity.turns))
            .order_by(SessionEntity.created_at.desc())
            .all()
        )

    def get_session(self, session_id: int) -> SessionEntity | None:
        return (
            self.db.query(SessionEntity)
            .options(joinedload(SessionEntity.turns))
            .filter(SessionEntity.id == session_id)
            .first()
        )

    def create_session(self, session: SessionEntity) -> SessionEntity:
        self.db.add(session)
        self.db.commit()
        self.db.refresh(session)
        return session

    def add_turn(self, turn: InterviewTurnEntity) -> InterviewTurnEntity:
        self.db.add(turn)
        self.db.commit()
        self.db.refresh(turn)
        return turn

    def save(self) -> None:
        self.db.commit()


class DocumentRepository:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_documents(self) -> list[DocumentEntity]:
        return (
            self.db.query(DocumentEntity)
            .options(joinedload(DocumentEntity.chunks))
            .order_by(DocumentEntity.created_at.desc())
            .all()
        )

    def get_document(self, document_id: int) -> DocumentEntity | None:
        return (
            self.db.query(DocumentEntity)
            .options(joinedload(DocumentEntity.chunks))
            .filter(DocumentEntity.id == document_id)
            .first()
        )

    def create_document(self, document: DocumentEntity) -> DocumentEntity:
        self.db.add(document)
        self.db.commit()
        self.db.refresh(document)
        return document

    def replace_chunks(self, document: DocumentEntity, chunks: list[DocumentChunkEntity]) -> DocumentEntity:
        document.chunks.clear()
        self.db.flush()
        for chunk in chunks:
            document.chunks.append(chunk)
        self.db.commit()
        self.db.refresh(document)
        return document

