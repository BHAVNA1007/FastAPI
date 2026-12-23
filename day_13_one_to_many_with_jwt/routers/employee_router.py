from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from createauth import get_current_user, role_required
from services.employee_service import EmployeeService
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate

router = APIRouter(
    prefix="/employees",
    # tags=["Employees"]
)


@router.get("/")
def get_employees(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return EmployeeService(db).get_all_employees()


@router.get("/{employee_id}")
def get_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return EmployeeService(db).get_employee_by_id(employee_id)


@router.post("/")
def create_employee(
    employee_data: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("admin", "hr"))
):
    return EmployeeService(db).create_employee(employee_data)


@router.put("/{employee_id}")
def update_employee(
    employee_id: int,
    update_data: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("admin", "hr"))
):
    return EmployeeService(db).update_employee(employee_id, update_data)


@router.delete("/{employee_id}")
def delete_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("admin"))
):
    return EmployeeService(db).delete_employee(employee_id)