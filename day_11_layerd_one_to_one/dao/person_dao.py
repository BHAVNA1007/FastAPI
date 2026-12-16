from sqlalchemy.orm import Session

from models.person import Person


class PersonDAO:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, person_id: int) -> Person | None:
        return self.db.query(Person).filter(
            Person.id == person_id
        ).first()

    def get_by_email(self, email: str) -> Person | None:
        return self.db.query(Person).filter(
            Person.email == email
        ).first()

    def get_by_email_excluding_id(self, email: str, person_id: int) -> Person | None:
        return self.db.query(Person).filter(
            Person.email == email,
            Person.id != person_id
        ).first()

    def get_all(self) -> list[Person]:
        return self.db.query(Person).all()

    def create(self, new_person: Person) -> Person:
        self.db.add(new_person)
        self.db.commit()
        self.db.refresh(new_person)
        return new_person

    def update(self, person: Person, name: str, email: str) -> Person:
        person.name = name
        person.email = email
        self.db.commit()
        self.db.refresh(person)
        return person

    def delete(self, person: Person) -> None:
        self.db.delete(person)
        self.db.commit()