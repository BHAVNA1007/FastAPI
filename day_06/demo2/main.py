from fastapi import FastAPI, Query, status, HTTPException
from database import engine, SessionLocal, Base
from models import Student
from schemas import StudentSchema




app = FastAPI()

print("app started")

Base.metadata.create_all(engine)



@app.post("/students", status_code=status.HTTP_201_CREATED)
def add_student(student: StudentSchema):
    session = SessionLocal()


    existing_student = session.query(Student).filter(Student.id == student.id).first()

    if existing_student:
        session.close()

        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="STUDENT NOT FOUND")
    
    new_student = Student(
        id = student.id, 
        name=student.name, 
        age=student.age, 
        course=student.course)
    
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




@app.get("/students/{student_id}", status_code=status.HTTP_200_OK)
def get_student(student_id : int):
    session = SessionLocal()
    student = session.query(Student).filter(Student.id == student_id).first()
    session.close()

    if student is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="STUDENT NOT FOUND")
    return student







# @app.put("/students/{student_id}")
# def update_student(student_id : int, student: StudentSchema):
#     session= SessionLocal()
#     existing_student = session.query(Student).filter(Student.id == student_id).first()

#     if existing_student:
#         session.close()

#         raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="STUDENT NOT FOUND")
    
#     existing_student.name = student.name
#     existing_student.age = student.age
#     existing_student.course = student.course

#     session.commit()
#     session.refresh(existing_student)
#     session.close()

#     return {
#         "message": "student updated successfully",
#         "id": existing_student.id,
#         "name": existing_student.name

#     }




# @app.delete("/students/{student_id}")
# def delete_student(student_id: int):
#     session = SessionLocal()
#     student = session.query(Student).filter(Student.id == student_id).first()

#     if student:
#         session.delete(student)
#         session.commit()
#         session.close()
#         return{
#             "msg": "student deleted successfully"
#         }
#     else:
#         session.close()
#         return{
#             "msg": "student not found"
#         }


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



from fastapi import FastAPI, status,HTTPException
from database import engine, sessionlocal, Base
from models import Students
from schemas import Student_schema

app = FastAPI()
Base.metadata.create_all(bind=engine)


@app.post("/students",status_code=status.HTTP_201_CREATED)
def get_students(students:Student_schema):
    session = sessionlocal()
    existing_student = session.query(Students).filter(Students.id == students.id).first()
    if existing_student:
        session.close()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="student already exists")

    
    new_student = Students(id=students.id, name=students.name, age=students.age, course=students.course)
    session.add(new_student)
    session.commit()
    session.refresh(new_student)
    session.close()
    return {
        "message": "student added successfully"
        , "student": new_student
    }


@app.get('/students',status_code=status.HTTP_200_OK)
def get_students():
    with sessionlocal() as session:
        return session.query(Students).all()

@app.get('/students/{id}',status_code=status.HTTP_200_OK)
def get_student(id:int):
    with sessionlocal() as session:
        student = session.query(Students).filter(Students.id == id).first()
        session.close()
        if student is None:
            raise HTTPException(status_code=404,detail="student not found")
        return student

@app.delete('/students/{id}',status_code=status.HTTP_200_OK)
def delete_student(id:int):
    with sessionlocal() as session:
        student = session.query(Students).filter(Students.id == id).first()
        if student is None:
            raise HTTPException(status_code=404,detail="student not found")
        session.delete(student)
        session.commit()
        return {"message": "student deleted successfully"}

@app.put('/students/{id}',status_code=status.HTTP_200_OK)
def update_student(id:int, student:Student_schema):
    with sessionlocal() as session:
        student1 = session.query(Students).filter(Students.id == id).first()
        if student1 is None:
            raise HTTPException(status_code=404,detail="student not found")
        student1.name = student.name
        student1.age = student.age
        student1.course = student.course
        session.add(student1)
        session.commit()
        session.refresh(student1)
        session.close()
        return {"message": "student updated successfully"}

@app.get("/students/search/", status_code=status.HTTP_200_OK)
def search_student(name: str):
    with sessionlocal() as session:
        students = session.query(Students).filter(
            Students.name == name
        ).all()

        if not students:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Student not found"
            )

        return {"students": students}




    # ai tools, machine test, java, microservices, how application works life cycle , collection fremwork in java,  