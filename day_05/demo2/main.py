from fastapi import FastAPI, Query
from database import engine, SessionLocal, Base
from models import Student
from schemas import StudentSchema
from sqlalchemy import or_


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



# @app.get("/students")
# def get_all_students():
#     session = SessionLocal()
#     students = session.query(Student).all()
#     session.close()
#     return students




# @app.get("/students/{student_id}")
# def get_student(student_id : int):
#     session = SessionLocal()
#     student = session.query(Student).filter(Student.id == student_id).first()
#     session.close()
#     return student




@app.put("/students/{student_id}")
def update_student(student_id : int, student: StudentSchema):
    session= SessionLocal()
    existing_student = session.query(Student).filter(Student.id == student_id).first()
    existing_student.name = student.name
    existing_student.age = student.age
    existing_student.course = student.course
    session.commit()
    session.refresh(existing_student)
    session.close()
    return {
        "message": "student updated successfully",
        "id": existing_student.id,
        "name": existing_student.name

    }




@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    session = SessionLocal()
    student = session.query(Student).filter(Student.id == student_id).first()

    if student:
        session.delete(student)
        session.commit()
        session.close()
        return{
            "msg": "student deleted successfully"
        }
    else:
        session.close()
        return{
            "msg": "student not found"
        }


# @app.get("/student/search/")
# def search_student(name: str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.name == name).all()
#     session.close()
#     return students



# partial search

# @app.get("/student/search/")
# def search_student(name: str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.name.like("%"+name+"%")).all()
#     session.close()
#     return students

#http://127.0.0.1:8000/student/search?name=ka




# @app.get("/student/search/")
# def search_student(name: str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.name.like(name+"%")).all()
#     session.close()
#     return students

#http://127.0.0.1:8000/student/search?name=k

#in the above perform serch by age, course,
#  find student whose age is the > the given age,
#  find student whose age is the less then the give age,
#  find students whose age is between two values,
#  find student whose age is > 80 and course is java,
#  find student whose course is java or python,
#  find students belong to any course in the give list,
#  find student who are not enrolled in java or python,
# i want only one search for every serch
# display all the students in the asc order of there names





# @app.get("/student/search")
# def search_student(age: int):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.age == age).all()
#     session.close()
#     return students

#http://127.0.0.1:8000/student/search?age=22




# @app.get("/student/search")
# def search_student(course: str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.course.like("%"+course+"%")).all()
#     session.close()
#     return students

#http://127.0.0.1:8000/student/search?course=python full stack





# @app.get("/student/search")
# def search_student(age: int, course: str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.age > age, Student.course == course).all()
#     session.close()
#     return students


#http://127.0.0.1:8000/student/search?age=22&course=full%20stack




# @app.get("/students/search/byage")
# def search_student(age:int):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.age > age).all()
#     session.close()
#     return students

#http://127.0.0.1:8000/students/search/byage?age=22





# @app.get("/students/search/lessage")
# def search_student(age:int):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.age < age).all()
#     session.close()
#     return students

#http://127.0.0.1:8000/students/search/lessage?age=22




# @app.get("/students/search/agebetween")
# def age_between(age_1:int, age_2:int):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.age.between(age_1, age_2)).all()
#      session.close()
#     return students

# http://127.0.0.1:8000/students/search/agebetween?age_1=22&age_2=25






# @app.get("/students/search/course_in")
# def student_in_cousre(course1:str, course2:str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.course.in_([course1, course2])).all()
#     session.close()
#     return students


# http://127.0.0.1:8000/students/search/course_in?course1=java%20full%20stack&course2=full%20stack

# [
#     {
#         "course": "java full stack",
#         "id": 101,
#         "name": "kanak",
#         "age": 22
#     },
#     {
#         "course": "full stack",
#         "id": 103,
#         "name": "anjali",
#         "age": 24
#     }
# ]





# both code works same
# @app.get("/students/search/course_notin")
# def student_in_cousre(course1:str, course2:str):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.course.notin_([course1, course2])).all()
#     session.close()
#     return students


# @app.get("/students/search/course_notin")
# def student_in_cousre(course1:str, course2:str):
#     session = SessionLocal()
#     courses = [course1, course2]
#     students = session.query(Student).filter(Student.course.notin_(courses)).all()
#     session.close()
#     return students


