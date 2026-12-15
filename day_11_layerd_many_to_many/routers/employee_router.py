from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.employee_schema import EmployeeCreate, EmployeeResponse, EmployeeUpdate
from services.employee_service import EmployeeService

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(data: EmployeeCreate, db: Session = Depends(get_db)):
    return EmployeeService(db).create_employee(data)


@router.get("/", response_model=list[EmployeeResponse])
def get_all_employees(db: Session = Depends(get_db)):
    return EmployeeService(db).get_all_employees()


@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    return EmployeeService(db).get_employee(employee_id)


@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, data: EmployeeUpdate, db: Session = Depends(get_db)):
    return EmployeeService(db).update_employee(employee_id, data)


@router.delete("/{employee_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int, db: Session = Depends(get_db)):
    EmployeeService(db).delete_employee(employee_id)


@router.post("/{employee_id}/projects/{project_id}", response_model=EmployeeResponse)
def assign_project_to_employee(employee_id: int, project_id: int, db: Session = Depends(get_db)):
    return EmployeeService(db).assign_project(employee_id, project_id)


@router.delete("/{employee_id}/projects/{project_id}", response_model=EmployeeResponse)
def remove_project_from_employee(employee_id: int, project_id: int, db: Session = Depends(get_db)):
    return EmployeeService(db).unassign_project(employee_id, project_id)