
from pydantic import BaseModel

class EmployeeSchema(BaseModel):
    
    id : int
    name : str
    age : int
    salary : float


    