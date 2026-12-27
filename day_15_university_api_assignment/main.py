from fastapi import FastAPI
from database import Base, engine
from exceptions.exception_handlers import register_exception_handlers
from models import address, student
from routers import address_router, student_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="University Student & Address API")
register_exception_handlers(app)

app.include_router(student_router.router)
app.include_router(address_router.router)