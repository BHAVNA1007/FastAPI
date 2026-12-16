import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

load_dotenv()


url = URL.create(
    drivername="mysql+pymysql",
    username= os.getenv("DB_USERNAME"),
    password= os.getenv("DB_PASSWORD"),
    host= os.getenv("DB_HOST"),
    database= os.getenv("DB_NAME"),
    port= os.getenv("DB_PORT")
)

engine = create_engine(url)
print("Database connected")