from datetime import date
from pydantic import BaseModel, ConfigDict, Field


class EmployeeDetailsBase(BaseModel):
    date_of_birth: date
    experience: int
    phone: str = Field(..., min_length=5, max_length=25)
    address: str = Field(..., min_length=1, max_length=255)


class EmployeeDetailsCreate(EmployeeDetailsBase):
    pass


class EmployeeDetailsUpdate(BaseModel):
    date_of_birth: date | None = None
    experience: int | None = None
    phone: str | None = Field(default=None, min_length=5, max_length=25)
    address: str | None = Field(default=None, min_length=1, max_length=255)


class EmployeeDetailsResponse(EmployeeDetailsBase):
    model_config = ConfigDict(from_attributes=True)

    details_id: int
    employee_id: int