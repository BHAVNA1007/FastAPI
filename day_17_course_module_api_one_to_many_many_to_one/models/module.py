from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Module(Base):
    __tablename__ = "modules"

    module_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(150), nullable=False, index=True)
    difficulty = Column(String(50), nullable=False, index=True)
    duration = Column(Integer, nullable=False, index=True)

    course_id = Column(
        Integer,
        ForeignKey("courses.course_id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    course = relationship("Course", back_populates="modules")