from pydantic import BaseModel

# request model for creating an employee
class EmployeeCreate(BaseModel):
    employee_name : str
    salary: float
    department_id: int


# request model for updating an employee
class EmployeeUpdate(BaseModel):
    employee_name: str
    salary: float
    department_id: int

# response model

class EmployeeResponse(BaseModel):
    employee_id : int
    employee_name: str
    salary : float
    department_id : int


    # model_config = ConfigDict(from_attributes = True)        