from sqlalchemy.orm import Session

from dao.person_dao import PersonDAO
from exceptions import (
    PersonNotFoundException,
    PersonAlreadyExistsException
)
from models.person import Person
from schemas.person import PersonCreate, PersonUpdate


class PersonService:
    def __init__(self, db: Session):
        self.person_dao = PersonDAO(db)

    def create_person(self, person: PersonCreate) -> Person:
        existing_person = self.person_dao.get_by_email(person.email)
        if existing_person:
            raise PersonAlreadyExistsException(person.email)

        new_person = Person(
            name=person.name,
            email=person.email
        )
        return self.person_dao.create(new_person)

    def get_all_persons(self) -> list[Person]:
        return self.person_dao.get_all()

    def get_person_by_id(self, person_id: int) -> Person:
        person = self.person_dao.get_by_id(person_id)
        if not person:
            raise PersonNotFoundException(person_id)
        return person

    def update_person(self, person_id: int, person_data: PersonUpdate) -> Person:
        person = self.person_dao.get_by_id(person_id)
        if not person:
            raise PersonNotFoundException(person_id)

        existing_person = self.person_dao.get_by_email_excluding_id(
            person_data.email,
            person_id
        )
        if existing_person:
            raise PersonAlreadyExistsException(person_data.email)

        return self.person_dao.update(
            person=person,
            name=person_data.name,
            email=person_data.email
        )

    def delete_person(self, person_id: int) -> dict:
        person = self.person_dao.get_by_id(person_id)
        if not person:
            raise PersonNotFoundException(person_id)

        self.person_dao.delete(person)
        return {
            "message": "Person deleted successfully"
        }