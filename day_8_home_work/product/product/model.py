from sqlalchemy import Integer,String
from sqlalchemy.orm import Mapped,mapped_column
from database import Base

class Product(Base):
    __tablename__="products"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    name:Mapped[str]=mapped_column(String(100))
    price:Mapped[int]=mapped_column(Integer)

class User(Base):
    __tablename__="users"
    id:Mapped[int]=mapped_column(Integer,primary_key=True)
    name:Mapped[str]=mapped_column(String(100))
    address:Mapped[str]=mapped_column(String(100))
    password:Mapped[str]=mapped_column(String(100))
