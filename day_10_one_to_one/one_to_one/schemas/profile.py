from pydantic import BaseModel



class Address(BaseModel):
    house_no: str
    street: str
    city: str
    state: str
    pincode: str


class ProfileCreate(BaseModel):

    bio: str
    phone: str
    address: Address


class ProfileResponse(BaseModel):
    id: int
    bio: str
    phone: str
    address: Address
    person_id: int    