
from pydantic import BaseModel

class EmployeeSchema(BaseModel):
    
    emp_id : int
    emp_name : str
    emp_age : int
    emp_salary : float


    