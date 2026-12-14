from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Profile(Base):
    __tablename__ = "profiles"

    id = Column(Integer, primary_key=True, index=True)
    bio = Column(String(255))
    phone = Column(String(15))

    house_no = Column(String(50))
    street = Column(String(100))
    city = Column(String(100))
    state = Column(String(100))
    pincode = Column(String(10))

    person_id = Column(
        Integer,
        ForeignKey("persons.id"),
        unique=True,
        nullable=False
    )

    person = relationship(
        "Person",
        back_populates="profile"
    )