
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from models.person import Person
from schemas.person import (
    PersonCreate,
    PersonUpdate,
    PersonResponse
)
from exceptions import (
    PersonNotFoundException,
    PersonAlreadyExistsException
)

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
    existing_person = db.query(Person).filter(
        Person.email == person.email
    ).first()

    if existing_person:
        raise PersonAlreadyExistsException(person.email)

    new_person = Person(
        name=person.name,
        email=person.email
    )

    db.add(new_person)
    db.commit()
    db.refresh(new_person)

    return new_person





# 2. Get All Persons
@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=list[PersonResponse]
)
def get_all_persons(db: Session = Depends(get_db)):

    persons = db.query(Person).all()

    return persons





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

    person = db.query(Person).filter(
        Person.id == person_id
    ).first()

    if not person:
        raise PersonNotFoundException(person_id)

    return person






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

    person = db.query(Person).filter(
        Person.id == person_id
    ).first()

    if not person:
        raise PersonNotFoundException(person_id)

    existing_person = db.query(Person).filter(
        Person.email == person_data.email,
        Person.id != person_id
    ).first()

    if existing_person:
        raise PersonAlreadyExistsException(person_data.email)

    person.name = person_data.name
    person.email = person_data.email

    db.commit()
    db.refresh(person)

    return person






# 5. Delete Person
@router.delete(
    "/{person_id}",
    status_code=status.HTTP_200_OK
)
def delete_person(
    person_id: int,
    db: Session = Depends(get_db)
):

    person = db.query(Person).filter(
        Person.id == person_id
    ).first()

    if not person:
        raise PersonNotFoundException(person_id)

    db.delete(person)
    db.commit()

    return {
        "message": "Person deleted successfully"
    }
