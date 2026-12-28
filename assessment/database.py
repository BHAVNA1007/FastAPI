from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase

url = "url"

engine = create_engine(url)
SessionLocal = sessionmaker(bind=engine)

print("database connected")

class Base(DeclarativeBase):
    pass

def get_db():
    try:
        db = SessionLocal()
        yield
    finally:
        db.close()
            