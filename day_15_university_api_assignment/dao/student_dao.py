from sqlalchemy.orm import Session
from models.address import Address
from models.student import Student


class StudentDAO:
    def __init__(self, db: Session):
        self.db = db

    def create(self, student: Student) -> Student:
        self.db.add(student)
        self.db.commit()
        self.db.refresh(student)
        return student

    def get_all(self) -> list[Student]:
        return self.db.query(Student).all()

    def get_by_id(self, student_id: int) -> Student | None:
        return self.db.query(Student).filter(Student.student_id == student_id).first()

    def get_by_email(self, email: str) -> Student | None:
        return self.db.query(Student).filter(Student.email == email).first()

    def get_by_department(self, department: str) -> list[Student]:
        return self.db.query(Student).filter(Student.department == department).all()

    def search_by_name(self, keyword: str) -> list[Student]:
        return self.db.query(Student).filter(Student.name.ilike(f"%{keyword}%")).all()

    def get_by_min_age(self, min_age: int) -> list[Student]:
        return self.db.query(Student).filter(Student.age >= min_age).all()

    def count_by_department(self, department: str) -> int:
        return self.db.query(Student).filter(Student.department == department).count()

    def filter_students(
        self,
        department: str | None = None,
        min_age: int | None = None,
        city: str | None = None,
    ) -> list[Student]:
        query = self.db.query(Student)
        if department:
            query = query.filter(Student.department == department)
        if min_age is not None:
            query = query.filter(Student.age >= min_age)
        if city:
            query = query.join(Address).filter(Address.city.ilike(f"%{city}%"))
        return query.all()

    def update(self, student: Student) -> Student:
        self.db.commit()
        self.db.refresh(student)
        return student

    def delete(self, student: Student) -> None:
        self.db.delete(student)
        self.db.commit()