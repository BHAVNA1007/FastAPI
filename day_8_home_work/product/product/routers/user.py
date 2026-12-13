from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from schemas import UserResponse, UserSchemas
from database import get_db
from model import Product,User

router = APIRouter(
    prefix="/user",
)

@router.get("/", response_model=list[UserResponse],status_code=status.HTTP_200_OK)
def get_user(db: Session = Depends(get_db)):
    users=db.query(User).all()
    return users

@router.post("/",response_model=UserResponse,status_code=status.HTTP_201_CREATED)
def create_user(user :UserSchemas, db: Session = Depends(get_db)):
    user=User(id=user.id,name=user.name,address=user.address,password=user.password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

@router.put("/{id}",response_model=UserResponse,status_code=status.HTTP_200_OK)
def update_user(id: int, user :UserSchemas, db: Session = Depends(get_db)):
    ex_user=db.query(User).filter(User.id==id).first()
    if ex_user:
        ex_user.name=user.name
        ex_user.address=user.address
        ex_user.password=user.password
        db.commit()
        db.refresh(ex_user)
        return ex_user
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)

@router.get("/{id}",response_model=UserResponse,status_code=status.HTTP_200_OK)
def get_user(id: int, db: Session = Depends(get_db)):
    user=db.query(User).filter(User.id==id).first()
    if user is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return user

@router.delete("/{id}",status_code=status.HTTP_200_OK)
def delete_user(id:int,db: Session = Depends(get_db)):
    user=db.query(User).filter(User.id==id).first()
    if user:
        db.delete(user)
        db.commit()
        return {"message":"User deleted"}
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
