from pydantic import BaseModel

class ProductSchemas(BaseModel):
    id:int
    name:str
    price:int

class ProductResponse(BaseModel):
    name:str
    price:int

class UserSchemas(BaseModel):
    id:int
    name:str
    address:str
    password:str

class UserResponse(BaseModel):
    id:int
    name:str
    address:str

