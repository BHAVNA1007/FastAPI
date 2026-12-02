from fastapi import FastAPI
from fastapi.params import Body
from pydantic import BaseModel




# app = FastAPI()

# @app.post("/students")
# def add_student(student:dict=Body()):
#     return{
#         "msg":"student added sucessfully",
#         "student_id": student["id"],
#         "student_name": student["name"],
#         "student_age": student["age"],
#         "student_city": student["city"]
#     }






# @app.post("/employees")
# def add_student(employee:dict=Body()):
#     return{
#         "msg":"student added sucessfully",
#         "emp_id": employee["id"],
#         "emp_name": employee["name"],
#         "emp_salary": employee["salary"],
#         "department": employee["dept"]
#     }




# students = [
#     {
#          "id": 1,
#             "name": "bhavna",
#             "age": 25,
#             "course": "python"
#     },


#      {
#              "id": 2,
#                 "name": "kiya",
#                 "age": 25,
#                 "course": "python"
#         },



#      {
#              "id": 3,
#                 "name": "siya",
#                 "age": 25,
#                 "course": "python"
#         }    
   
# ]

# @app.post("/students")
# def add_student(student:dict=Body()):
#     students.append(student)
#     return{
#         "msg": "added",
#         "student": student
#     }


# @app.get("/students")
# def get_students():
#     return students


# @app.get("/students/{student_id}")
# def get_students(student_id:int):
#     for student in students:
#         if student["id"] == student_id:
#             return student
#     return{
#         "student not found"
#     }    



# pydantic



app = FastAPI()

# class Student(BaseModel):
#     id: int
#     name: str
#     age: int
#     course:str
           
# @app.post("/students")
# def add_student(student:Student):
#     return{
#         "msg":"student added sucessfully",
#         "student_id": student.id,
#         "student_name": student.name,
#         "student_age": student.age,
#         "student_course": student.course
#     }




class Product(BaseModel):
    id: int
    name: str
    category: str
    price:float
           
@app.post("/products")
def add_student(product:Product):
    return{
        "msg":"product added sucessfully",
        "product_id": product.id,
        "product_name": product.name,
        "product_category": product.category,
        "student_price": product.price
    }


products = [
    {
        "id": 1,
        "name": "laptop",
        "category": "Electronic",
        "price": 300000
    },


     {
            "id": 2,
            "name": "mobile",
            "category": "Electronic",
            "price": 300000
        },



     {
            "id": 3,
            "name": "SOFA",
            "category": "domastic",
            "price": 8000000
        }    
   
]

@app.get("/products")
def get_products():
    return products


# @app.get("/products/{product_id}")
# def get_students(product_id:int):
#     for product in products:
#         if product["id"] == product_id:
#             return product
#     return{
#         "student not found"
#     }   


# @app.get("/products/{category}")
# def get_products(category:str):
#     for product in products:
#         if product["category"] == category:
#             return product
#     return{
#         "message": "Product not found"
#     }   

@app.get("/products/{category}")
def get_all_products_retated(category:str):
    result = []
    for product in products:
        if product["category"] == category:
            result.append(product)

    if result:
        return result

    return { "msg": "products not found" }


