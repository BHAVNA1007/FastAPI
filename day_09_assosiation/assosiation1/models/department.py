from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship


from database import Base

class Department(Base):

    __tablename__ = "departments"
    department_id : Mapped[int] = mapped_column(
        Integer,
        primary_key= True
    )

    department_name : Mapped[str] = mapped_column(
        String(100)
    )

    location : Mapped[str] = mapped_column(
        String(100)
    )


    #One-to-Many Relationship

    employees: Mapped[list["Employee"]] = relationship(
        back_populates= "department",
        #cascade="all, delete-orphan"
    )