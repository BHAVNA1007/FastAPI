from sqlalchemy.orm import Session
from dao.student_dao import StudentDAO
from exceptions.exceptions import (
    EmailAlreadyExistsException,
    InvalidAgeException,
    StudentNotFoundException,
)
from models.address import Address
from models.student import Student
from schemas.student_schema import DepartmentCountResponse, StudentCreate, StudentUpdate


class StudentService:
    def __init__(self, db: Session):
        self.student_dao = StudentDAO(db)

    @staticmethod
    def _validate_age(age: int) -> None:
        if age < 16:
            raise InvalidAgeException("Student age must be at least 16")

    def get_all_students(self) -> list[Student]:
        return self.student_dao.get_all()

    def get_student_by_id(self, student_id: int) -> Student:
        student = self.student_dao.get_by_id(student_id)
        if not student:
            raise StudentNotFoundException(f"Student not found with id {student_id}")
        return student

    def create_student(self, payload: StudentCreate) -> Student:
        self._validate_age(payload.age)
        if self.student_dao.get_by_email(payload.email):
            raise EmailAlreadyExistsException(f"Email already exists: {payload.email}")

        student = Student(
            name=payload.name,
            email=payload.email,
            age=payload.age,
            department=payload.department,
        )
        if payload.address:
            student.address = Address(
                city=payload.address.city,
                state=payload.address.state,
                street=payload.address.street,
                pin_code=payload.address.pin_code,
            )
        return self.student_dao.create(student)

    def update_student(self, student_id: int, payload: StudentUpdate) -> Student:
        student = self.get_student_by_id(student_id)

        if payload.age is not None:
            self._validate_age(payload.age)
            student.age = payload.age

        if payload.email and payload.email != student.email:
            if self.student_dao.get_by_email(payload.email):
                raise EmailAlreadyExistsException(f"Email already exists: {payload.email}")
            student.email = payload.email

        if payload.name is not None:
            student.name = payload.name
        if payload.department is not None:
            student.department = payload.department

        if payload.address is not None:
            addr_data = payload.address.model_dump(exclude_unset=True)
            if student.address:
                for field, value in addr_data.items():
                    setattr(student.address, field, value)
            else:
                student.address = Address(
                    city=addr_data.get("city", ""),
                    state=addr_data.get("state", ""),
                    street=addr_data.get("street", ""),
                    pin_code=addr_data.get("pin_code", ""),
                )

        return self.student_dao.update(student)

    def delete_student(self, student_id: int) -> None:
        student = self.get_student_by_id(student_id)
        self.student_dao.delete(student)

    def delete_student_by_email(self, email: str) -> None:
        student = self.student_dao.get_by_email(email)
        if not student:
            raise StudentNotFoundException(f"Student not found with email {email}")
        self.student_dao.delete(student)

    def get_by_department(self, department: str) -> list[Student]:
        return self.student_dao.get_by_department(department)

    def search_by_name(self, keyword: str) -> list[Student]:
        return self.student_dao.search_by_name(keyword)

    def get_by_min_age(self, min_age: int) -> list[Student]:
        return self.student_dao.get_by_min_age(min_age)

    def count_by_department(self, department: str) -> DepartmentCountResponse:
        count = self.student_dao.count_by_department(department)
        return DepartmentCountResponse(department=department, count=count)

    def filter_students(
        self,
        department: str | None = None,
        min_age: int | None = None,
        city: str | None = None,
    ) -> list[Student]:
        return self.student_dao.filter_students(department=department, min_age=min_age, city=city)