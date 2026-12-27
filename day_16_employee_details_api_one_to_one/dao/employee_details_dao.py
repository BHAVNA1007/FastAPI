from datetime import date
from sqlalchemy.orm import Session
from models.employee_details import EmployeeDetails


class EmployeeDetailsDAO:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> list[EmployeeDetails]:
        return self.db.query(EmployeeDetails).all()

    def get_by_dob_range(self, start_date: date, end_date: date) -> list[EmployeeDetails]:
        return (
            self.db.query(EmployeeDetails)
            .filter(
                EmployeeDetails.date_of_birth >= start_date,
                EmployeeDetails.date_of_birth <= end_date,
            )
            .all()
        )

    def get_by_experience_range(self, min_exp: int, max_exp: int) -> list[EmployeeDetails]:
        return (
            self.db.query(EmployeeDetails)
            .filter(
                EmployeeDetails.experience >= min_exp,
                EmployeeDetails.experience <= max_exp,
            )
            .all()
        )

    def get_by_employee_id(self, employee_id: int) -> EmployeeDetails | None:
        return (
            self.db.query(EmployeeDetails)
            .filter(EmployeeDetails.employee_id == employee_id)
            .first()
        )

    def save(self, details: EmployeeDetails) -> EmployeeDetails:
        self.db.add(details)
        self.db.commit()
        self.db.refresh(details)
        return details