from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class EmployeeDetails(Base):
    __tablename__ = "employee_details"

    details_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    date_of_birth = Column(Date, nullable=False, index=True)
    experience = Column(Integer, nullable=False, index=True)
    phone = Column(String(25), nullable=False)
    address = Column(String(255), nullable=False)

    employee_id = Column(
        Integer,
        ForeignKey("employees.employee_id", ondelete="CASCADE"),
        unique=True,
        nullable=False,
    )
    employee = relationship("Employee", back_populates="details")