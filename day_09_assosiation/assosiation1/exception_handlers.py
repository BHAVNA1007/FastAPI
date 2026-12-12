from fastapi import Request

from fastapi.responses import JSONResponse


from exceptions import(
    DepartmentNotFoundException,
    DepartmentAlredyExistsException,
    EmployeeNotFoundEXception,
    InvalidEmployeeDataException,
    InvalidDepartmentException
)


def department_not_found_handler(
        request: Request,
        exc : DepartmentNotFoundException
):
    return JSONResponse(
        status_code= 404,
        content={
            "detail" : f"Department with ID '{exc.department_id}'"
        }
    )




def department_alredy_exists_handler(
        request : Request,
        exc: DepartmentAlredyExistsException
):
    return JSONResponse(
        status_code= 409,
        content={
            "detail" : f"Department '{exc.departmen_name}' already exists"
        }
    )






def employee_not_found_handler(
        request: Request,
        exc: EmployeeNotFoundEXception
):
    return JSONResponse(
        status_code=404,
        content={
            "detail": f"Employee with ID {exc.employee_id} not found"
        }
    )




def invalid_employee_data_handler(
        request: Request,
        exc : InvalidEmployeeDataException
):
    return JSONResponse(
        status_code= 404,
        content={
            "detail": exc.message
        }
    )




def invalid_department_handler(
        request: Request,
        exc: InvalidDepartmentException
):
    return JSONResponse(
        status_code= 400,
        content={
            "detail": f"Department ID {exc.department_id} dose not exists"
        }
    )




def global_exception_handler(
        request: Request,
        exc: Exception
):
    print("Unexpected Error: ", repr(exc))
    return JSONResponse(
        status_code= 500,
        content={
            "detail" : "Internal server Error"
        }
    )