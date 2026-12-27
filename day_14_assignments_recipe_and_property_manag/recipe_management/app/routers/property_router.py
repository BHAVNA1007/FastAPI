# app/routers/property_router.py
from fastapi import APIRouter, Depends, Query, Response, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.property import PropertyCreate, PropertyResponse
from app.service.property_service import PropertyService

router = APIRouter(prefix="/properties", tags=["Properties"])


def _list_response(items: list[PropertyResponse]):
    if not items:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    return items


@router.post("", status_code=status.HTTP_201_CREATED, response_model=PropertyResponse)
def add_property(payload: PropertyCreate, db: Session = Depends(get_db)):
    return PropertyService(db).add_property(payload)


@router.get("", response_model=list[PropertyResponse])
def get_all_properties(db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).get_all())


@router.get("/search", response_model=list[PropertyResponse])
def search_properties(title: str = Query(...), db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).search_by_title(title))


@router.get("/by-city", response_model=list[PropertyResponse])
def properties_by_city(city: str = Query(...), db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).by_city(city))


@router.get("/by-type", response_model=list[PropertyResponse])
def properties_by_type(type: str = Query(...), db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).by_type(type))


@router.get("/filter", response_model=list[PropertyResponse])
def filter_properties(
    city: str = Query(...),
    type: str = Query(...),
    db: Session = Depends(get_db),
):
    return _list_response(PropertyService(db).filter_city_type(city, type))


@router.get("/by-price-range", response_model=list[PropertyResponse])
def properties_by_price_range(
    minPrice: float = Query(...),
    maxPrice: float = Query(...),
    db: Session = Depends(get_db),
):
    return _list_response(PropertyService(db).by_price_range(minPrice, maxPrice))


@router.get("/bedrooms", response_model=list[PropertyResponse])
def properties_by_bedrooms(minBedrooms: int = Query(...), db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).by_bedrooms(minBedrooms))


@router.get("/furnished", response_model=list[PropertyResponse])
def properties_by_furnished(furnished: bool = Query(...), db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).by_furnished(furnished))


@router.get("/status", response_model=list[PropertyResponse])
def properties_by_status(status_param: str = Query(..., alias="status"), db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).by_status(status_param))


@router.get("/sorted", response_model=list[PropertyResponse])
def properties_sorted(db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).sorted_by_price())


@router.get("/count-by-city")
def count_by_city(city: str = Query(...), db: Session = Depends(get_db)):
    return {"city": city, "count": PropertyService(db).count_by_city(city)}


@router.get("/count-by-type")
def count_by_type(type: str = Query(...), db: Session = Depends(get_db)):
    return {"type": type, "count": PropertyService(db).count_by_type(type)}


@router.get("/exist")
def exist_by_title(title: str = Query(...), db: Session = Depends(get_db)):
    return {"title": title, "exists": PropertyService(db).exists_by_title(title)}


@router.get("/exist-by-owner")
def exist_by_owner(listedBy: str = Query(...), db: Session = Depends(get_db)):
    return {"listedBy": listedBy, "exists": PropertyService(db).exists_by_owner(listedBy)}


@router.get("/exist-by-city-and-type")
def exist_by_city_and_type(
    city: str = Query(...),
    type: str = Query(...),
    db: Session = Depends(get_db),
):
    return {
        "city": city,
        "type": type,
        "exists": PropertyService(db).exists_by_city_and_type(city, type),
    }


@router.get("/exist-by-city-type-bedrooms")
def exist_by_city_type_bedrooms(
    city: str = Query(...),
    type: str = Query(...),
    bedrooms: int = Query(...),
    db: Session = Depends(get_db),
):
    return {
        "city": city,
        "type": type,
        "bedrooms": bedrooms,
        "exists": PropertyService(db).exists_by_city_type_bedrooms(city, type, bedrooms),
    }


@router.delete("/delete-by-title", status_code=status.HTTP_200_OK)
def delete_by_title(title: str = Query(...), db: Session = Depends(get_db)):
    PropertyService(db).delete_by_title(title)
    return {"deleted": True, "title": title}


@router.delete("/delete-by-status", status_code=status.HTTP_200_OK)
def delete_by_status(status_param: str = Query(..., alias="status"), db: Session = Depends(get_db)):
    deleted = PropertyService(db).delete_by_status(status_param)
    return {"deletedCount": deleted, "status": status_param}


@router.delete("/delete-by-city", status_code=status.HTTP_200_OK)
def delete_by_city(city: str = Query(...), db: Session = Depends(get_db)):
    deleted = PropertyService(db).delete_by_city(city)
    return {"deletedCount": deleted, "city": city}


@router.get("/by-owner", response_model=list[PropertyResponse])
def by_owner(listedBy: str = Query(...), db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).by_owner(listedBy))


@router.get("/filter-by-multiple", response_model=list[PropertyResponse])
def filter_by_multiple(
    city: str = Query(...),
    minPrice: float = Query(...),
    maxPrice: float = Query(...),
    furnished: bool = Query(...),
    db: Session = Depends(get_db),
):
    return _list_response(
        PropertyService(db).filter_by_multiple(city, minPrice, maxPrice, furnished)
    )


@router.get("/top", response_model=list[PropertyResponse])
def top_properties(db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).top_5())


@router.get("/latest", response_model=list[PropertyResponse])
def latest_properties(db: Session = Depends(get_db)):
    return _list_response(PropertyService(db).latest_3())