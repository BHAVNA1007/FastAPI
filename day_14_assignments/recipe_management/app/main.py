
from fastapi import FastAPI
from app.database import Base, engine
from app.exception_handlers import register_exception_handlers
from app.models import property, recipe  # noqa: F401
from app.routers import property_router, recipe_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Recipe & Real Estate Management API",
    version="1.0.0",
)

register_exception_handlers(app)

app.include_router(recipe_router.router)
app.include_router(property_router.router)