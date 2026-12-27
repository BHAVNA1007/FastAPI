from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session
from database import get_db
from fastapi.responses import Response, JSONResponse
from fastapi.encoders import jsonable_encoder

from schemas.address_schema import AddressResponse, AddressUpdate
from schemas.student_schema import (
    DepartmentCountResponse,
    StudentCreate,
    StudentResponse,
    StudentUpdate,
)
from services.address_service import AddressService
from services.student_service import StudentService

router = APIRouter(prefix="/students", tags=["Students"])


def _list_or_204(items: list, response_model_cls):
    if not items:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    payload = [response_model_cls.model_validate(item) for item in items]
    return JSONResponse(status_code=status.HTTP_200_OK, content=jsonable_encoder(payload))


@router.get("")
def get_all_students(db: Session = Depends(get_db)):
    students = StudentService(db).get_all_students()
    return _list_or_204(students, StudentResponse)


@router.get("/department/{department}")
def get_students_by_department(department: str, db: Session = Depends(get_db)):
    students = StudentService(db).get_by_department(department)
    return _list_or_204(students, StudentResponse)


@router.get("/name/{keyword}")
def search_students_by_name(keyword: str, db: Session = Depends(get_db)):
    students = StudentService(db).search_by_name(keyword)
    return _list_or_204(students, StudentResponse)


@router.get("/age")
def get_students_by_min_age(minAge: int = Query(...), db: Session = Depends(get_db)):
    students = StudentService(db).get_by_min_age(minAge)
    return _list_or_204(students, StudentResponse)

@router.get("/count/{department}", response_model=DepartmentCountResponse)
def count_students_by_department(department: str, db: Session = Depends(get_db)):
    return StudentService(db).count_by_department(department)


@router.get("/filter")
def filter_students(
    department: str | None = None,
    minAge: int | None = None,
    city: str | None = None,
    db: Session = Depends(get_db),
):
    students = StudentService(db).filter_students(
        department=department, min_age=minAge, city=city
    )
    return _list_or_204(students, StudentResponse)


@router.get("/{student_id}", response_model=StudentResponse)
def get_student_by_id(student_id: int, db: Session = Depends(get_db)):
    return StudentService(db).get_student_by_id(student_id)


@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
def create_student(payload: StudentCreate, db: Session = Depends(get_db)):
    return StudentService(db).create_student(payload)


@router.put("/{student_id}", response_model=StudentResponse)
def update_student(student_id: int, payload: StudentUpdate, db: Session = Depends(get_db)):
    return StudentService(db).update_student(student_id, payload)


@router.delete("/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    StudentService(db).delete_student(student_id)


@router.delete("/email/{email}", status_code=status.HTTP_200_OK)
def delete_student_by_email(email: str, db: Session = Depends(get_db)):
    StudentService(db).delete_student_by_email(email)
    return {"message": f"Student with email '{email}' deleted successfully"}


@router.get("/{student_id}/address", response_model=AddressResponse)
def get_student_address(student_id: int, db: Session = Depends(get_db)):
    return AddressService(db).get_student_address(student_id)


@router.put("/{student_id}/address", response_model=AddressResponse)
def update_student_address(
    student_id: int, payload: AddressUpdate, db: Session = Depends(get_db)
):
    return AddressService(db).upsert_student_address(student_id, payload)