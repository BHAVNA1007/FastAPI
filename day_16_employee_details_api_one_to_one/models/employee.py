from sqlalchemy import Column, Date, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Employee(Base):
    __tablename__ = "employees"

    employee_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(120), nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)
    department = Column(String(80), nullable=False, index=True)
    joining_date = Column(Date, nullable=False, index=True)

    details = relationship(
        "EmployeeDetails",
        back_populates="employee",
        uselist=False,
        cascade="all, delete-orphan",
    )