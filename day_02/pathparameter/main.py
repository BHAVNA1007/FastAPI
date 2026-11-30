from fastapi import FastAPI

app = FastAPI()


# @app.get("/students/{student_id}")
# def get_students(student_id: int):
#     return{"student": student_id,
#            "name": "deepika_details fetched"}




# path paremeter
# @app.get("/students/{student_id}/course/{course_id}")
# def get_student(student_id: int, course_id: int):

#     return{
#         "student_id" : student_id,
#         "course_id" : course_id,
#         "message": "student course details"
#     }



# query parameter

# @app.get("/students")
# def get_students(city: str):
#     return {
#         "message": "student city fetched",
#         "city": city
#     }




# multiple query parameters

@app.get("/students")
def get_students(city:str, course:str):
    return{
        "message": "student with their city",
        "city" : city,
        "course": course
    }

