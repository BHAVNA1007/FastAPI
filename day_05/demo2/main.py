from fastapi import FastAPI
from database import engine, SessionLocal, Base
from models import Student
from schemas import StudentSchema

app = FastAPI()

print("app started")

Base.metadata.create_all(engine)



@app.post("/students")
def add_student(student: StudentSchema):
    session = SessionLocal()
    new_student = Student(id = student.id, name=student.name, age=student.age, course=student.course)
    session.add(new_student)
    session.commit()
    session.refresh(new_student)
    session.close()
    return{
        "message": "student added successfully",
        "student": new_student
    }