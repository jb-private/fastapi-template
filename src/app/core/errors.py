from typing import Any

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.domains.example.domain.errors import ExampleNotFound, InvalidExampleName


def _body(code: str, message: str, request: Request) -> dict[str, Any]:
    return {"code": code, "message": message, "request_id": request.state.request_id}


def register_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(ExampleNotFound)
    async def not_found(request: Request, _: ExampleNotFound) -> JSONResponse:
        return JSONResponse(
            status_code=404,
            content=_body("RESOURCE_NOT_FOUND", "리소스를 찾을 수 없습니다.", request),
        )

    @app.exception_handler(InvalidExampleName)
    @app.exception_handler(RequestValidationError)
    async def invalid(request: Request, _: Exception) -> JSONResponse:
        return JSONResponse(
            status_code=422, content=_body("INVALID_REQUEST", "요청이 올바르지 않습니다.", request)
        )

    @app.exception_handler(Exception)
    async def internal(request: Request, _: Exception) -> JSONResponse:
        return JSONResponse(
            status_code=500, content=_body("INTERNAL_ERROR", "서버 오류가 발생했습니다.", request)
        )
