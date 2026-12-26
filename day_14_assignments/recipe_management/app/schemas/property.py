# app/schemas/property.py
from pydantic import BaseModel, ConfigDict, Field


class PropertyCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    city: str = Field(..., min_length=1, max_length=100)
    type: str = Field(..., pattern="^(Apartment|Villa|Plot|Office)$")
    price: float = Field(..., gt=0)
    bedrooms: int = Field(..., ge=0)
    furnished: bool
    listedBy: str = Field(..., min_length=1, max_length=120)
    status: str = Field(..., pattern="^(Available|Sold|Rented)$")


class PropertyResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    city: str
    type: str
    price: float
    bedrooms: int
    furnished: bool
    listedBy: str
    status: str

    @classmethod
    def from_orm_model(cls, obj: object) -> "PropertyResponse":
        return cls(
            id=obj.id,
            title=obj.title,
            city=obj.city,
            type=obj.type,
            price=obj.price,
            bedrooms=obj.bedrooms,
            furnished=obj.furnished,
            listedBy=obj.listed_by,
            status=obj.status,
        )