from fastapi import FastAPI
from database import Base, engine
from exceptions.exception_handlers import register_exception_handlers
from models import associations, employee, project
from routers import employee_router, project_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Employee Project Many-to-Many API")
register_exception_handlers(app)

app.include_router(employee_router.router)
app.include_router(project_router.router)