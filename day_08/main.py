
from fastapi import FastAPI
from routers import student, course, teacter


app = FastAPI()
app.include_router(student.router)
app.include_router(course.router)
app.include_router(teacter.router)

@app.get("/")
def home():
    
    {
        "return" : "welcome to our website"
    }