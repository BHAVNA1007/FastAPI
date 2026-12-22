from sqlalchemy.orm import Session, joinedload

from models.employee import Employee


class EmployeeDAO:

    def __init__(self, db: Session):

        self.db = db

    def create(self, employee_data):

        employee = Employee()

        employee.employee_name = employee_data.employee_name
        employee.salary = employee_data.salary
        employee.department_id = employee_data.department_id

        self.db.add(employee)
        self.db.flush()

        return employee

    def get_all(self):

        return (
            self.db.query(Employee)
            .options(joinedload(Employee.department))
            .all()
        )

    def get_by_id(self, employee_id):

        return (
            self.db.query(Employee)
            .options(joinedload(Employee.department))
            .filter(
                Employee.employee_id == employee_id
            )
            .first()
        )

    def update(self, employee, update_data):

        employee.employee_name = update_data.employee_name
        employee.salary = update_data.salary
        employee.department_id = update_data.department_id

        self.db.flush()

        return employee

    def delete(self, employee):

        self.db.delete(employee)
        self.db.flush()