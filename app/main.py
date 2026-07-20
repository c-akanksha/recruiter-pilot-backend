from fastapi import FastAPI
from sqlalchemy import text

from app.core.database import engine

app = FastAPI(
    title="RecruitPilot API",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "RecruitPilot API 🚀"}


@app.get("/health")
def health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {
        "status": "healthy",
        "database": "connected"
    }