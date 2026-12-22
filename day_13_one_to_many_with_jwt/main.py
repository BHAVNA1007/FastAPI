from fastapi import FastAPI

from database import Base, engine

# Import model classes explicitly.
# models/_init_.py remains empty.
from models.department import Department
from models.employee import Employee
from models.user import User
from routers.auth_router import router as auth_router
from routers.department_router import router as department_router
from routers.employee_router import router as employee_router

from exceptions.exceptions import (
    DepartmentNotFoundException,
    DepartmentAlreadyExistsException,
    EmployeeNotFoundException
)

from exceptions.exception_handlers import (
    department_not_found_handler,
    department_exists_handler,
    employee_not_found_handler,
    general_exception_handler
)


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Employee Management System",
    version="1.0.0"
)


app.add_exception_handler(
    DepartmentNotFoundException,
    department_not_found_handler
)

app.add_exception_handler(
    DepartmentAlreadyExistsException,
    department_exists_handler
)

app.add_exception_handler(
    EmployeeNotFoundException,
    employee_not_found_handler
)

app.add_exception_handler(
    Exception,
    general_exception_handler
)


app.include_router(auth_router)
app.include_router(department_router)
app.include_router(employee_router)


@app.get("/")
def home():

    return {
        "message": "Employee Management System is running"
    }
