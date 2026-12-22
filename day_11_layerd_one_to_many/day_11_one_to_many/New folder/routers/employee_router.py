from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from services.employee_service import EmployeeService

from schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)


router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


def get_employee_service(
    db: Session = Depends(get_db)
):

    return EmployeeService(db)


@router.post(
    "/",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED
)
def create_employee(
    employee_data: EmployeeCreate,
    service: EmployeeService = Depends(get_employee_service)
):

    return service.create_employee(employee_data)


@router.get(
    "/",
    response_model=list[EmployeeResponse]
)
def get_all_employees(
    service: EmployeeService = Depends(get_employee_service)
):

    return service.get_all_employees()


@router.get(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def get_employee_by_id(
    employee_id: int,
    service: EmployeeService = Depends(get_employee_service)
):

    return service.get_employee_by_id(employee_id)


@router.put(
    "/{employee_id}",
    response_model=EmployeeResponse
)
def update_employee(
    employee_id: int,
    update_data: EmployeeUpdate,
    service: EmployeeService = Depends(get_employee_service)
):

    return service.update_employee(
        employee_id,
        update_data
    )


@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    service: EmployeeService = Depends(get_employee_service)
):

    return service.delete_employee(employee_id)