from sqlalchemy.orm import Session
from models.employee import Employee
from models.project import Project


class EmployeeDAO:
    def __init__(self, db: Session):
        self.db = db

    def create(self, employee: Employee) -> Employee:
        self.db.add(employee)
        self.db.commit()
        self.db.refresh(employee)
        return employee

    def get_by_id(self, employee_id: int) -> Employee | None:
        return self.db.query(Employee).filter(Employee.id == employee_id).first()

    def get_by_email(self, email: str) -> Employee | None:
        return self.db.query(Employee).filter(Employee.email == email).first()

    def get_all(self) -> list[Employee]:
        return self.db.query(Employee).all()

    def update(self, employee: Employee) -> Employee:
        self.db.commit()
        self.db.refresh(employee)
        return employee

    def delete(self, employee: Employee) -> None:
        self.db.delete(employee)
        self.db.commit()

    def add_project(self, employee: Employee, project: Project) -> Employee:
        if project not in employee.projects:
            employee.projects.append(project)
            self.db.commit()
            self.db.refresh(employee)
        return employee

    def remove_project(self, employee: Employee, project: Project) -> Employee:
        if project in employee.projects:
            employee.projects.remove(project)
            self.db.commit()
            self.db.refresh(employee)
        return employee