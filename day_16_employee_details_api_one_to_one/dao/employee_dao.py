from datetime import date
from sqlalchemy.orm import Session
from models.employee import Employee
from models.employee_details import EmployeeDetails


class EmployeeDAO:
    def __init__(self, db: Session):
        self.db = db

    def create(self, employee: Employee) -> Employee:
        self.db.add(employee)
        self.db.commit()
        self.db.refresh(employee)
        return employee

    def get_all(self) -> list[Employee]:
        return self.db.query(Employee).all()

    def get_by_id(self, employee_id: int) -> Employee | None:
        return self.db.query(Employee).filter(Employee.employee_id == employee_id).first()

    def get_by_email(self, email: str) -> Employee | None:
        return self.db.query(Employee).filter(Employee.email == email).first()

    def get_by_department(self, department: str) -> list[Employee]:
        return self.db.query(Employee).filter(Employee.department == department).all()

    def search_by_name(self, keyword: str) -> list[Employee]:
        return self.db.query(Employee).filter(Employee.name.ilike(f"%{keyword}%")).all()

    def get_joined_after(self, joining_date: date) -> list[Employee]:
        return self.db.query(Employee).filter(Employee.joining_date > joining_date).all()

    def get_by_min_experience(self, min_exp: int) -> list[Employee]:
        return (
            self.db.query(Employee)
            .join(EmployeeDetails)
            .filter(EmployeeDetails.experience >= min_exp)
            .all()
        )

    def count_by_department(self, department: str) -> int:
        return self.db.query(Employee).filter(Employee.department == department).count()

    def update(self, employee: Employee) -> Employee:
        self.db.commit()
        self.db.refresh(employee)
        return employee

    def delete(self, employee: Employee) -> None:
        self.db.delete(employee)
        self.db.commit()