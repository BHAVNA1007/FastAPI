# app/models/property.py
from sqlalchemy import Boolean, Column, Float, Integer, String
from app.database import Base


class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(200), nullable=False, index=True)
    city = Column(String(100), nullable=False, index=True)
    type = Column(String(50), nullable=False, index=True)
    price = Column(Float, nullable=False)
    bedrooms = Column(Integer, nullable=False)
    furnished = Column(Boolean, nullable=False, default=False)
    listed_by = Column("listedBy", String(120), nullable=False)
    status = Column(String(30), nullable=False, index=True)