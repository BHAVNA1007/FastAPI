from fastapi import FastAPI
from database import Base, engine


app = FastAPI()

@app.get("/")
def hi():
    return{
        "msg": "all is well"
    }