# app/dao/property_dao.py
from sqlalchemy import desc, func
from sqlalchemy.orm import Session
from app.models.property import Property


class PropertyDAO:
    def __init__(self, db: Session):
        self.db = db

    def save(self, prop: Property) -> Property:
        self.db.add(prop)
        self.db.commit()
        self.db.refresh(prop)
        return prop

    def find_all(self) -> list[Property]:
        return self.db.query(Property).all()

    def find_by_title_containing_ignore_case(self, title: str) -> list[Property]:
        return (
            self.db.query(Property)
            .filter(func.lower(Property.title).like(f"%{title.lower()}%"))
            .all()
        )

    def find_by_city(self, city: str) -> list[Property]:
        return self.db.query(Property).filter(Property.city == city).all()

    def find_by_type(self, prop_type: str) -> list[Property]:
        return self.db.query(Property).filter(Property.type == prop_type).all()

    def find_by_city_and_type(self, city: str, prop_type: str) -> list[Property]:
        return (
            self.db.query(Property)
            .filter(Property.city == city, Property.type == prop_type)
            .all()
        )

    def find_by_price_between(self, min_price: float, max_price: float) -> list[Property]:
        return (
            self.db.query(Property)
            .filter(Property.price.between(min_price, max_price))
            .all()
        )

    def find_by_bedrooms_greater_than_equal(self, min_bedrooms: int) -> list[Property]:
        return self.db.query(Property).filter(Property.bedrooms >= min_bedrooms).all()

    def find_by_furnished(self, furnished: bool) -> list[Property]:
        return self.db.query(Property).filter(Property.furnished == furnished).all()

    def find_by_status(self, status_val: str) -> list[Property]:
        return self.db.query(Property).filter(Property.status == status_val).all()

    def find_all_by_order_by_price_desc(self) -> list[Property]:
        return self.db.query(Property).order_by(desc(Property.price)).all()

    def count_by_city(self, city: str) -> int:
        return self.db.query(func.count(Property.id)).filter(Property.city == city).scalar()

    def count_by_type(self, prop_type: str) -> int:
        return self.db.query(func.count(Property.id)).filter(Property.type == prop_type).scalar()

    def exists_by_title(self, title: str) -> bool:
        return (
            self.db.query(Property.id)
            .filter(func.lower(Property.title) == title.lower())
            .first()
            is not None
        )

    def exists_by_listed_by(self, listed_by: str) -> bool:
        return (
            self.db.query(Property.id).filter(Property.listed_by == listed_by).first()
            is not None
        )

    def exists_by_city_and_type(self, city: str, prop_type: str) -> bool:
        return (
            self.db.query(Property.id)
            .filter(Property.city == city, Property.type == prop_type)
            .first()
            is not None
        )

    def exists_by_city_and_type_and_bedrooms(
        self, city: str, prop_type: str, bedrooms: int
    ) -> bool:
        return (
            self.db.query(Property.id)
            .filter(
                Property.city == city,
                Property.type == prop_type,
                Property.bedrooms == bedrooms,
            )
            .first()
            is not None
        )

    def delete_by_title(self, title: str) -> int:
        deleted = (
            self.db.query(Property)
            .filter(func.lower(Property.title) == title.lower())
            .delete(synchronize_session=False)
        )
        self.db.commit()
        return deleted

    def delete_by_status(self, status_val: str) -> int:
        deleted = (
            self.db.query(Property)
            .filter(Property.status == status_val)
            .delete(synchronize_session=False)
        )
        self.db.commit()
        return deleted

    def delete_by_city(self, city: str) -> int:
        deleted = (
            self.db.query(Property)
            .filter(Property.city == city)
            .delete(synchronize_session=False)
        )
        self.db.commit()
        return deleted

    def find_by_listed_by(self, listed_by: str) -> list[Property]:
        return self.db.query(Property).filter(Property.listed_by == listed_by).all()

    def filter_by_multiple(
        self, city: str, min_price: float, max_price: float, furnished: bool
    ) -> list[Property]:
        return (
            self.db.query(Property)
            .filter(
                Property.city == city,
                Property.price.between(min_price, max_price),
                Property.furnished == furnished,
            )
            .all()
        )

    def find_top5_by_order_by_price_desc(self) -> list[Property]:
        return self.db.query(Property).order_by(desc(Property.price)).limit(5).all()

    def find_top3_by_order_by_id_desc(self) -> list[Property]:
        return self.db.query(Property).order_by(desc(Property.id)).limit(3).all()