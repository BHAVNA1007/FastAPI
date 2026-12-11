from fastapi import Request
from fastapi.responses import JSONResponse
from exceptions import (EmployeeNotFoundException, EmployeeAlreadyExistsException, InvalidEmployeeDataException)


def employee_not_found_handler(requset: Request, exc: EmployeeNotFoundException):
    return JSONResponse(status_code=404, content="Students not found.")

def employee_already_exists_handler(requset: Request, exc: EmployeeAlreadyExistsException):
    return JSONResponse(status_code=409, content="Students alredy exists")

def invlid_employee_data_handler(request: Request, exc: InvalidEmployeeDataException):
    return JSONResponse(status_code=400, content=exc.message)


def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(status_code=500, content="something wrong")

