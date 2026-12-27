from datetime import date
from fastapi import APIRouter, Depends, Query, Response, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from database import get_db
from schemas.employee_details_schema import (
    EmployeeDetailsResponse,
    EmployeeDetailsUpdate,
)
from schemas.employee_schema import (
    DepartmentCountResponse,
    EmployeeCreate,
    EmployeeResponse,
    EmployeeUpdate,
)
from services.employee_details_service import EmployeeDetailsService
from services.employee_service import EmployeeService

router = APIRouter(prefix="/employees", tags=["Employees"])


def _list_or_204(items: list, response_model_cls):
    if not items:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    payload = [response_model_cls.model_validate(item) for item in items]
    return JSONResponse(status_code=status.HTTP_200_OK, content=jsonable_encoder(payload))


@router.get("")
def get_all_employees(db: Session = Depends(get_db)):
    employees = EmployeeService(db).get_all_employees()
    return _list_or_204(employees, EmployeeResponse)


@router.get("/department/{department}")
def get_employees_by_department(department: str, db: Session = Depends(get_db)):
    employees = EmployeeService(db).get_by_department(department)
    return _list_or_204(employees, EmployeeResponse)


@router.get("/name/{keyword}")
def search_employees_by_name(keyword: str, db: Session = Depends(get_db)):
    employees = EmployeeService(db).search_by_name(keyword)
    return _list_or_204(employees, EmployeeResponse)


@router.get("/joined-after")
def get_employees_joined_after(
    date_param: date = Query(..., alias="date"),
    db: Session = Depends(get_db),
):
    employees = EmployeeService(db).get_joined_after(date_param)
    return _list_or_204(employees, EmployeeResponse)


@router.get("/experience")
def get_employees_by_min_experience(
    minExp: int = Query(...),
    db: Session = Depends(get_db),
):
    employees = EmployeeService(db).get_by_min_experience(minExp)
    return _list_or_204(employees, EmployeeResponse)


@router.get("/count/{department}", response_model=DepartmentCountResponse)
def count_employees_by_department(department: str, db: Session = Depends(get_db)):
    return EmployeeService(db).count_by_department(department)


@router.delete("/email/{email}", status_code=status.HTTP_200_OK)
def delete_employee_by_email(email: str, db: Session = Depends(get_db)):
    EmployeeService(db).delete_employee_by_email(email)
    return {"message": f"Employee with email '{email}' deleted successfully"}


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee_by_id(employee_id: int, db: Session = Depends(get_db)):
    return EmployeeService(db).get_employee_by_id(employee_id)


@router.post("", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(payload: EmployeeCreate, db: Session = Depends(get_db)):
    return EmployeeService(db).create_employee(payload)


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, payload: EmployeeUpdate, db: Session = Depends(get_db)):
    return EmployeeService(db).update_employee(employee_id, payload)


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    EmployeeService(db).delete_employee(employee_id)


@router.get("/{employee_id}/details", response_model=EmployeeDetailsResponse)
def get_employee_details(employee_id: int, db: Session = Depends(get_db)):
    return EmployeeDetailsService(db).get_details_by_employee_id(employee_id)


@router.put("/{employee_id}/details", response_model=EmployeeDetailsResponse)
def update_employee_details(
    employee_id: int,
    payload: EmployeeDetailsUpdate,
    db: Session = Depends(get_db),
):
    return EmployeeDetailsService(db).upsert_employee_details(employee_id, payload)