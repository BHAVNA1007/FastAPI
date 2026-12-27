from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Address(Base):
    __tablename__ = "addresses"

    address_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    city = Column(String(100), nullable=False, index=True)
    state = Column(String(100), nullable=False)
    street = Column(String(200), nullable=False)
    pin_code = Column(String(20), nullable=False)

    student_id = Column(
        Integer,
        ForeignKey("students.student_id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
    )
    student = relationship("Student", back_populates="address")