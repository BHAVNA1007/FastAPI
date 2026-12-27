from datetime import datetime
from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from exceptions.exceptions import (
    EmailAlreadyExistsException,
    EmployeeDetailsNotFoundException,
    EmployeeNotFoundException,
    InvalidExperienceException,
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
    @app.exception_handler(EmployeeNotFoundException)
    async def employee_not_found_handler(request: Request, exc: EmployeeNotFoundException):
        return JSONResponse(
            status_code=404,
            content=_error_payload(404, "Not Found", exc.message, request.url.path),
        )

    @app.exception_handler(EmployeeDetailsNotFoundException)
    async def details_not_found_handler(request: Request, exc: EmployeeDetailsNotFoundException):
        return JSONResponse(
            status_code=404,
            content=_error_payload(404, "Not Found", exc.message, request.url.path),
        )

    @app.exception_handler(EmailAlreadyExistsException)
    async def email_exists_handler(request: Request, exc: EmailAlreadyExistsException):
        return JSONResponse(
            status_code=409,
            content=_error_payload(409, "Conflict", exc.message, request.url.path),
        )

    @app.exception_handler(InvalidExperienceException)
    async def invalid_experience_handler(request: Request, exc: InvalidExperienceException):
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