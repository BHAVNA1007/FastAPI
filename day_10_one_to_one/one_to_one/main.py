from fastapi import FastAPI

from database import Base, engine

from models.person import Person
from models.profile import Profile

from routers.person_router import router as person_router
from routers.profile_router import router as profile_router

app = FastAPI()

app.include_router(person_router)
app.include_router(profile_router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "Person Profile API"}