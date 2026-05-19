from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles

from src.api.routes_admin import router as admin_router
from src.api.routes_chat import router as chat_router
from src.config import PROJECT_ROOT, settings
from src.ingestion.indexer import get_collection_stats
from src.middleware.rate_limit import RateLimitMiddleware
from src.providers.registry import (
    embedding_configured,
    get_embedder,
    get_llm,
    llm_configured,
    privacy_mode,
)

STATIC_DIR = PROJECT_ROOT / "static"

app = FastAPI(
    title="VaultLM",
    description="Privacy-first, self-hosted RAG assistant API",
    version="1.0.0",
)

app.add_middleware(RateLimitMiddleware)
app.include_router(chat_router)
app.include_router(admin_router)

if STATIC_DIR.is_dir():
    app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


@app.get("/", include_in_schema=False)
def serve_ui() -> FileResponse:
    return FileResponse(STATIC_DIR / "index.html")


@app.exception_handler(RequestValidationError)
async def validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> JSONResponse:
    return JSONResponse(
        status_code=422,
        content={"detail": "Validation error", "errors": exc.errors()},
    )


@app.get("/health")
def health() -> dict:
    index_stats = get_collection_stats()
    rag_ready = index_stats.get("chunk_count", 0) > 0
    llm = get_llm()
    embedder = get_embedder()
    return {
        "status": "ok",
        "product": "VaultLM",
        "rag_enabled": rag_ready,
        "privacy_mode": privacy_mode(),
        "llm_configured": llm_configured(),
        "embedding_configured": embedding_configured(),
        "admin_configured": settings.admin_api_key_configured,
        "providers": {
            "llm": llm.name,
            "llm_model": llm.model,
            "embedding": embedder.name,
            "embedding_model": embedder.model,
        },
        "rag_top_k": settings.rag_top_k,
        "rate_limit": {
            "requests": settings.rate_limit_requests,
            "window_seconds": settings.rate_limit_window_seconds,
        },
        "index": index_stats,
    }
