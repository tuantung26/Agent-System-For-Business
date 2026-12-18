from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse

from src.assistant.config.logging import configure_logging
from src.assistant.config.settings import WEB_ORIGIN, validate_settings
from src.assistant.db.session import initialize_db
from src.assistant.graph.builder import build_graph
from src.assistant.graph.checkpointer import open_checkpointer
from src.assistant.observability.metrics import prometheus_text
from src.assistant.services.chat import ChatService
from src.assistant.services.document import seed_documents

from .api.v1.router import router
from .middleware.error_handler import permission_error
from .middleware.rate_limit import rate_limit
from .middleware.request_context import request_context


@asynccontextmanager
async def lifespan(app):
    validate_settings()
    configure_logging()
    initialize_db()
    seed_documents()
    app.state.sessions = {}
    app.state.login_window = (0, 0)
    async with open_checkpointer() as saver:
        app.state.chat = ChatService(build_graph(saver))
        app.state.ready = True
        try:
            yield
        finally:
            app.state.ready = False


def create_app():
    api = FastAPI(title="Enterprise Assistant Demo", lifespan=lifespan)
    api.include_router(router)
    api.middleware("http")(rate_limit)
    api.middleware("http")(request_context)
    api.add_exception_handler(PermissionError, permission_error)
    api.add_middleware(
        CORSMiddleware, allow_origins=[WEB_ORIGIN], allow_methods=["GET", "POST"],
        allow_headers=["Authorization", "Content-Type"],
    )

    @api.get("/metrics", response_class=PlainTextResponse)
    def metrics():
        return prometheus_text()

    return api


app = create_app()
