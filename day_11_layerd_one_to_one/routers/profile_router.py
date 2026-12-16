from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from schemas.profile import (
    ProfileCreate,
    ProfileResponse
)
from services.profile_service import ProfileService

router = APIRouter(prefix="/profiles", tags=["Profiles"])


# 1. Create Profile
@router.post(
    "/person/{person_id}",
    status_code=status.HTTP_201_CREATED,
    response_model=ProfileResponse
)
def create_profile(
    person_id: int,
    profile_data: ProfileCreate,
    db: Session = Depends(get_db)
):
    service = ProfileService(db)
    return service.create_profile(person_id, profile_data)


# 2. Get All Profiles
@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=list[ProfileResponse]
)
def get_all_profiles(db: Session = Depends(get_db)):
    service = ProfileService(db)
    return service.get_all_profiles()


# 3. Get Profile By ID
@router.get(
    "/{profile_id}",
    status_code=status.HTTP_200_OK,
    response_model=ProfileResponse
)
def get_profile_by_id(
    profile_id: int,
    db: Session = Depends(get_db)
):
    service = ProfileService(db)
    return service.get_profile_by_id(profile_id)


# 4. Get Profile By Person ID
@router.get(
    "/person/{person_id}",
    status_code=status.HTTP_200_OK,
    response_model=ProfileResponse
)
def get_profile_by_person_id(
    person_id: int,
    db: Session = Depends(get_db)
):
    service = ProfileService(db)
    return service.get_profile_by_person_id(person_id)


# 5. Update Profile
@router.put(
    "/{profile_id}",
    status_code=status.HTTP_200_OK,
    response_model=ProfileResponse
)
def update_profile(
    profile_id: int,
    profile_data: ProfileCreate,
    db: Session = Depends(get_db)
):
    service = ProfileService(db)
    return service.update_profile(profile_id, profile_data)


# 6. Delete Profile
@router.delete(
    "/{profile_id}",
    status_code=status.HTTP_200_OK
)
def delete_profile(
    profile_id: int,
    db: Session = Depends(get_db)
):
    service = ProfileService(db)
    return service.delete_profile(profile_id)