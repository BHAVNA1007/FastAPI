from pydantic import BaseModel, ConfigDict, EmailStr


class ProjectSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None = None


class EmployeeCreate(BaseModel):
    name: str
    email: EmailStr


class EmployeeUpdate(BaseModel):
    name: str | None = None
    email: EmailStr | None = None


class EmployeeResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    email: EmailStr
    projects: list[ProjectSummary] = []