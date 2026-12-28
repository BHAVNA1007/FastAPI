from datetime import date
from sqlalchemy.orm import Session
from dao.appointment_dao import AppointmentDAO
from dao.patient_dao import PatientDAO
from exceptions.exception import (AppointmentNotFoundException,PatientNotFoundException,)
from models.appointment import Appointment
from schemas.appointment_schema import AppointmentCreate


class AppointmentService:
    def __init__(self, db: Session):
        self.appointment_dao = AppointmentDAO(db)
        self.patient_dao = PatientDAO(db)




    def book_appointment(self, patient_id: int, res: AppointmentCreate) -> Appointment:
        patient = self.patient_dao.get_by_id(patient_id)
        if not patient:
            raise PatientNotFoundException("Patient not found")

        appointment = Appointment(
            appointment_date=res.appointment_date,
            doctor_name=res.doctor_name,
            reason=res.reason,
            status=res.status,
            patient_id=patient_id,
        )
        return self.appointment_dao.create(appointment)

    def get_appointment_by_id(self, appointment_id: int) -> Appointment:
        appointment = self.appointment_dao.get_by_id(appointment_id)
        if not appointment:
            raise AppointmentNotFoundException("Appointment not found")
        return appointment

    def get_all_appointments(
        self,
        doctor_name: str,
        status: str,
        patient_id: int,
        appointment_date: date,
    ) -> list[Appointment]:
        return self.appointment_dao.get_all(
            doctor_name=doctor_name,
            status=status,
            patient_id=patient_id,
            appointment_date=appointment_date,
        )