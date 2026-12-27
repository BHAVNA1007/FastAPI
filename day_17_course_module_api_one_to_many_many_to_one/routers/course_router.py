from fastapi import APIRouter, Depends, Query, Response, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from database import get_db
from schemas.course_schema import CourseCreate, CourseResponse, CourseUpdate
from schemas.module_schema import CountResponse, ExistsResponse, ModuleCreate, ModuleResponse
from services.course_service import CourseService

router = APIRouter(prefix="/courses", tags=["Courses"])


def _list_or_204(items: list, response_model_cls):
    if not items:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    payload = [response_model_cls.model_validate(item) for item in items]
    return JSONResponse(status_code=status.HTTP_200_OK, content=jsonable_encoder(payload))


@router.get("")
def get_all_courses(db: Session = Depends(get_db)):
    return _list_or_204(CourseService(db).get_all_courses(), CourseResponse)


@router.get("/category/{category}")
def get_courses_by_category(category: str, db: Session = Depends(get_db)):
    return _list_or_204(CourseService(db).get_by_category(category), CourseResponse)


@router.get("/duration-range")
def get_courses_by_duration_range(
    min: int = Query(...),
    max: int = Query(...),
    db: Session = Depends(get_db),
):
    return _list_or_204(
        CourseService(db).get_by_duration_range(min, max), CourseResponse
    )


@router.get("/search")
def search_courses_by_title(title: str = Query(...), db: Session = Depends(get_db)):
    return _list_or_204(CourseService(db).search_by_title(title), CourseResponse)


@router.get("/filter")
def filter_courses(
    category: str | None = None,
    minDuration: int | None = None,
    db: Session = Depends(get_db),
):
    return _list_or_204(
        CourseService(db).filter_category_min_duration(category, minDuration),
        CourseResponse,
    )


@router.get("/sorted")
def get_sorted_courses(
    sortBy: str = Query("course_id"),
    order: str = Query("asc"),
    db: Session = Depends(get_db),
):
    return _list_or_204(
        CourseService(db).get_sorted(sortBy, order), CourseResponse
    )


@router.get("/exists", response_model=ExistsResponse)
def check_course_exists(title: str = Query(...), db: Session = Depends(get_db)):
    return CourseService(db).exists_by_title(title)


@router.get("/count", response_model=CountResponse)
def count_courses_by_category(category: str = Query(...), db: Session = Depends(get_db)):
    return CourseService(db).count_by_category(category)


@router.delete("/by-title", status_code=status.HTTP_200_OK)
def delete_course_by_title(title: str = Query(...), db: Session = Depends(get_db)):
    CourseService(db).delete_course_by_title(title)
    return {"message": f"Course '{title}' deleted successfully"}


@router.get("/title-starts")
def courses_title_starts_with(prefix: str = Query(...), db: Session = Depends(get_db)):
    return _list_or_204(CourseService(db).title_starts_with(prefix), CourseResponse)


@router.get("/title-ends")
def courses_title_ends_with(suffix: str = Query(...), db: Session = Depends(get_db)):
    return _list_or_204(CourseService(db).title_ends_with(suffix), CourseResponse)


@router.get("/multiple")
def filter_courses_multiple(
    category: str | None = None,
    prefix: str | None = None,
    minDuration: int | None = None,
    db: Session = Depends(get_db),
):
    return _list_or_204(
        CourseService(db).filter_multiple(category, prefix, minDuration),
        CourseResponse,
    )


@router.get("/{course_id}", response_model=CourseResponse)
def get_course_by_id(course_id: int, db: Session = Depends(get_db)):
    return CourseService(db).get_course_by_id(course_id)


@router.post("", response_model=CourseResponse, status_code=status.HTTP_201_CREATED)
def create_course(payload: CourseCreate, db: Session = Depends(get_db)):
    return CourseService(db).create_course(payload)


@router.put("/{course_id}", response_model=CourseResponse)
def update_course(course_id: int, payload: CourseUpdate, db: Session = Depends(get_db)):
    return CourseService(db).update_course(course_id, payload)


@router.delete("/{course_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_course(course_id: int, db: Session = Depends(get_db)):
    CourseService(db).delete_course(course_id)


@router.post(
    "/{course_id}/modules",
    response_model=ModuleResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_module_to_course(
    course_id: int, payload: ModuleCreate, db: Session = Depends(get_db)
):
    return CourseService(db).add_module_to_course(course_id, payload)


@router.get("/{course_id}/modules")
def get_modules_in_course(course_id: int, db: Session = Depends(get_db)):
    modules = CourseService(db).get_modules_in_course(course_id)
    return _list_or_204(modules, ModuleResponse)


@router.put("/{new_course_id}/modules/{module_id}", response_model=ModuleResponse)
def move_module_to_course(
    new_course_id: int, module_id: int, db: Session = Depends(get_db)
):
    return CourseService(db).move_module_to_course(new_course_id, module_id)