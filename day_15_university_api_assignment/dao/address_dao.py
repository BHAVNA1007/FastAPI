from sqlalchemy.orm import Session
from models.address import Address


class AddressDAO:
    def __init__(self, db: Session):
        self.db = db

    def get_all(self) -> list[Address]:
        return self.db.query(Address).all()

    def get_by_city(self, city: str) -> list[Address]:
        return self.db.query(Address).filter(Address.city.ilike(f"%{city}%")).all()

    def get_by_student_id(self, student_id: int) -> Address | None:
        return self.db.query(Address).filter(Address.student_id == student_id).first()

    def save(self, address: Address) -> Address:
        self.db.add(address)
        self.db.commit()
        self.db.refresh(address)
        return address