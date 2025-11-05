from contextlib import asynccontextmanager
from typing import AsyncGenerator

from asgi_correlation_id import CorrelationIdMiddleware
from fastapi import APIRouter, FastAPI
from fastapi.responses import ORJSONResponse
from fastapi_structlog import setup_logger, LogSettings
from fastapi_structlog.middleware import (
    AccessLogMiddleware,
    CurrentScopeSetMiddleware,
    StructlogMiddleware,
)
from starlette.middleware import Middleware

from src.app.core.config import settings
from src.app.middlewares.cors import cors_middleware


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    # Startup: Initialize Redis connection pool

    yield


def create_app(router: APIRouter) -> FastAPI:
    """Create a separate FastAPI application for Admin interface with dedicated documentation."""
    app = FastAPI(
        title=settings.APP_NAME,
        description=settings.APP_DESCRIPTION,
        version=settings.APP_VERSION,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
        lifespan=lifespan,
        middleware=[
            Middleware(CurrentScopeSetMiddleware),
            Middleware(CorrelationIdMiddleware),
            Middleware(StructlogMiddleware),
            Middleware(AccessLogMiddleware),
        ],
        default_response_class=ORJSONResponse,
    )

    # Setup logger
    setup_logger(LogSettings())

    @app.get("/")
    async def root():
        return {"message": "Welcome to BIKO API"}

    @app.get("/health")
    async def health_check():
        return {"status": "healthy", "service": "biko-api"}

    cors_middleware(app)
    app.include_router(router)
    return app
