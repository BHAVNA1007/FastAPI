from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from database import get_db
from schemas.appointment_schema import AppointmentCreate, AppointmentResponse
from schemas.patient_schema import (PatientCreate, PatientResponse, PatientWithAppointmentsResponse,)
from services.appointment_service import AppointmentService
from services.patient_service import PatientService

router = APIRouter(prefix="/patients")


def book_appointment(patient_id: int,payload: AppointmentCreate,db: Session = Depends(get_db),):
    return AppointmentService(db).book_appointment(patient_id, payload)

@router.post("", response_model=PatientResponse, status_code=status.HTTP_201_CREATED)
def register_patient(payload: PatientCreate, db: Session = Depends(get_db)):
    return PatientService(db).register_patient(payload)


@router.get("/{patient_id}", response_model=PatientWithAppointmentsResponse)
def get_patient_by_id(patient_id: int, db: Session = Depends(get_db)):
    return PatientService(db).get_patient_by_id(patient_id)


