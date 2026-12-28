from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from database import Base


class Appointment(Base):
    __tablename__ = "appointments"

    appointment_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    appointment_date = Column(Date, nullable=False)
    doctor_name = Column(String(120), nullable=False)
    reason = Column(String(255), nullable=False)
    status = Column(String(30), nullable=False, default="Scheduled")

    patient_id = Column(Integer, ForeignKey("patients.patient_id", ondelete="CASCADE"), nullable=False, index=True,)
    patient = relationship("Patient", back_populates="appointments")