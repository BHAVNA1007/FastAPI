from fastapi import FastAPI
from database import Base, engine
from exceptions.exception_handlers import register_exception_handlers
from models import course, module
from routers import course_router, module_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Course & Module Management API")
register_exception_handlers(app)

app.include_router(course_router.router)
app.include_router(module_router.router)




















# POST /courses{
#   "title": "Python Engineering",
#   "category": "Tech",
#   "duration": 40
# }




# POST /courses/{course_id}/modules{
#   "title": "FastAPI",
#   "difficulty": "Intermediate",
#   "duration": 12
# }