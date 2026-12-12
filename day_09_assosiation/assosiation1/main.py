from fastapi import FastAPI

from database import engine, Base

from models.department import Department
from models.employee import Employee

from routers.department_router import router as department_router
from routers.employee_router import router as employee_router

from exceptions import (
   DepartmentNotFoundException,
   DepartmentAlredyExistsException,
   EmployeeNotFoundEXception,
   InvalidEmployeeDataException,
   InvalidDepartmentException
)


from exception_handlers import (
   department_not_found_handler,
   department_alredy_exists_handler,
   employee_not_found_handler,
   invalid_employee_data_handler,
   invalid_department_handler,
   global_exception_handler
)


app = FastAPI()

#Create Database Tables
Base.metadata.create_all(bind=engine)


#REGISTER EXCEPTION HANDLERS

app.add_exception_handler(
   DepartmentNotFoundException, department_not_found_handler
)

app.add_exception_handler(
   DepartmentAlredyExistsException, department_alredy_exists_handler
)

app.add_exception_handler(
   EmployeeNotFoundEXception, employee_not_found_handler
)


app.add_exception_handler(
   InvalidEmployeeDataException, invalid_employee_data_handler
)


app.add_exception_handler(
   InvalidDepartmentException, invalid_department_handler
)


#Global Exception Handler

app.add_exception_handler(
   Exception, global_exception_handler
)



#REGISTER ROUTERS

app.include_router(department_router)
app.include_router(employee_router)


#ROOT API

@app.get("/")
def hi():
   return{
      "msg": "helllloooo"
   }