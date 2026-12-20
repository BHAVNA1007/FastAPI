from fastapi import APIRouter, Depends

from createauth import role_required
from models import User

router = APIRouter(prefix="/employee")




# Employee Dashboard
@router.get("/dashboard")
def employee_dashboard(
    current_user: User = Depends(role_required("employee"))
):
    return {
        "message": "Welcome to Employee Dashboard",
        "username": current_user.username,
        "role": current_user.role
    }





# View Own Profile
@router.get("/profile")
def employee_profile(
    current_user: User = Depends(role_required("employee"))
):
    return {
        "message": "Employee Profile",
        "username": current_user.username,
        "role": current_user.role
    }




# View Employee Details
@router.get("/details")
def employee_details(
    current_user: User = Depends(role_required("employee"))
):
    return {
        "message": "Employee can view their details",
        "username": current_user.username,
        "role": current_user.role
    }



