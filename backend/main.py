from fastapi import FastAPI
from database import engine, Base
import models
from sqlalchemy import text
from database import SessionLocal

app=FastAPI()

#Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
    return {"Status" : "OK"}

@app.get("/db-check")
def db_check():
    with SessionLocal() as session:
        session.execute(text("SELECT 1"))
    return {"db": "ok"}