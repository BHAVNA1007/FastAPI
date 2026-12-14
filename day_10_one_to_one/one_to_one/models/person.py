from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Person(Base):
    __tablename__ = "persons"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False)

    profile = relationship(
        "Profile",
        back_populates="person",
        uselist=False,
        cascade="all, delete-orphan"
    )