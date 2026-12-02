from fastapi import FastAPI

app = FastAPI()

students = [
    {
      "id" : 101,
      "name": "bhavna"
    },
        {
      "id" : 102,
      "name": "anjali"
    },
        {
      "id" : 103,
      "name": "priya"
    }
]

@app.post("/students")
def add_student(name: str):

    new_student = {
        "id": len(students) + 101,
        "name": name
    }

    students.append(new_student)

    return {
        "msg": "student added",
        "students": students
    }


@app.get("/internal/students")
def get_students():
    return{"students": students}