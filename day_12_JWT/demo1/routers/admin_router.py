from fastapi import APIRouter, Depends

from createauth import role_required
from models import User

router = APIRouter(prefix="/admin")


@router.get("/dashboard")
def admin_dashboard(
    current_user: User = Depends(role_required("admin"))
):
    return {
        "message": "Welcome to Admin Dashboard",
        "username": current_user.username,
        "role": current_user.role
    }


@router.get("/manage-users")
def manage_users(
    current_user: User = Depends(role_required("admin"))
):
    return {
        "message": "Admin can manage all users"
    }