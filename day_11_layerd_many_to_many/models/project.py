from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base
from models.associations import employee_project_association


class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(150), unique=True, nullable=False, index=True)
    description = Column(String(255), nullable=True)

    employees = relationship(
        "Employee",
        secondary=employee_project_association,
        back_populates="projects",
    )