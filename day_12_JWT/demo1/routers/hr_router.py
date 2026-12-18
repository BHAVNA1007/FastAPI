from fastapi import APIRouter, Depends

from createauth import role_required
from models import User

router = APIRouter(prefix="/hr")


# HR Dashboard
@router.get("/dashboard")
def hr_dashboard(
    current_user: User = Depends(role_required("hr"))
):
    return {
        "message": "Welcome to HR Dashboard",
        "username": current_user.username,
        "role": current_user.role
    }


# Manage Employees
@router.get("/manage-employees")
def manage_employees(
    current_user: User = Depends(role_required("hr"))
):
    return {
        "message": "HR can manage employees",
        "username": current_user.username,
        "role": current_user.role
    }


# View Employee Records
@router.get("/employee-records")
def employee_records(
    current_user: User = Depends(role_required("hr"))
):
    return {
        "message": "HR can view employee records",
        "username": current_user.username,
        "role": current_user.role
    }