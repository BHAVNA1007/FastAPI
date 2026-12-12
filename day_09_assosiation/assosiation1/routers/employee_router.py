from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db

from models.employee import Employee
from models.department import Department

from schemas.employee_schema import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeResponse
)

from exceptions import (
    EmployeeNotFoundEXception,
    InvalidEmployeeDataException,
    InvalidDepartmentException
)


router = APIRouter(
    prefix="/employees",
    #tags=["Employees"]
)


# =======================================
# POST - ADD EMPLOYEE
# =======================================

@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=EmployeeResponse
)
def add_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):

    if employee.salary <= 0:

        raise InvalidEmployeeDataException(
            "Employee salary must be greater than zero"
        )

    department = db.query(Department).filter(
        Department.department_id == employee.department_id
    ).first()

    if department is None:

        raise InvalidDepartmentException(
            employee.department_id
        )

    new_employee = Employee(

        employee_name=employee.employee_name,
        salary=employee.salary,
        department_id=employee.department_id

    )

    db.add(new_employee)

    db.commit()

    db.refresh(new_employee)

    return new_employee


# =======================================
# GET - GET ALL EMPLOYEES
# =======================================

@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=list[EmployeeResponse]
)
def get_all_employees(
    db: Session = Depends(get_db)
):

    employees = db.query(Employee).all()

    return employees


# =======================================
# GET - GET EMPLOYEE BY ID
# =======================================

@router.get(
    "/{employee_id}",
    status_code=status.HTTP_200_OK,
    response_model=EmployeeResponse
)
def get_employee_by_id(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if employee is None:

        raise EmployeeNotFoundEXception(employee_id)

    return employee


# =======================================
# PUT - UPDATE EMPLOYEE
# =======================================

@router.put(
    "/{employee_id}",
    status_code=status.HTTP_200_OK,
    response_model=EmployeeResponse
)
def update_employee(
    employee_id: int,
    employee_data: EmployeeUpdate,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if employee is None:

        raise EmployeeNotFoundEXception(employee_id)

    if employee_data.salary <= 0:

        raise InvalidEmployeeDataException(
            "Employee salary must be greater than zero"
        )

    department = db.query(Department).filter(
        Department.department_id == employee_data.department_id
    ).first()

    if department is None:

        raise InvalidDepartmentException(
            employee_data.department_id
        )

    employee.employee_name = employee_data.employee_name

    employee.salary = employee_data.salary

    employee.department_id = employee_data.department_id

    db.commit()

    db.refresh(employee)

    return employee


# =======================================
# DELETE - DELETE EMPLOYEE
# =======================================

@router.delete(
    "/{employee_id}",
    status_code=status.HTTP_200_OK
)
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db)
):

    employee = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()

    if employee is None:

        raise EmployeeNotFoundEXception(employee_id)

    db.delete(employee)

    db.commit()

    return {
        "message": "Employee deleted successfully"
    }