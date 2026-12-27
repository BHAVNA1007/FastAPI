from datetime import date
from pydantic import BaseModel, ConfigDict, EmailStr, Field
from schemas.employee_details_schema import (
    EmployeeDetailsCreate,
    EmployeeDetailsResponse,
    EmployeeDetailsUpdate,
)


class EmployeeCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    email: EmailStr
    department: str = Field(..., min_length=1, max_length=80)
    joining_date: date
    details: EmployeeDetailsCreate | None = None


class EmployeeUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=120)
    email: EmailStr | None = None
    department: str | None = Field(default=None, min_length=1, max_length=80)
    joining_date: date | None = None
    details: EmployeeDetailsUpdate | None = None


class EmployeeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    employee_id: int
    name: str
    email: EmailStr
    department: str
    joining_date: date
    details: EmployeeDetailsResponse | None = None


class DepartmentCountResponse(BaseModel):
    department: str
    count: int