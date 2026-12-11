from fastapi import FastAPI, status, HTTPException, Depends
from database import engine, SessionLocal, Base, get_db
from models import Employee
from schema import EmployeeSchema
from sqlalchemy.orm import Session
from exceptions import EmployeeNotFoundException, InvalidEmployeeDataException, EmployeeAlreadyExistsException
from exception_handler import global_exception_handler, employee_not_found_handler, employee_already_exists_handler, invlid_employee_data_handler

app = FastAPI()
print("app started")
Base.metadata.create_all(engine)


app.add_exception_handler(EmployeeAlreadyExistsException, employee_already_exists_handler)
app.add_exception_handler(EmployeeNotFoundException, employee_not_found_handler)
app.add_exception_handler(InvalidEmployeeDataException, invlid_employee_data_handler)
app.add_exception_handler(Exception, global_exception_handler)


@app.post("/employee", status_code=status.HTTP_201_CREATED)
def add_employee(employee: EmployeeSchema, db:Session = Depends(get_db)):
    

    existing_employee = db.query(Employee).filter(Employee.emp_id == employee.id).first()

    if existing_employee:

        raise EmployeeAlreadyExistsException(employee.id)
    
    new_employee = Employee( 
        emp_id = employee.id, 
        emp_name= employee.name, 
        emp_age= employee.age, 
        emp_salary= employee.salary)
    
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
   
    return{
        "message": "employee added successfully",
        "employee": new_employee
    }


@app.get("/employees", status_code=status.HTTP_200_OK)
def get_all_employees(employee: EmployeeSchema, db:Session = Depends(get_db)):
        
    existing_employee = db.query(Employee).all()

    
    return{
    "message": "all employee fetched successfully",
    "employee": existing_employee
}
    
