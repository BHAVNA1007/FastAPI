from fastapi import FastAPI, Body

app = FastAPI()

@app.post("/students")
def add_student(name:str=Body(), age:int=Body()):
      return{
            "student_name": name,
            "student_age": age,
            "msg": "student added sucessfully"
      }

# http://127.0.0.1:8000/students
# {
# "name": "bhavna",
# "age": 25
# }