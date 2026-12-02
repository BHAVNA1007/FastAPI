from fastapi import FastAPI

import requests

app = FastAPI()


@app.get("/students")
def get_students():

    response = requests.get(
        "http://127.0.0.1:8001/internal/students"
    )

    return response.json
