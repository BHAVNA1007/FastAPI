
from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from database import get_db
from models.person import Person
from models.profile import Profile

from schemas.profile import (
    ProfileCreate,
    ProfileResponse
)

from exceptions import (
    PersonNotFoundException,
    ProfileNotFoundException,
    ProfileAlreadyExistsException
)

router = APIRouter(prefix="/profiles", tags=["Profiles"])




# 1. Create Profile
@router.post(
    "/person/{person_id}",
    status_code=status.HTTP_201_CREATED
)
def create_profile(
    person_id: int,
    profile_data: ProfileCreate,
    db: Session = Depends(get_db)
):

    # Check whether person exists
    person = db.query(Person).filter(
        Person.id == person_id
    ).first()

    if not person:
        raise PersonNotFoundException(person_id)

    # Check whether profile already exists
    existing_profile = db.query(Profile).filter(
        Profile.person_id == person_id
    ).first()

    if existing_profile:
        raise ProfileAlreadyExistsException(person_id)

    # Create profile
    new_profile = Profile(
        bio=profile_data.bio,
        phone=profile_data.phone,

        house_no=profile_data.address.house_no,
        street=profile_data.address.street,
        city=profile_data.address.city,
        state=profile_data.address.state,
        pincode=profile_data.address.pincode,

        person_id=person_id
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return ProfileResponse(
        id=new_profile.id,
        bio=new_profile.bio,
        phone=new_profile.phone,
        person_id=new_profile.person_id,
        address={
            "house_no": new_profile.house_no,
            "street": new_profile.street,
            "city": new_profile.city,
            "state": new_profile.state,
            "pincode": new_profile.pincode
        }
    )





# 2. Get All Profiles
@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=list[ProfileResponse]
)
def get_all_profiles(db: Session = Depends(get_db)):

    profiles = db.query(Profile).all()

    return [
        ProfileResponse(
            id=profile.id,
            bio=profile.bio,
            phone=profile.phone,
            person_id=profile.person_id,
            address={
                "house_no": profile.house_no,
                "street": profile.street,
                "city": profile.city,
                "state": profile.state,
                "pincode": profile.pincode
            }
        )
        for profile in profiles
    ]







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

    profile = db.query(Profile).filter(
        Profile.id == profile_id
    ).first()

    if not profile:
        raise ProfileNotFoundException(profile_id)

    return ProfileResponse(
        id=profile.id,
        bio=profile.bio,
        phone=profile.phone,
        person_id=profile.person_id,
        address={
            "house_no": profile.house_no,
            "street": profile.street,
            "city": profile.city,
            "state": profile.state,
            "pincode": profile.pincode
        }
    )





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

    person = db.query(Person).filter(
        Person.id == person_id
    ).first()

    if not person:
        raise PersonNotFoundException(person_id)

    profile = db.query(Profile).filter(
        Profile.person_id == person_id
    ).first()

    if not profile:
        raise ProfileNotFoundException(person_id)

    return ProfileResponse(
        id=profile.id,
        bio=profile.bio,
        phone=profile.phone,
        person_id=profile.person_id,
        address={
            "house_no": profile.house_no,
            "street": profile.street,
            "city": profile.city,
            "state": profile.state,
            "pincode": profile.pincode
        }
    )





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

    profile = db.query(Profile).filter(
        Profile.id == profile_id
    ).first()

    if not profile:
        raise ProfileNotFoundException(profile_id)

    profile.bio = profile_data.bio
    profile.phone = profile_data.phone

    profile.house_no = profile_data.address.house_no
    profile.street = profile_data.address.street
    profile.city = profile_data.address.city
    profile.state = profile_data.address.state
    profile.pincode = profile_data.address.pincode

    db.commit()
    db.refresh(profile)

    return ProfileResponse(
        id=profile.id,
        bio=profile.bio,
        phone=profile.phone,
        person_id=profile.person_id,
        address={
            "house_no": profile.house_no,
            "street": profile.street,
            "city": profile.city,
            "state": profile.state,
            "pincode": profile.pincode
        }
    )





# 6. Delete Profile
@router.delete(
    "/{profile_id}",
    status_code=status.HTTP_200_OK
)
def delete_profile(
    profile_id: int,
    db: Session = Depends(get_db)
):

    profile = db.query(Profile).filter(
        Profile.id == profile_id
    ).first()

    if not profile:
        raise ProfileNotFoundException(profile_id)

    db.delete(profile)
    db.commit()

    return {
        "message": "Profile deleted successfully"
    }
