from fastapi import FastAPI
from database import Base, engine


app = FastAPI()

@app.get("/")
def hi():
    return{
        "msg": "all is well"
    }



# git status --ignored
# git check-ignore -v filename
# git check-ignore -v is the best command to identify which .gitignore rule is responsible for ignoring a particular file.
