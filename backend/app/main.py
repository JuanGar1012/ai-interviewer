from __future__ import annotations

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes.dashboard import router as dashboard_router
from app.api.routes.documents import router as documents_router
from app.api.routes.health import router as health_router
from app.api.routes.interviews import router as interviews_router
from app.api.routes.sessions import router as sessions_router
from app.api.routes.settings import router as settings_router
from app.core.config import get_settings
from app.core.db import SessionLocal, init_db
from app.core.logging import configure_logging
from app.services.container import get_container


@asynccontextmanager
async def lifespan(_: FastAPI):
    configure_logging()
    init_db()
    db = SessionLocal()
    try:
        await get_container().seed.seed_if_needed(db)
        get_container().retrieval.rebuild(db)
        yield
    finally:
        db.close()


settings = get_settings()
app = FastAPI(title=settings.app_name, lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

app.include_router(health_router, prefix=settings.api_v1_prefix)
app.include_router(settings_router, prefix=settings.api_v1_prefix)
app.include_router(dashboard_router, prefix=settings.api_v1_prefix)
app.include_router(documents_router, prefix=settings.api_v1_prefix)
app.include_router(interviews_router, prefix=settings.api_v1_prefix)
app.include_router(sessions_router, prefix=settings.api_v1_prefix)

