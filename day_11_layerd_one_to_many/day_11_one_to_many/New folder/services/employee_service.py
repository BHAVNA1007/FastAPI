from sqlalchemy.orm import Session

from dao.employee_dao import EmployeeDAO
from dao.department_dao import DepartmentDAO

from exceptions.exceptions import (
    EmployeeNotFoundException,
    DepartmentNotFoundException
)


class EmployeeService:

    def __init__(self, db: Session):

        self.db = db

        self.employee_dao = EmployeeDAO(db)
        self.department_dao = DepartmentDAO(db)

    def create_employee(self, employee_data):

        try:

            department = self.department_dao.get_by_id(
                employee_data.department_id
            )

            if not department:

                raise DepartmentNotFoundException(
                    "Department does not exist"
                )

            new_employee = self.employee_dao.create(
                employee_data
            )

            employee_id = new_employee.employee_id

            self.db.commit()

            return self.employee_dao.get_by_id(employee_id)

        except Exception:

            self.db.rollback()
            raise

    def get_all_employees(self):

        return self.employee_dao.get_all()

    def get_employee_by_id(self, employee_id):

        employee = self.employee_dao.get_by_id(
            employee_id
        )

        if not employee:

            raise EmployeeNotFoundException(
                "Employee not found"
            )

        return employee

    def update_employee(self, employee_id, update_data):

        try:

            employee = self.employee_dao.get_by_id(
                employee_id
            )

            if not employee:

                raise EmployeeNotFoundException(
                    "Employee not found"
                )

            department = self.department_dao.get_by_id(
                update_data.department_id
            )

            if not department:

                raise DepartmentNotFoundException(
                    "Department does not exist"
                )

            self.employee_dao.update(
                employee,
                update_data
            )

            self.db.commit()

            return self.employee_dao.get_by_id(employee_id)

        except Exception:

            self.db.rollback()
            raise

    def delete_employee(self, employee_id):

        try:

            employee = self.employee_dao.get_by_id(
                employee_id
            )

            if not employee:

                raise EmployeeNotFoundException(
                    "Employee not found"
                )

            self.employee_dao.delete(employee)

            self.db.commit()

            return {
                "message": "Employee deleted successfully"
            }

        except Exception:

            self.db.rollback()
            raise