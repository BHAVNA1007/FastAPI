from pydantic import BaseModel, ConfigDict, Field


class AddressBase(BaseModel):
    city: str = Field(..., min_length=1, max_length=100)
    state: str = Field(..., min_length=1, max_length=100)
    street: str = Field(..., min_length=1, max_length=200)
    pin_code: str = Field(..., min_length=1, max_length=20)


class AddressCreate(AddressBase):
    pass


class AddressUpdate(BaseModel):
    city: str | None = Field(default=None, min_length=1, max_length=100)
    state: str | None = Field(default=None, min_length=1, max_length=100)
    street: str | None = Field(default=None, min_length=1, max_length=200)
    pin_code: str | None = Field(default=None, min_length=1, max_length=20)


class AddressResponse(AddressBase):
    model_config = ConfigDict(from_attributes=True)

    address_id: int
    student_id: int