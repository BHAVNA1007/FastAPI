from sqlalchemy.orm import Session

from dao.person_dao import PersonDAO
from dao.profile_dao import ProfileDAO
from exceptions import (
    PersonNotFoundException,
    ProfileNotFoundException,
    ProfileAlreadyExistsException
)
from models.profile import Profile
from schemas.profile import ProfileCreate, ProfileResponse


class ProfileService:
    def __init__(self, db: Session):
        self.person_dao = PersonDAO(db)
        self.profile_dao = ProfileDAO(db)

    @staticmethod
    def _to_response(profile: Profile) -> ProfileResponse:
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

    def create_profile(self, person_id: int, profile_data: ProfileCreate) -> ProfileResponse:
        person = self.person_dao.get_by_id(person_id)
        if not person:
            raise PersonNotFoundException(person_id)

        existing_profile = self.profile_dao.get_by_person_id(person_id)
        if existing_profile:
            raise ProfileAlreadyExistsException(person_id)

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

        created_profile = self.profile_dao.create(new_profile)
        return self._to_response(created_profile)

    def get_all_profiles(self) -> list[ProfileResponse]:
        profiles = self.profile_dao.get_all()
        return [self._to_response(profile) for profile in profiles]

    def get_profile_by_id(self, profile_id: int) -> ProfileResponse:
        profile = self.profile_dao.get_by_id(profile_id)
        if not profile:
            raise ProfileNotFoundException(profile_id)
        return self._to_response(profile)

    def get_profile_by_person_id(self, person_id: int) -> ProfileResponse:
        person = self.person_dao.get_by_id(person_id)
        if not person:
            raise PersonNotFoundException(person_id)

        profile = self.profile_dao.get_by_person_id(person_id)
        if not profile:
            raise ProfileNotFoundException(person_id)

        return self._to_response(profile)

    def update_profile(self, profile_id: int, profile_data: ProfileCreate) -> ProfileResponse:
        profile = self.profile_dao.get_by_id(profile_id)
        if not profile:
            raise ProfileNotFoundException(profile_id)

        updated_profile = self.profile_dao.update(profile, profile_data)
        return self._to_response(updated_profile)

    def delete_profile(self, profile_id: int) -> dict:
        profile = self.profile_dao.get_by_id(profile_id)
        if not profile:
            raise ProfileNotFoundException(profile_id)

        self.profile_dao.delete(profile)
        return {
            "message": "Profile deleted successfully"
        }