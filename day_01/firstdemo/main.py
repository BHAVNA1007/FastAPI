from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello FastAPI"}
print("done danaaaaa done doneeeeeee !!!!!!!!!!!!!!!!!!")


@app.get("/students")
def stulist():
    return {"message": "student list"}
print("mil gi list")



@app.get("/address")
def address():
    return {
        "id":101,
        "name":"deepika",
        "city":"chennai"
    }

