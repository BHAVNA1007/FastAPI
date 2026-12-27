from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse
from sqlalchemy.exc import SQLAlchemyError
from app.exceptions import InvalidParameterException, ResourceNotFoundException



def register_exception_handlers(app: FastAPI)-> None:
    @app.exception_handler(ResourceNotFoundException)
    async def not_found_handler(request: Request, exc: ResourceNotFoundException):
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"error": "Not Found", "message": exc.message},
        )

    @app.exception_handler(InvalidParameterException)
    async def bad_request_handler(request: Request, exc: InvalidParameterException):
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={"error": "Bad Request", "message": exc.message},
        )

    @app.exception_handler(SQLAlchemyError)
    async def db_error_handler(request: Request, exc: InvalidParameterException):
        return JSONResponse(
            status_code= status.HTTP_500_INTERNAL_SERVER_ERROR,
            content={"error": "Database Error", "message": str(exc)},
        )
        