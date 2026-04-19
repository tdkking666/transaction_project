from fastapi import FastAPI
from app.api.transactions import router
from app.db.database import create_table

app = FastAPI(title="Finance API")

@app.on_event("startup")
def startup():
    create_table()

app.include_router(router)

@app.get("/")
def root():
    return {"message": "API is running"}