from pydantic import BaseModel, ConfigDict, Field


class ModuleCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=150)
    difficulty: str = Field(..., min_length=1, max_length=50)
    duration: int


class ModuleUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=150)
    difficulty: str | None = Field(default=None, min_length=1, max_length=50)
    duration: int | None = None
    course_id: int | None = None


class ModuleResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    module_id: int
    title: str
    difficulty: str
    duration: int
    course_id: int | None = None


class ExistsResponse(BaseModel):
    exists: bool


class CountResponse(BaseModel):
    label: str
    count: int