#http://127.0.0.1:8000/students/search/course_notin?course1=java%20full%20stack&course2=full%20stack
# [
#     {
#         "course": "python full stack",
#         "id": 102,
#         "name": "bhavna",
#         "age": 25
#     },
#     {
#         "course": "react full stack",
#         "id": 104,
#         "name": "kiya",
#         "age": 20
#     }
# ]







# @app.get("/students/sort/name_asc")
# def sort_by_name():
#     session = SessionLocal()
#     students = session.query(Student).order_by(Student.name.asc()).all()
#     session.close()
#     return students


# http://127.0.0.1:8000/students/sort/name_asc
# [
#     {
#         "course": "full stack",
#         "id": 103,
#         "name": "anjali",
#         "age": 24
#     },
#     {
#         "course": "python full stack",
#         "id": 102,
#         "name": "bhavna",
#         "age": 25
#     },
#     {
#         "course": "java full stack",
#         "id": 101,
#         "name": "kanak",
#         "age": 22
#     },
#     {
#         "course": "react full stack",
#         "id": 104,
#         "name": "kiya",
#         "age": 20
#     }
# ]





# @app.get("/students/sort/name_desc")
# def sort_by_name():
#     session = SessionLocal()
#     students = session.query(Student).order_by(Student.name.desc()).all()
#     session.close()
#     return students


# http://127.0.0.1:8000/students/sort/name_desc
# [
#     {
#         "id": 104,
#         "course": "react full stack",
#         "name": "kiya",
#         "age": 20
#     },
#     {
#         "id": 101,
#         "course": "java full stack",
#         "name": "kanak",
#         "age": 22
#     },
#     {
#         "id": 102,
#         "course": "python full stack",
#         "name": "bhavna",
#         "age": 25
#     },
#     {
#         "id": 103,
#         "course": "full stack",
#         "name": "anjali",
#         "age": 24
#     }
# ]





# pip install python-multipart
# @app.get("/students/search/course_list")
# def student_in_cousre(courses:list = Query(...)):
#     session = SessionLocal()
#     students = session.query(Student).filter(Student.course.in_(courses)).all()
#     session.close()
#     return students


# http://127.0.0.1:8000/students/search/course_list?courses=java%20full%20stack&courses=python%20full%20stack&courses=full%20stack


# [
#     {
#         "name": "kanak",
#         "age": 22,
#         "course": "java full stack",
#         "id": 101
#     },
#     {
#         "name": "bhavna",
#         "age": 25,
#         "course": "python full stack",
#         "id": 102
#     },
#     {
#         "name": "anjali",
#         "age": 24,
#         "course": "full stack",
#         "id": 103
#     }
# ]






@app.get("/students/search")
def search_students(

    age:int | None = None,
    operater: str = 'eq',

    age1: int | None = None,
    age2: int | None = None,

    course: str | None = None,
    exact_course: str | None = None,


    course1: str | None = None,
    course2: str | None = None,

    courses: list[str] | None = Query(default = None),
    exclude_courses: list[str] | None = Query(default=None)
):

    session = SessionLocal()
    query = session.query(Student)

    # operation for age

    operaters = {
        "eq": lambda: Student.age == age,
        "gt": lambda: Student.age > age,
        "lt": lambda: Student.age < age,
        "gte": lambda: Student.age >= age,
        "lte": lambda: Student.age <= age
    }

    #age between two values
    if age is not None:
        query = query.filter(operaters[operater]())

    if age1 is not None and age2 is not None:

        query = query.filter(
            Student.age.between(age1, age2)
        )

    #Cousrse search exact     
    if exact_course is not None:
        query = query.filter(Student.course == exact_course)

    # Partial course search
    if course is not None:
        query = query.filter(Student.course.like(f"%{course}%"))   


    # Course is java full stack or full stack
    if course1 is not None and course2 is not None:
        query = query.filter(
            or_(
                Student.course == course1,
                Student.course == course2
            )
        )     


    # students belonging to any course in a list
    if courses:
        query = query.filter(Student.course.in_(courses))


    # Students not enrolled in given courses
    if exclude_courses:
        query = query.filter(
            Student.course.notin_(exclude_courses)
        )        

    students = query.all()    
    session.close()
    return students