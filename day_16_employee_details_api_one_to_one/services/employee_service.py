from datetime import date
from sqlalchemy.orm import Session
from dao.employee_dao import EmployeeDAO
from exceptions.exceptions import (
    EmailAlreadyExistsException,
    EmployeeNotFoundException,
    InvalidExperienceException,
)
from models.employee import Employee
from models.employee_details import EmployeeDetails
from schemas.employee_schema import (
    DepartmentCountResponse,
    EmployeeCreate,
    EmployeeUpdate,
)


class EmployeeService:
    def __init__(self, db: Session):
        self.employee_dao = EmployeeDAO(db)

    @staticmethod
    def _validate_experience(exp: int) -> None:
        if exp < 0:
            raise InvalidExperienceException("Experience cannot be negative")

    def get_all_employees(self) -> list[Employee]:
        return self.employee_dao.get_all()

    def get_employee_by_id(self, employee_id: int) -> Employee:
        employee = self.employee_dao.get_by_id(employee_id)
        if not employee:
            raise EmployeeNotFoundException(f"Employee not found with id {employee_id}")
        return employee

    def create_employee(self, payload: EmployeeCreate) -> Employee:
        if self.employee_dao.get_by_email(payload.email):
            raise EmailAlreadyExistsException(f"Email already exists: {payload.email}")

        if payload.details:
            self._validate_experience(payload.details.experience)

        employee = Employee(
            name=payload.name,
            email=payload.email,
            department=payload.department,
            joining_date=payload.joining_date,
        )
        if payload.details:
            employee.details = EmployeeDetails(
                date_of_birth=payload.details.date_of_birth,
                experience=payload.details.experience,
                phone=payload.details.phone,
                address=payload.details.address,
            )
        return self.employee_dao.create(employee)

    def update_employee(self, employee_id: int, payload: EmployeeUpdate) -> Employee:
        employee = self.get_employee_by_id(employee_id)

        if payload.email and payload.email != employee.email:
            if self.employee_dao.get_by_email(payload.email):
                raise EmailAlreadyExistsException(f"Email already exists: {payload.email}")
            employee.email = payload.email

        if payload.name is not None:
            employee.name = payload.name
        if payload.department is not None:
            employee.department = payload.department
        if payload.joining_date is not None:
            employee.joining_date = payload.joining_date

        if payload.details is not None:
            details_data = payload.details.model_dump(exclude_unset=True)
            if "experience" in details_data and details_data["experience"] is not None:
                self._validate_experience(details_data["experience"])

            if employee.details:
                for field, value in details_data.items():
                    setattr(employee.details, field, value)
            else:
                employee.details = EmployeeDetails(
                    date_of_birth=details_data.get("date_of_birth"),
                    experience=details_data.get("experience", 0),
                    phone=details_data.get("phone", ""),
                    address=details_data.get("address", ""),
                )

        return self.employee_dao.update(employee)

    def delete_employee(self, employee_id: int) -> None:
        employee = self.get_employee_by_id(employee_id)
        self.employee_dao.delete(employee)

    def delete_employee_by_email(self, email: str) -> None:
        employee = self.employee_dao.get_by_email(email)
        if not employee:
            raise EmployeeNotFoundException(f"Employee not found with email {email}")
        self.employee_dao.delete(employee)

    def get_by_department(self, department: str) -> list[Employee]:
        return self.employee_dao.get_by_department(department)

    def search_by_name(self, keyword: str) -> list[Employee]:
        return self.employee_dao.search_by_name(keyword)

    def get_joined_after(self, joining_date: date) -> list[Employee]:
        return self.employee_dao.get_joined_after(joining_date)

    def get_by_min_experience(self, min_exp: int) -> list[Employee]:
        self._validate_experience(min_exp)
        return self.employee_dao.get_by_min_experience(min_exp)

    def count_by_department(self, department: str) -> DepartmentCountResponse:
        count = self.employee_dao.count_by_department(department)
        return DepartmentCountResponse(department=department, count=count)