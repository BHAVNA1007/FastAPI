from sqlalchemy.orm import Session
from dao.address_dao import AddressDAO
from dao.student_dao import StudentDAO
from exceptions.exceptions import AddressNotFoundException, StudentNotFoundException
from models.address import Address
from schemas.address_schema import AddressUpdate


class AddressService:
    def __init__(self, db: Session):
        self.address_dao = AddressDAO(db)
        self.student_dao = StudentDAO(db)

    def get_all_addresses(self) -> list[Address]:
        return self.address_dao.get_all()

    def get_by_city(self, city: str) -> list[Address]:
        return self.address_dao.get_by_city(city)

    def get_student_address(self, student_id: int) -> Address:
        student = self.student_dao.get_by_id(student_id)
        if not student:
            raise StudentNotFoundException(f"Student not found with id {student_id}")
        if not student.address:
            raise AddressNotFoundException(f"Address not found for student {student_id}")
        return student.address

    def upsert_student_address(self, student_id: int, payload: AddressUpdate) -> Address:
        student = self.student_dao.get_by_id(student_id)
        if not student:
            raise StudentNotFoundException(f"Student not found with id {student_id}")

        data = payload.model_dump(exclude_unset=True)
        if student.address:
            for field, value in data.items():
                setattr(student.address, field, value)
            address = student.address
        else:
            address = Address(
                student_id=student_id,
                city=data.get("city", ""),
                state=data.get("state", ""),
                street=data.get("street", ""),
                pin_code=data.get("pin_code", ""),
            )
        return self.address_dao.save(address)