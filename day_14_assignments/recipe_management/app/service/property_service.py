# app/service/property_service.py
from sqlalchemy.orm import Session
from app.dao.property_dao import PropertyDAO
from app.exceptions import InvalidParameterException, ResourceNotFoundException
from app.models.property import Property
from app.schemas.property import PropertyCreate, PropertyResponse


class PropertyService:
    def __init__(self, db: Session):
        self.dao = PropertyDAO(db)

    def add_property(self, payload: PropertyCreate) -> PropertyResponse:
        prop = Property(
            title=payload.title,
            city=payload.city,
            type=payload.type,
            price=payload.price,
            bedrooms=payload.bedrooms,
            furnished=payload.furnished,
            listed_by=payload.listedBy,
            status=payload.status,
        )
        return PropertyResponse.from_orm_model(self.dao.save(prop))

    def get_all(self) -> list[PropertyResponse]:
        return [PropertyResponse.from_orm_model(p) for p in self.dao.find_all()]

    def search_by_title(self, title: str) -> list[PropertyResponse]:
        if not title.strip():
            raise InvalidParameterException("title must not be blank")
        return [
            PropertyResponse.from_orm_model(p)
            for p in self.dao.find_by_title_containing_ignore_case(title)
        ]

    def by_city(self, city: str) -> list[PropertyResponse]:
        return [PropertyResponse.from_orm_model(p) for p in self.dao.find_by_city(city)]

    def by_type(self, prop_type: str) -> list[PropertyResponse]:
        return [PropertyResponse.from_orm_model(p) for p in self.dao.find_by_type(prop_type)]

    def filter_city_type(self, city: str, prop_type: str) -> list[PropertyResponse]:
        return [
            PropertyResponse.from_orm_model(p)
            for p in self.dao.find_by_city_and_type(city, prop_type)
        ]

    def by_price_range(self, min_price: float, max_price: float) -> list[PropertyResponse]:
        if min_price > max_price:
            raise InvalidParameterException("minPrice cannot be greater than maxPrice")
        return [
            PropertyResponse.from_orm_model(p)
            for p in self.dao.find_by_price_between(min_price, max_price)
        ]

    def by_bedrooms(self, min_bedrooms: int) -> list[PropertyResponse]:
        if min_bedrooms < 0:
            raise InvalidParameterException("minBedrooms must be non-negative")
        return [
            PropertyResponse.from_orm_model(p)
            for p in self.dao.find_by_bedrooms_greater_than_equal(min_bedrooms)
        ]

    def by_furnished(self, furnished: bool) -> list[PropertyResponse]:
        return [PropertyResponse.from_orm_model(p) for p in self.dao.find_by_furnished(furnished)]

    def by_status(self, status_val: str) -> list[PropertyResponse]:
        return [PropertyResponse.from_orm_model(p) for p in self.dao.find_by_status(status_val)]

    def sorted_by_price(self) -> list[PropertyResponse]:
        return [
            PropertyResponse.from_orm_model(p)
            for p in self.dao.find_all_by_order_by_price_desc()
        ]

    def count_by_city(self, city: str) -> int:
        return self.dao.count_by_city(city)

    def count_by_type(self, prop_type: str) -> int:
        return self.dao.count_by_type(prop_type)

    def exists_by_title(self, title: str) -> bool:
        if not self.dao.exists_by_title(title):
            raise ResourceNotFoundException(f"Property not found with title: {title}")
        return True

    def exists_by_owner(self, listed_by: str) -> bool:
        if not self.dao.exists_by_listed_by(listed_by):
            raise ResourceNotFoundException(f"No property listed by: {listed_by}")
        return True

    def exists_by_city_and_type(self, city: str, prop_type: str) -> bool:
        if not self.dao.exists_by_city_and_type(city, prop_type):
            raise ResourceNotFoundException(
                f"No property found in {city} of type {prop_type}"
            )
        return True

    def exists_by_city_type_bedrooms(self, city: str, prop_type: str, bedrooms: int) -> bool:
        if not self.dao.exists_by_city_and_type_and_bedrooms(city, prop_type, bedrooms):
            raise ResourceNotFoundException(
                f"No property found in {city}, type {prop_type}, bedrooms >= {bedrooms}"
            )
        return True

    def delete_by_title(self, title: str) -> None:
        if self.dao.delete_by_title(title) == 0:
            raise ResourceNotFoundException(f"Property not found with title: {title}")

    def delete_by_status(self, status_val: str) -> int:
        deleted = self.dao.delete_by_status(status_val)
        if deleted == 0:
            raise ResourceNotFoundException(f"No properties found with status: {status_val}")
        return deleted

    def delete_by_city(self, city: str) -> int:
        deleted = self.dao.delete_by_city(city)
        if deleted == 0:
            raise ResourceNotFoundException(f"No properties found in city: {city}")
        return deleted

    def by_owner(self, listed_by: str) -> list[PropertyResponse]:
        return [
            PropertyResponse.from_orm_model(p) for p in self.dao.find_by_listed_by(listed_by)
        ]

    def filter_by_multiple(
        self, city: str, min_price: float, max_price: float, furnished: bool
    ) -> list[PropertyResponse]:
        if min_price > max_price:
            raise InvalidParameterException("minPrice cannot be greater than maxPrice")
        return [
            PropertyResponse.from_orm_model(p)
            for p in self.dao.filter_by_multiple(city, min_price, max_price, furnished)
        ]

    def top_5(self) -> list[PropertyResponse]:
        return [
            PropertyResponse.from_orm_model(p)
            for p in self.dao.find_top5_by_order_by_price_desc()
        ]

    def latest_3(self) -> list[PropertyResponse]:
        return [
            PropertyResponse.from_orm_model(p) for p in self.dao.find_top3_by_order_by_id_desc()
        ]