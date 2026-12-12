from sqlalchemy import Integer, String, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship


from database import Base

class Employee(Base):

    __tablename__ = "employees"

    employee_id : Mapped[int] = mapped_column(
        Integer, 
        primary_key=True,
        #index=True
    ) 


    employee_name: Mapped[str] = mapped_column(
        String(100)
    )

    salary: Mapped[float] = mapped_column(
        Float
    )


    department_id: Mapped[int] = mapped_column(
        ForeignKey("departments.department_id")
    )


    # many-to-one relationship

    department: Mapped["Department"] = relationship(
        back_populates="employees"
    )
