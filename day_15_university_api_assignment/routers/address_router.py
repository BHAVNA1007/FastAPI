from fastapi import APIRouter, Depends, Response, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from database import get_db
from schemas.address_schema import AddressResponse
from services.address_service import AddressService

router = APIRouter(prefix="/addresses", tags=["Addresses"])


def _list_or_204(items: list, response_model_cls):
    if not items:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    payload = [response_model_cls.model_validate(item) for item in items]
    return JSONResponse(status_code=status.HTTP_200_OK, content=jsonable_encoder(payload))


@router.get("")
def get_all_addresses(db: Session = Depends(get_db)):
    addresses = AddressService(db).get_all_addresses()
    return _list_or_204(addresses, AddressResponse)


@router.get("/city/{city}")
def get_addresses_by_city(city: str, db: Session = Depends(get_db)):
    addresses = AddressService(db).get_by_city(city)
    return _list_or_204(addresses, AddressResponse)