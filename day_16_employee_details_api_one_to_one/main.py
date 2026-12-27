from fastapi import FastAPI
from database import Base, engine
from exceptions.exception_handlers import register_exception_handlers
from models import employee, employee_details
from routers import employee_details_router, employee_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee & EmployeeDetails API")
register_exception_handlers(app)

app.include_router(employee_router.router)
app.include_router(employee_details_router.router)