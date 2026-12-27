from datetime import date
from fastapi import APIRouter, Depends, Query, Response, status
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from database import get_db
from schemas.employee_details_schema import EmployeeDetailsResponse
from services.employee_details_service import EmployeeDetailsService

router = APIRouter(prefix="/employee-details", tags=["Employee Details"])


def _list_or_204(items: list, response_model_cls):
    if not items:
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    payload = [response_model_cls.model_validate(item) for item in items]
    return JSONResponse(status_code=status.HTTP_200_OK, content=jsonable_encoder(payload))


@router.get("")
def get_all_employee_details(db: Session = Depends(get_db)):
    details = EmployeeDetailsService(db).get_all_details()
    return _list_or_204(details, EmployeeDetailsResponse)


@router.get("/by-dob")
def get_details_by_dob(
    startDate: date = Query(...),
    endDate: date = Query(...),
    db: Session = Depends(get_db),
):
    details = EmployeeDetailsService(db).get_by_dob_range(startDate, endDate)
    return _list_or_204(details, EmployeeDetailsResponse)


@router.get("/by-experience")
def get_details_by_experience(
    minExp: int = Query(...),
    maxExp: int = Query(...),
    db: Session = Depends(get_db),
):
    details = EmployeeDetailsService(db).get_by_experience_range(minExp, maxExp)
    return _list_or_204(details, EmployeeDetailsResponse)