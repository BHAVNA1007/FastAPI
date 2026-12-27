from fastapi import APIRouter, Depends, Query, Response, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from database import get_db
from schemas.module_schema import (
    CountResponse,
    ExistsResponse,
    ModuleCreate,
    ModuleResponse,
    ModuleUpdate,
)
from services.module_service import ModuleService

router = APIRouter(prefix="/modules", tags=["Modules"])


def _list_or_204(items: list, response_model_cls):
    if not items:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    payload = [response_model_cls.model_validate(item) for item in items]
    return JSONResponse(status_code=status.HTTP_200_OK, content=jsonable_encoder(payload))


@router.get("")
def get_all_modules(db: Session = Depends(get_db)):
    return _list_or_204(ModuleService(db).get_all_modules(), ModuleResponse)


@router.get("/by-course")
def get_modules_by_course(courseId: int = Query(...), db: Session = Depends(get_db)):
    return _list_or_204(ModuleService(db).get_by_course(courseId), ModuleResponse)


@router.get("/search")
def search_modules_by_keyword(keyword: str = Query(...), db: Session = Depends(get_db)):
    return _list_or_204(ModuleService(db).search_by_keyword(keyword), ModuleResponse)


@router.get("/filter")
def filter_modules(
    difficulty: str | None = None,
    minDuration: int | None = None,
    db: Session = Depends(get_db),
):
    return _list_or_204(
        ModuleService(db).filter_difficulty_min_duration(difficulty, minDuration),
        ModuleResponse,
    )


@router.get("/duration-range")
def get_modules_by_duration_range(
    min: int = Query(...),
    max: int = Query(...),
    db: Session = Depends(get_db),
):
    return _list_or_204(
        ModuleService(db).get_by_duration_range(min, max), ModuleResponse
    )


@router.get("/exists", response_model=ExistsResponse)
def check_module_exists(title: str = Query(...), db: Session = Depends(get_db)):
    return ModuleService(db).exists_by_title(title)


@router.get("/count", response_model=CountResponse)
def count_modules_by_difficulty(
    difficulty: str = Query(...), db: Session = Depends(get_db)
):
    return ModuleService(db).count_by_difficulty(difficulty)


@router.delete("/by-title", status_code=status.HTTP_200_OK)
def delete_module_by_title(title: str = Query(...), db: Session = Depends(get_db)):
    ModuleService(db).delete_module_by_title(title)
    return {"message": f"Module '{title}' deleted successfully"}


@router.get("/title-starts")
def modules_title_starts_with(prefix: str = Query(...), db: Session = Depends(get_db)):
    return _list_or_204(ModuleService(db).title_starts_with(prefix), ModuleResponse)


@router.get("/title-ends")
def modules_title_ends_with(suffix: str = Query(...), db: Session = Depends(get_db)):
    return _list_or_204(ModuleService(db).title_ends_with(suffix), ModuleResponse)


@router.get("/multiple")
def filter_modules_multiple(
    difficulty: str | None = None,
    prefix: str | None = None,
    minDuration: int | None = None,
    db: Session = Depends(get_db),
):
    return _list_or_204(
        ModuleService(db).filter_multiple(difficulty, prefix, minDuration),
        ModuleResponse,
    )


@router.get("/{module_id}", response_model=ModuleResponse)
def get_module_by_id(module_id: int, db: Session = Depends(get_db)):
    return ModuleService(db).get_module_by_id(module_id)


@router.post("", response_model=ModuleResponse, status_code=status.HTTP_201_CREATED)
def create_module(payload: ModuleCreate, db: Session = Depends(get_db)):
    return ModuleService(db).create_module(payload)


@router.put("/{module_id}", response_model=ModuleResponse)
def update_module(
    module_id: int, payload: ModuleUpdate, db: Session = Depends(get_db)
):
    return ModuleService(db).update_module(module_id, payload)


@router.delete("/{module_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_module(module_id: int, db: Session = Depends(get_db)):
    ModuleService(db).delete_module(module_id)