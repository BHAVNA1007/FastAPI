from pydantic import BaseModel, ConfigDict


class EmployeeCreate(BaseModel):

    employee_name: str
    salary: float
    department_id: int


class EmployeeUpdate(BaseModel):

    employee_name: str
    salary: float
    department_id: int


class DepartmentBasicResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    department_id: int
    department_name: str
    location: str


class EmployeeResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    employee_id: int
    employee_name: str
    salary: float
    department: DepartmentBasicResponse