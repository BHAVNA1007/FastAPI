from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.person import (
    PersonCreate,
    PersonUpdate,
    PersonResponse
)
from services.person_service import PersonService

router = APIRouter(prefix="/persons", tags=["Persons"])


# 1. Create Person
@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=PersonResponse
)
def create_person(
    person: PersonCreate,
    db: Session = Depends(get_db)
):
    service = PersonService(db)
    return service.create_person(person)


# 2. Get All Persons
@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=list[PersonResponse]
)
def get_all_persons(db: Session = Depends(get_db)):
    service = PersonService(db)
    return service.get_all_persons()


# 3. Get Person By ID
@router.get(
    "/{person_id}",
    status_code=status.HTTP_200_OK,
    response_model=PersonResponse
)
def get_person_by_id(
    person_id: int,
    db: Session = Depends(get_db)
):
    service = PersonService(db)
    return service.get_person_by_id(person_id)


# 4. Update Person
@router.put(
    "/{person_id}",
    status_code=status.HTTP_200_OK,
    response_model=PersonResponse
)
def update_person(
    person_id: int,
    person_data: PersonUpdate,
    db: Session = Depends(get_db)
):
    service = PersonService(db)
    return service.update_person(person_id, person_data)


# 5. Delete Person
@router.delete(
    "/{person_id}",
    status_code=status.HTTP_200_OK
)
def delete_person(
    person_id: int,
    db: Session = Depends(get_db)
):
    service = PersonService(db)
    return service.delete_person(person_id)