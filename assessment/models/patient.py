from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Patient(Base):
    __tablename__ = "patients"

    patient_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(120), nullable=False)
    email = Column(String(150), unique=True, nullable=False)
    phone = Column(String(25), nullable=False)
    age = Column(Integer, nullable=False)
    gender = Column(String(20), nullable=False)

    appointments = relationship("Appointment", back_populates="patient", cascade="all, delete-orphan",)