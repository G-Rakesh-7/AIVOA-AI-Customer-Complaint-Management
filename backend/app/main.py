"""
The single entry point. Creates the FastAPI app, opens CORS for the local
frontend, creates DB tables on startup (fine for a take-home; a real
production app would use Alembic migrations instead), and registers the
three routers. No business logic lives here — that's the whole point of
splitting it into api/, graph/, services/.
"""

import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config.settings import settings
from app.database.database import engine, Base
from app.api import upload, ai, complaint

logging.basicConfig(level=logging.INFO)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="AIVOA Complaint Management API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.CORS_ORIGIN],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload.router, tags=["Upload"])
app.include_router(ai.router, tags=["AI"])
app.include_router(complaint.router, tags=["Complaints"])


@app.get("/health", tags=["Health"])
def health():
    return {"status": "ok"}
