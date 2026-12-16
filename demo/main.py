from fastapi import FastAPI
from database import engine


app = FastAPI()

@app.get("/")
def hi():
    return{
        "msg" : "all is well"
    }