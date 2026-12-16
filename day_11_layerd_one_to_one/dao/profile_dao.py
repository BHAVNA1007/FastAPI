from sqlalchemy.orm import Session

from models.profile import Profile


class ProfileDAO:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, profile_id: int) -> Profile | None:
        return self.db.query(Profile).filter(
            Profile.id == profile_id
        ).first()

    def get_by_person_id(self, person_id: int) -> Profile | None:
        return self.db.query(Profile).filter(
            Profile.person_id == person_id
        ).first()

    def get_all(self) -> list[Profile]:
        return self.db.query(Profile).all()

    def create(self, new_profile: Profile) -> Profile:
        self.db.add(new_profile)
        self.db.commit()
        self.db.refresh(new_profile)
        return new_profile

    def update(self, profile: Profile, profile_data) -> Profile:
        profile.bio = profile_data.bio
        profile.phone = profile_data.phone

        profile.house_no = profile_data.address.house_no
        profile.street = profile_data.address.street
        profile.city = profile_data.address.city
        profile.state = profile_data.address.state
        profile.pincode = profile_data.address.pincode

        self.db.commit()
        self.db.refresh(profile)
        return profile

    def delete(self, profile: Profile) -> None:
        self.db.delete(profile)
        self.db.commit()