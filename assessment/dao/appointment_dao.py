from datetime import date
from sqlalchemy.orm import Session
from models.appointment import Appointment


class AppointmentDAO:
    def __init__(self, db: Session):
        self.db = db

    def create(self, appointment: Appointment) -> Appointment:
        self.db.add(appointment)
        self.db.commit()
        self.db.refresh(appointment)
        return appointment

    def get_by_id(self, appointment_id: int) -> Appointment | None:
        return (
            self.db.query(Appointment)
            .filter(Appointment.appointment_id == appointment_id)
            .first()
        )

    def get_all(self, doctor_name: str ,status: str , patient_id: int, appointment_date: date,) -> list[Appointment]:
        
        query = self.db.query(Appointment)
        if doctor_name:
            query = query.filter(Appointment.doctor_name.ilike(f"%{doctor_name}%"))
        if status:
            query = query.filter(Appointment.status == status)
        if patient_id is not None:
            query = query.filter(Appointment.patient_id == patient_id)
        if appointment_date is not None:
            query = query.filter(Appointment.appointment_date == appointment_date)
        return query.all()