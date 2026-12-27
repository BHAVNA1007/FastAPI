from pydantic import BaseModel, ConfigDict, EmailStr, Field
from schemas.address_schema import AddressCreate, AddressResponse, AddressUpdate


class StudentCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    email: EmailStr
    age: int
    department: str = Field(..., min_length=1, max_length=80)
    address: AddressCreate | None = None


class StudentUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=120)
    email: EmailStr | None = None
    age: int | None = None
    department: str | None = Field(default=None, min_length=1, max_length=80)
    address: AddressUpdate | None = None


class StudentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    student_id: int
    name: str
    email: EmailStr
    age: int
    department: str
    address: AddressResponse | None = None


class DepartmentCountResponse(BaseModel):
    department: str
    count: int