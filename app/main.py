from fastapi import FastAPI
from app.routes.extract import router
from app.auth.jwt_handler import create_access_token

app = FastAPI()

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Marksheet Extractor API Running"}

@app.get("/login")
def login():

    token = create_access_token()

    return {
        "access_token": token
    }