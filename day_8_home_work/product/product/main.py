from fastapi import FastAPI
from database import Base,engine
from routers import product , user


app=FastAPI()
Base.metadata.create_all(engine)

app.include_router(product.router)
app.include_router(user.router)

@app.get("/")
def root():
    return {"message":"Product Site"}
