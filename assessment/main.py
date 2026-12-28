from fastapi import FastAPI
from database import Base, engine
from exceptions.exception_handler import register_exception_handlers
from models import appointment, patient
from routers import  patient_router

Base.metadata.create_all(bind=engine)

app = FastAPI()
register_exception_handlers(app)

app.include_router(patient_router.router)
