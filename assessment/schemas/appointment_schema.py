from datetime import date
from pydantic import BaseModel, ConfigDict, Field


class AppointmentCreate(BaseModel):
    appointment_date: date
    doctor_name: str = Field(..., min_length=1, max_length=100)
    reason: str = Field(..., min_length=1, max_length=255)
    status: str = Field(default="Scheduled", min_length=1, max_length=30)


class AppointmentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    appointment_id: int
    appointment_date: date
    doctor_name: str
    reason: str
    status: str
    patient_id: int