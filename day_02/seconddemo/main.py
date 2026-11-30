from fastapi import FastAPI

app = FastAPI()

@app.get("/students")
def get_students():
    return{"students": "list of students"}

@app.post("/students")
def add_student():
    return{"meg": "students added "}


@app.put("/students/{student_id}")
def update_student(student_id: int):
    return{"meg": "students  updated added "}


@app.patch("/students/{student_id}")
def updatepartial_student(student_id: int):
    return{"meg": "students partially  updated added "}


@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    return{"meg": "students deleted"}