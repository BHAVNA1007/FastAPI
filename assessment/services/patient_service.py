from sqlalchemy.orm import Session
from dao.patient_dao import PatientDAO
from exceptions.exception import DuplicateEmailException, PatientNotFoundException
from models.patient import Patient
from schemas.patient_schema import PatientCreate


class PatientService:
    def __init__(self, db: Session):
        self.patient_dao = PatientDAO(db)

    def register_patient(self, payload: PatientCreate) -> Patient:
        if self.patient_dao.get_by_email(payload.email):
            raise DuplicateEmailException(f"Email already registered: {payload.email}")

        patient = Patient(
            name=payload.name,
            email=payload.email,
            phone=payload.phone,
            age=payload.age,
            gender=payload.gender,
        )
        return self.patient_dao.create(patient)

    def get_all_patients(self, name: str) -> list[Patient]:
        return self.patient_dao.get_all(name=name)

    def get_patient_by_id(self, patient_id: int) -> Patient:
        patient = self.patient_dao.get_by_id(patient_id)
        if not patient:
            raise PatientNotFoundException("Patient not found")
        return patient