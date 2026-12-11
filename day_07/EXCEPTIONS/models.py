
from sqlalchemy import Integer, String, Numeric
from sqlalchemy.orm import Mapped, mapped_column
from database import Base


class Employee(Base):

    __tablename__ = "employee"
    emp_id: Mapped[int] = mapped_column(Integer, primary_key=True)
    emp_name: Mapped[str] = mapped_column(String(100))
    emp_age: Mapped[int] = mapped_column(Integer)
    emp_salary: Mapped[float] = mapped_column(Numeric(10, 2))