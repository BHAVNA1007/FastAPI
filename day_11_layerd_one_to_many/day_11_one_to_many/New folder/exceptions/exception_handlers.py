from fastapi import Request
from fastapi.responses import JSONResponse

from exceptions.exceptions import (
    DepartmentNotFoundException,
    DepartmentAlreadyExistsException,
    EmployeeNotFoundException
)


async def department_not_found_handler(
    request: Request,
    exc: DepartmentNotFoundException
):

    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)}
    )


async def department_exists_handler(
    request: Request,
    exc: DepartmentAlreadyExistsException
):

    return JSONResponse(
        status_code=409,
        content={"detail": str(exc)}
    )


async def employee_not_found_handler(
    request: Request,
    exc: EmployeeNotFoundException
):

    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)}
    )


async def general_exception_handler(
    request: Request,
    exc: Exception
):

    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )