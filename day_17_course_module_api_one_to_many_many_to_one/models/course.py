from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Course(Base):
    __tablename__ = "courses"

    course_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(150), nullable=False, index=True)
    category = Column(String(80), nullable=False, index=True)
    duration = Column(Integer, nullable=False, index=True)

    modules = relationship(
        "Module",
        back_populates="course",
        cascade="all, delete-orphan",
    )