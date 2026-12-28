from sqlalchemy.orm import Session
from models.patient import Patient


class PatientDAO:
    def __init__(self, db: Session):
        self.db = db

    def create(self, patient: Patient) -> Patient:
        self.db.add(patient)
        self.db.commit()
        self.db.refresh(patient)
        return patient

    def get_all(self, name: str | None = None) -> list[Patient]:
        query = self.db.query(Patient)
        if name:
            query = query.filter(Patient.name.ilike(f"%{name}%"))
        return query.all()

    def get_by_id(self, patient_id: int) -> Patient | None:
        return self.db.query(Patient).filter(Patient.patient_id == patient_id).first()

    def get_by_email(self, email: str) -> Patient | None:
        return self.db.query(Patient).filter(Patient.email == email).first()