from sqlalchemy.orm import Session

from dao.department_dao import DepartmentDAO

from exceptions.exceptions import (
    DepartmentNotFoundException,
    DepartmentAlreadyExistsException
)


class DepartmentService:

    def __init__(self, db: Session):
        self.db = db
        self.department_dao = DepartmentDAO(db)

    def create_department(self, department_data):

        try:

            existing = self.department_dao.get_by_name(
                department_data.department_name
            )

            if existing:

                raise DepartmentAlreadyExistsException(
                    "Department already exists"
                )

            new_department = self.department_dao.create(
                department_data
            )

            department_id = new_department.department_id

            self.db.commit()

            return self.department_dao.get_by_id(department_id)

        except Exception:

            self.db.rollback()
            raise

    def get_all_departments(self):

        return self.department_dao.get_all()

    def get_department_by_id(self, department_id):

        department = self.department_dao.get_by_id(
            department_id
        )

        if not department:

            raise DepartmentNotFoundException(
                "Department not found"
            )

        return department

    def update_department(self, department_id, update_data):

        try:

            department = self.department_dao.get_by_id(
                department_id
            )

            if not department:

                raise DepartmentNotFoundException(
                    "Department not found"
                )

            existing = self.department_dao.get_by_name(
                update_data.department_name
            )

            if (
                existing
                and existing.department_id != department_id
            ):

                raise DepartmentAlreadyExistsException(
                    "Department name already exists"
                )

            self.department_dao.update(
                department,
                update_data
            )

            self.db.commit()

            return self.department_dao.get_by_id(department_id)

        except Exception:

            self.db.rollback()
            raise

    def delete_department(self, department_id):

        try:

            department = self.department_dao.get_by_id(
                department_id
            )

            if not department:

                raise DepartmentNotFoundException(
                    "Department not found"
                )

            self.department_dao.delete(department)

            self.db.commit()

            return {
                "message": "Department deleted successfully"
            }

        except Exception:

            self.db.rollback()
            raise