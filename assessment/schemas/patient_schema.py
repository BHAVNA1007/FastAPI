from pydantic import BaseModel, ConfigDict, EmailStr, Field
from schemas.appointment_schema import AppointmentResponse


class PatientCreate(BaseModel):
    name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    phone: str = Field(..., min_length=5, max_length=12)
    age: int = Field(..., gt=0)
    gender: str = Field(..., min_length=1, max_length=20)


class PatientResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    patient_id: int
    name: str
    email: EmailStr
    phone: str
    age: int
    gender: str


class PatientWithAppointmentsResponse(PatientResponse):
    appointments: list[AppointmentResponse] = []