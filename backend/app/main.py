from fastapi import FastAPI

from app.database.database import Base, engine

import app.models.engineer

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="OpsRosterAI",
    version="0.1"
)


@app.get("/")
def home():
    return {
        "application": "OpsRosterAI",
        "status": "Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }