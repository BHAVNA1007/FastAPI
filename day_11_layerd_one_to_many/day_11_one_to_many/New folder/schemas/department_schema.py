from pydantic import BaseModel, ConfigDict


class DepartmentCreate(BaseModel):

    department_name: str
    location: str


class DepartmentUpdate(BaseModel):

    department_name: str
    location: str


class EmployeeBasicResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    employee_id: int
    employee_name: str
    salary: float


class DepartmentResponse(BaseModel):

    model_config = ConfigDict(from_attributes=True)

    department_id: int
    department_name: str
    location: str
    employees: list[EmployeeBasicResponse]