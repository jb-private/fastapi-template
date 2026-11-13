from fastapi import FastAPI

from app.core.config import get_settings
from app.core.errors import register_error_handlers
from app.core.middleware import RequestIDMiddleware
from app.domains.example.presentation.http import router as example_router
from app.extensions.registry import AdapterRegistry, validate_extensions


def create_app() -> FastAPI:
    validate_extensions(get_settings(), AdapterRegistry())
    app = FastAPI(title=get_settings().app_name)
    app.add_middleware(RequestIDMiddleware)
    register_error_handlers(app)
    app.include_router(example_router)
    app.get("/health")(lambda: {"status": "UP"})
    app.get("/ready")(lambda: {"status": "UP"})
    return app


app = create_app()
