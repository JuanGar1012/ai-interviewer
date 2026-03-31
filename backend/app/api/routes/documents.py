from __future__ import annotations

from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.schemas.document import DocumentCreate, DocumentResponse, SearchRequest, SearchResult
from app.services.container import get_container

router = APIRouter(prefix="/documents", tags=["documents"])


@router.get("", response_model=list[DocumentResponse])
def list_documents(db: Session = Depends(get_db)) -> list[DocumentResponse]:
    return get_container().documents.list_documents(db)


@router.post("", response_model=DocumentResponse)
def create_document(payload: DocumentCreate, db: Session = Depends(get_db)) -> DocumentResponse:
    return get_container().documents.create_document(db, payload)


@router.post("/upload", response_model=DocumentResponse)
async def upload_document(
    kind: str = Form(...),
    name: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
) -> DocumentResponse:
    raw = await file.read()
    content = raw.decode("utf-8", errors="ignore")
    payload = DocumentCreate(name=name, kind=kind, content=content, source="upload")
    # Future extension: branch here for richer PDF / DOCX extraction.
    return get_container().documents.create_document(db, payload)


@router.post("/search", response_model=list[SearchResult])
def search_documents(payload: SearchRequest, db: Session = Depends(get_db)) -> list[SearchResult]:
    return get_container().documents.search(db, payload.query, payload.top_k)

