from sqlalchemy.orm import Session, selectinload

from models.department import Department


class DepartmentDAO:

    def __init__(self, db: Session):

        self.db = db

    def create(self, department_data):

        department = Department()

        department.department_name = department_data.department_name
        department.location = department_data.location

        self.db.add(department)
        self.db.flush()

        return department

    def get_all(self):

        return (
            self.db.query(Department)
            .options(selectinload(Department.employees))
            .all()
        )

    def get_by_id(self, department_id):

        return (
            self.db.query(Department)
            .options(selectinload(Department.employees))
            .filter(
                Department.department_id == department_id
            )
            .first()
        )

    def get_by_name(self, department_name):

        return (
            self.db.query(Department)
            .filter(
                Department.department_name == department_name
            )
            .first()
        )

    def update(self, department, update_data):

        department.department_name = update_data.department_name
        department.location = update_data.location

        self.db.flush()

        return department

    def delete(self, department):

        self.db.delete(department)
        self.db.flush()