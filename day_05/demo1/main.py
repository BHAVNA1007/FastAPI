from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()

class Student(BaseModel):
    id:int
    name:str
    age:int
    course:str

students=[]
@app.post("/student")
def add_student(student: Student):
    students.append(student)
    return{
        "message":"Student added",
        "students" : student
    }

@app.get("/students")
def get_students():
    return {
        "Total Students" : len(students),
        "students" : students
    }

@app.get("/student/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return student
    return {"message":"Student not found"}

@app.put("/student/{student_id}")
def update_student(student_id:int ,updated_student: Student):
    for student in students:
        if student.id == student_id:
            student.name = updated_student.name
            student.age = updated_student.age
            student.course = updated_student.course
            return{
                "message":"Student updated",
                "student":student
            }
    return{"student not found"}    

@app.delete("/student/{student_id}")
def delete_student(student_id: int):
    for student in students:
        if student.id == student_id:
            students.remove(student)
            return{
                "message":"Student deleted",
            }
    return {"message":"Student not found"}