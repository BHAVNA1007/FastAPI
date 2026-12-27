from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Student(Base):
    __tablename__ = "students"

    student_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(120), nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)
    age = Column(Integer, nullable=False)
    department = Column(String(80), nullable=False, index=True)

    address = relationship(
        "Address",
        back_populates="student",
        uselist=False,
        cascade="all, delete-orphan",
    )