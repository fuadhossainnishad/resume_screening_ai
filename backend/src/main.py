from fastapi import FastAPI
from src.api.v1.router import api_router
from src.core.logging import setup_logging
from src.core.config import settings


def create_app() -> FastAPI:
    setup_logging()

    app = FastAPI(
        title=settings.APP_NAME,
        version="0.1.0",
    )

    app.include_router(api_router, prefix="/api/v1")

    return app


app = create_app()