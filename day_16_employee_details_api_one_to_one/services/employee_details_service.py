from datetime import date
from sqlalchemy.orm import Session
from dao.employee_dao import EmployeeDAO
from dao.employee_details_dao import EmployeeDetailsDAO
from exceptions.exceptions import (
    EmployeeDetailsNotFoundException,
    EmployeeNotFoundException,
    InvalidExperienceException,
)
from models.employee_details import EmployeeDetails
from schemas.employee_details_schema import EmployeeDetailsUpdate


class EmployeeDetailsService:
    def __init__(self, db: Session):
        self.details_dao = EmployeeDetailsDAO(db)
        self.employee_dao = EmployeeDAO(db)

    def get_all_details(self) -> list[EmployeeDetails]:
        return self.details_dao.get_all()

    def get_by_dob_range(self, start_date: date, end_date: date) -> list[EmployeeDetails]:
        return self.details_dao.get_by_dob_range(start_date, end_date)

    def get_by_experience_range(self, min_exp: int, max_exp: int) -> list[EmployeeDetails]:
        if min_exp < 0 or max_exp < 0:
            raise InvalidExperienceException("Experience cannot be negative")
        return self.details_dao.get_by_experience_range(min_exp, max_exp)

    def get_details_by_employee_id(self, employee_id: int) -> EmployeeDetails:
        employee = self.employee_dao.get_by_id(employee_id)
        if not employee:
            raise EmployeeNotFoundException(f"Employee not found with id {employee_id}")
        if not employee.details:
            raise EmployeeDetailsNotFoundException(
                f"Employee details not found for employee {employee_id}"
            )
        return employee.details

    def upsert_employee_details(
        self, employee_id: int, payload: EmployeeDetailsUpdate
    ) -> EmployeeDetails:
        employee = self.employee_dao.get_by_id(employee_id)
        if not employee:
            raise EmployeeNotFoundException(f"Employee not found with id {employee_id}")

        data = payload.model_dump(exclude_unset=True)
        if "experience" in data and data["experience"] is not None:
            if data["experience"] < 0:
                raise InvalidExperienceException("Experience cannot be negative")

        if employee.details:
            for field, value in data.items():
                setattr(employee.details, field, value)
            details = employee.details
        else:
            details = EmployeeDetails(
                employee_id=employee_id,
                date_of_birth=data.get("date_of_birth"),
                experience=data.get("experience", 0),
                phone=data.get("phone", ""),
                address=data.get("address", ""),
            )
        return self.details_dao.save(details)