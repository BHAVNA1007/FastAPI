from pydantic import BaseModel

# request model for creating a department
class DepartmentCreate(BaseModel):

    department_name : str
    location : str

# requset model for updating a department
class DepartmentUpdate(BaseModel):

    department_name : str
    location : str

class DepartmentResponse(BaseModel):

    department_id : int
    department_name : str
    location : str


    # model_config = ConfigDict(from_attributes = True)    

    