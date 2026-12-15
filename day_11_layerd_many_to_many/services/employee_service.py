from sqlalchemy.orm import Session
from dao.employee_dao import EmployeeDAO
from dao.project_dao import ProjectDAO
from exceptions.exceptions import AlreadyExistsException, NotFoundException
from models.employee import Employee
from schemas.employee_schema import EmployeeCreate, EmployeeUpdate


class EmployeeService:
    def __init__(self, db: Session):
        self.employee_dao = EmployeeDAO(db)
        self.project_dao = ProjectDAO(db)

    def create_employee(self, data: EmployeeCreate) -> Employee:
        if self.employee_dao.get_by_email(data.email):
            raise AlreadyExistsException(f"Employee with email '{data.email}' already exists")
        employee = Employee(name=data.name, email=data.email)
        return self.employee_dao.create(employee)

    def get_employee(self, employee_id: int) -> Employee:
        employee = self.employee_dao.get_by_id(employee_id)
        if not employee:
            raise NotFoundException(f"Employee with id {employee_id} not found")
        return employee

    def get_all_employees(self) -> list[Employee]:
        return self.employee_dao.get_all()

    def update_employee(self, employee_id: int, data: EmployeeUpdate) -> Employee:
        employee = self.get_employee(employee_id)
        if data.email and data.email != employee.email:
            if self.employee_dao.get_by_email(data.email):
                raise AlreadyExistsException(f"Employee with email '{data.email}' already exists")
            employee.email = data.email
        if data.name is not None:
            employee.name = data.name
        return self.employee_dao.update(employee)

    def delete_employee(self, employee_id: int) -> None:
        employee = self.get_employee(employee_id)
        self.employee_dao.delete(employee)

    def assign_project(self, employee_id: int, project_id: int) -> Employee:
        employee = self.get_employee(employee_id)
        project = self.project_dao.get_by_id(project_id)
        if not project:
            raise NotFoundException(f"Project with id {project_id} not found")
        return self.employee_dao.add_project(employee, project)

    def unassign_project(self, employee_id: int, project_id: int) -> Employee:
        employee = self.get_employee(employee_id)
        project = self.project_dao.get_by_id(project_id)
        if not project:
            raise NotFoundException(f"Project with id {project_id} not found")
        return self.employee_dao.remove_project(employee, project)