from fastapi import FastAPI

from database import Base, engine
from exceptions import (
    PersonNotFoundException,
    PersonAlreadyExistsException,
    ProfileNotFoundException,
    ProfileAlreadyExistsException,
    InvalidPersonDataException,
    InvalidProfileDataException
)
from handlers import (
    person_not_found_handler,
    person_already_exists_handler,
    profile_not_found_handler,
    profile_already_exists_handler,
    invalid_person_data_handler,
    invalid_profile_data_handler,
    global_exception_handler
)
from models.person import Person
from models.profile import Profile
from routers.person_router import router as person_router
from routers.profile_router import router as profile_router

app = FastAPI()

app.add_exception_handler(PersonNotFoundException, person_not_found_handler)
app.add_exception_handler(PersonAlreadyExistsException, person_already_exists_handler)
app.add_exception_handler(ProfileNotFoundException, profile_not_found_handler)
app.add_exception_handler(ProfileAlreadyExistsException, profile_already_exists_handler)
app.add_exception_handler(InvalidPersonDataException, invalid_person_data_handler)
app.add_exception_handler(InvalidProfileDataException, invalid_profile_data_handler)
app.add_exception_handler(Exception, global_exception_handler)

app.include_router(person_router)
app.include_router(profile_router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Person Profile API"}