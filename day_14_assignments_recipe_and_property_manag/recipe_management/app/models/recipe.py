from sqlalchemy import Boolean, Column, Float, Integer, String
from app.database import Base

class Recipe(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(150), nullable=False)
    cuisine = Column(String(80), nullable=False)
    difficulty = Column(String(30), nullable=False)
    prep_time = Column("prepTime",Integer, nullable=False)
    vegetarian = Column(Boolean, nullable=False, default=True)
    rating = Column(Float, nullable=False, default=0.0)
    created_by = Column("createdBy", String(100), nullable=False)
