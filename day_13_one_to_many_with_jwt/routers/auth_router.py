from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models.user import User
from schemas.auth_schema import LoginRequest, RegisterRequest
from createauth import create_access_token

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

ALLOWED_ROLES = {"admin", "hr", "user"}


@router.post("/register")
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db)
):
    role = request.role.lower()
    if role not in ALLOWED_ROLES:
        raise HTTPException(status_code=400, detail="Invalid role")

    existing = db.query(User).filter(User.username == request.username).first()
    if existing:
        raise HTTPException(status_code=409, detail="Username already exists")

    try:
        user = User(
            username=request.username,
            password=request.password,
            role=role
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    except Exception:
        db.rollback()
        raise

    return {
        "message": "User registered successfully",
        "user_id": user.user_id,
        "username": user.username,
        "role": user.role
    }


@router.post("/login")
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.username == request.username).first()

    if user is None or user.password != request.password:
        raise HTTPException(
            status_code=401,
            detail="Invalid Username or Password"
        )

    token = create_access_token(user.username, user.role)

    return {
        "message": "Login Successful",
        "access_token": token,
        "token_type": "bearer",
        "role": user.role
    }