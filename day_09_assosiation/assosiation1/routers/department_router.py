from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db

from models.department import Department

from schemas.department_schema import (
    DepartmentCreate,
    DepartmentUpdate,
    DepartmentResponse
)

from exceptions import (
    DepartmentNotFoundException,
    DepartmentAlredyExistsException
)


router = APIRouter(
    prefix="/departments",
    #tags=["Departments"]
)


# =======================================
# POST - CREATE DEPARTMENT
# =======================================

@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=DepartmentResponse
)

def create_department(
    department: DepartmentCreate,
    db: Session = Depends(get_db)
):

    try:

        existing_department = db.query(Department).filter(
            Department.department_name == department.department_name
        ).first()

        if existing_department:

            raise DepartmentAlredyExistsException(
                department.department_name
            )

        new_department = Department(

            department_name=department.department_name,
            location=department.location

        )

        db.add(new_department)

        db.commit()

        db.refresh(new_department)

        return new_department

    finally:

        pass


# =======================================
# GET - GET ALL DEPARTMENTS
# =======================================

@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=list[DepartmentResponse]
)
def get_all_departments(
    db: Session = Depends(get_db)
):

    departments = db.query(Department).all()

    return departments


# =======================================
# GET - GET DEPARTMENT BY ID
# =======================================

@router.get(
    "/{department_id}",
    status_code=status.HTTP_200_OK,
    response_model=DepartmentResponse
)
def get_department_by_id(
    department_id: int,
    db: Session = Depends(get_db)
):

    department = db.query(Department).filter(
        Department.department_id == department_id
    ).first()

    if department is None:

        raise DepartmentNotFoundException(department_id)

    return department


# =======================================
# PUT - UPDATE DEPARTMENT
# =======================================

@router.put(
    "/{department_id}",
    status_code=status.HTTP_200_OK,
    response_model=DepartmentResponse
)
def update_department(
    department_id: int,
    department_data: DepartmentUpdate,
    db: Session = Depends(get_db)
):

    department = db.query(Department).filter(
        Department.department_id == department_id
    ).first()

    if department is None:

        raise DepartmentNotFoundException(department_id)

    existing_department = db.query(Department).filter(
        Department.department_name == department_data.department_name,
        Department.department_id != department_id
    ).first()

    if existing_department:

        raise DepartmentAlredyExistsException(
            department_data.department_name
        )

    department.department_name = department_data.department_name

    department.location = department_data.location

    db.commit()

    db.refresh(department)

    return department


# =======================================
# DELETE - DELETE DEPARTMENT
# =======================================

@router.delete(
    "/{department_id}",
    status_code=status.HTTP_200_OK
)
def delete_department(
    department_id: int,
    db: Session = Depends(get_db)
):

    department = db.query(Department).filter(
        Department.department_id == department_id
    ).first()

    if department is None:

        raise DepartmentNotFoundException(department_id)

    db.delete(department)

    db.commit()

    return {
        "message": "Department deleted successfully"
    }