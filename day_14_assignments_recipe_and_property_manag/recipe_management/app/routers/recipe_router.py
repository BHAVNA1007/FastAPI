from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.recipe import RecipeCreate, RecipeResponse
from app.service.recipe_service import RecipeService


router = APIRouter(prefix="/recipes", tags = ["Recipes"])


def _list_response(itmes: list[RecipeResponse]):
    if not itmes:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    return itmes



@router.post("", status_code=status.HTTP_201_CREATED, response_model=RecipeResponse)
def add_recipe(payload: RecipeCreate, db: Session = Depends(get_db)):
    return RecipeService(db).add_recipe(payload)


@router.get("", response_model=list[RecipeResponse])
def get_all_recipes(db: Session = Depends(get_db)):
    return _list_response(RecipeService(db).get_all())


@router.get("/search", response_model=list[RecipeResponse])
def search_recipes(name: str = Query(...), db: Session = Depends(get_db)):
    return _list_response(RecipeService(db).search_by_name(name))


@router.get("/filter", response_model=list[RecipeResponse])
def filter_recipes(
    cuisine: str = Query(...),
    difficulty: str = Query(...),
    db: Session = Depends(get_db),
):
    return _list_response(RecipeService(db).filter_by_cuisine_difficulty(cuisine, difficulty))


@router.get("/by-rating", response_model=list[RecipeResponse])
def recipes_by_rating(minRating: float = Query(...), db: Session = Depends(get_db)):
    return _list_response(RecipeService(db).by_rating(minRating))


@router.get("/by-time", response_model=list[RecipeResponse])
def recipes_by_time(
    minTime: int = Query(...),
    maxTime: int = Query(...),
    db: Session = Depends(get_db),
):
    return _list_response(RecipeService(db).by_time(minTime, maxTime))


@router.get("/veg", response_model=list[RecipeResponse])
def recipes_by_veg(isVeg: bool = Query(...), db: Session = Depends(get_db)):
    return _list_response(RecipeService(db).by_veg(isVeg))


@router.get("/sorted", response_model=list[RecipeResponse])
def recipes_sorted(db: Session = Depends(get_db)):
    return _list_response(RecipeService(db).sorted_by_rating())


@router.get("/count")
def count_recipes_by_cuisine(cuisine: str = Query(...), db: Session = Depends(get_db)):
    return {"cuisine": cuisine, "count": RecipeService(db).count_by_cuisine(cuisine)}


@router.get("/exist")
def recipe_exists(name: str = Query(...), db: Session = Depends(get_db)):
    return {"name": name, "exists": RecipeService(db).exists_by_name(name)}


@router.delete("/delete", status_code=status.HTTP_200_OK)
def delete_recipe_by_name(name: str = Query(...), db: Session = Depends(get_db)):
    RecipeService(db).delete_by_name(name)
    return {"deleted": True, "name": name}


@router.delete("/delete-by-cuisine", status_code=status.HTTP_200_OK)
def delete_recipes_by_cuisine(cuisine: str = Query(...), db: Session = Depends(get_db)):
    count = RecipeService(db).delete_by_cuisine(cuisine)
    return {"deletedCount": count, "cuisine": cuisine}


@router.get("/creator", response_model=list[RecipeResponse])
def recipes_by_creator(createdBy: str = Query(...), db: Session = Depends(get_db)):
    return _list_response(RecipeService(db).by_creator(createdBy))


@router.get("/complex-filter", response_model=list[RecipeResponse])
def complex_filter_recipes(
    cuisine: str = Query(...),
    minRating: float = Query(...),
    maxTime: int = Query(...),
    isVeg: bool = Query(...),
    db: Session = Depends(get_db),
):
    return _list_response(
        RecipeService(db).complex_filter(cuisine, minRating, maxTime, isVeg)
    )


@router.get("/top", response_model=list[RecipeResponse])
def top_recipes(db: Session = Depends(get_db)):
    return _list_response(RecipeService(db).top_5())


@router.get("/latest", response_model=list[RecipeResponse])
def latest_recipes(db: Session = Depends(get_db)):
    return _list_response(RecipeService(db).latest_3())