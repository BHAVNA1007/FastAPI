from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from services.department_service import DepartmentService

from schemas.department_schema import (
    DepartmentCreate,
    DepartmentUpdate,
    DepartmentResponse
)


router = APIRouter(
    prefix="/departments",
    tags=["Departments"]
)


def get_department_service(
    db: Session = Depends(get_db)
):

    return DepartmentService(db)


@router.post(
    "/",
    response_model=DepartmentResponse,
    status_code=status.HTTP_201_CREATED
)
def create_department(
    department_data: DepartmentCreate,
    service: DepartmentService = Depends(get_department_service)
):

    return service.create_department(department_data)


@router.get(
    "/",
    response_model=list[DepartmentResponse]
)
def get_all_departments(
    service: DepartmentService = Depends(get_department_service)
):

    return service.get_all_departments()


@router.get(
    "/{department_id}",
    response_model=DepartmentResponse
)
def get_department_by_id(
    department_id: int,
    service: DepartmentService = Depends(get_department_service)
):

    return service.get_department_by_id(department_id)


@router.put(
    "/{department_id}",
    response_model=DepartmentResponse
)
def update_department(
    department_id: int,
    update_data: DepartmentUpdate,
    service: DepartmentService = Depends(get_department_service)
):

    return service.update_department(
        department_id,
        update_data
    )


@router.delete("/{department_id}")
def delete_department(
    department_id: int,
    service: DepartmentService = Depends(get_department_service)
):

    return service.delete_department(department_id)