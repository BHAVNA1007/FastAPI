from fastapi import FastAPI

from database import Base, engine
from models import User

from routers import auth_router
from routers import admin_router
from routers import hr_router
from routers import employee_router


# Create Database Tables
Base.metadata.create_all(bind=engine)


app = FastAPI()


app.include_router(auth_router.router)
app.include_router(admin_router.router)
app.include_router(hr_router.router)
app.include_router(employee_router.router)


@app.get("/")
def home():

    return {
        "message": "Role Based Authentication Application"
    }




