from pydantic import BaseModel, ConfigDict, Field
from schemas.module_schema import ModuleResponse


class CourseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=150)
    category: str = Field(..., min_length=1, max_length=80)
    duration: int


class CourseUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=150)
    category: str | None = Field(default=None, min_length=1, max_length=80)
    duration: int | None = None


class CourseResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    course_id: int
    title: str
    category: str
    duration: int
    modules: list[ModuleResponse] = []