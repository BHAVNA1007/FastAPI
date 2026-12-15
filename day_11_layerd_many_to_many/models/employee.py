from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base
from models.associations import employee_project_association


class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)

    projects = relationship(
        "Project",
        secondary=employee_project_association,
        back_populates="employees",
    )