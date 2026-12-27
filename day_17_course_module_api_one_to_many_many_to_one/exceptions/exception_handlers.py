from datetime import datetime
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from exceptions.exceptions import (
    CourseNotFoundException,
    DuplicateModuleTitleException,
    InvalidDurationException,
    ModuleNotFoundException,
)


def _error_payload(status: int, error: str, message: str, path: str) -> dict:
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "status": status,
        "error": error,
        "message": message,
        "path": path,
    }


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(CourseNotFoundException)
    async def course_not_found_handler(request: Request, exc: CourseNotFoundException):
        return JSONResponse(
            status_code=404,
            content=_error_payload(404, "Not Found", exc.message, request.url.path),
        )

    @app.exception_handler(ModuleNotFoundException)
    async def module_not_found_handler(request: Request, exc: ModuleNotFoundException):
        return JSONResponse(
            status_code=404,
            content=_error_payload(404, "Not Found", exc.message, request.url.path),
        )

    @app.exception_handler(DuplicateModuleTitleException)
    async def duplicate_module_title_handler(request: Request, exc: DuplicateModuleTitleException):
        return JSONResponse(
            status_code=409,
            content=_error_payload(409, "Conflict", exc.message, request.url.path),
        )

    @app.exception_handler(InvalidDurationException)
    async def invalid_duration_handler(request: Request, exc: InvalidDurationException):
        return JSONResponse(
            status_code=400,
            content=_error_payload(400, "Bad Request", exc.message, request.url.path),
        )

    @app.exception_handler(RequestValidationError)
    async def validation_error_handler(request: Request, exc: RequestValidationError):
        messages = [f"{'.'.join(str(x) for x in err['loc'])}: {err['msg']}" for err in exc.errors()]
        return JSONResponse(
            status_code=400,
            content=_error_payload(400, "Bad Request", "; ".join(messages), request.url.path),
        )