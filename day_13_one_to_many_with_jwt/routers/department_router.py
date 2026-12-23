from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from createauth import get_current_user, role_required
from services.department_service import DepartmentService
from schemas.department_schema import DepartmentCreate, DepartmentUpdate

router = APIRouter(
    prefix="/departments",
    # tags=["Departments"]
)


@router.get("/")
def get_departments(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return DepartmentService(db).get_all_departments()


@router.get("/{department_id}")
def get_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return DepartmentService(db).get_department_by_id(department_id)


@router.post("/")
def create_department(
    department_data: DepartmentCreate,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("admin"))
):
    return DepartmentService(db).create_department(department_data)


@router.put("/{department_id}")
def update_department(
    department_id: int,
    update_data: DepartmentUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("admin", "hr"))
):
    return DepartmentService(db).update_department(department_id, update_data)


@router.delete("/{department_id}")
def delete_department(
    department_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(role_required("admin"))
):
    return DepartmentService(db).delete_department(department_id)