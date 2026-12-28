from fastapi import FastAPI, Request

from fastapi.responses import JSONResponse
from exceptions.exception import (AppointmentNotFoundException, DuplicateEmailException,PatientNotFoundException,)


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(PatientNotFoundException)
    async def patient_not_found_handler(request: Request, exc: PatientNotFoundException):
        return JSONResponse(status_code=404, content={"detail": exc.message})

    @app.exception_handler(AppointmentNotFoundException)
    async def appointment_not_found_handler(request: Request, exc: AppointmentNotFoundException):
        return JSONResponse(status_code=404, content={"detail": exc.message})

    @app.exception_handler(DuplicateEmailException)
    async def duplicate_email_handler(request: Request, exc: DuplicateEmailException):
        return JSONResponse(status_code=409, content={"detail": exc.message})

    