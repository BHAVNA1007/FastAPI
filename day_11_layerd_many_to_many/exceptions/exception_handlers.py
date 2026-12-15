from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from exceptions.exceptions import AlreadyExistsException, NotFoundException


def register_exception_handlers(app: FastAPI):
    @app.exception_handler(NotFoundException)
    async def not_found_exception_handler(request: Request, exc: NotFoundException):
        return JSONResponse(status_code=404, content={"detail": exc.message})

    @app.exception_handler(AlreadyExistsException)
    async def already_exists_exception_handler(request: Request, exc: AlreadyExistsException):
        return JSONResponse(status_code=409, content={"detail": exc.message})